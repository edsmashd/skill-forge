#!/usr/bin/env python3
"""Deterministic structural and craft auditor for agent skills (skill-forge).

Validates progressive-disclosure budgets, frontmatter, module boundaries, link
integrity, path-leak hygiene, merge residue, passive opt-in hedges, legacy
prompt poison, and presence of verification gates & scope calibration.
Zero third-party dependencies (Python 3 stdlib only).
"""

import argparse
import json
import os
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple
from urllib.parse import unquote

SKIP_DIRS: Set[str] = {
    ".git",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    "tests",
    ".github",
}

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
FENCE_RE = re.compile(r"```[\s\S]*?```", re.MULTILINE)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")

POSITIVE_BOUNDARY_RE = re.compile(
    r"(?:^|\n)\s*(?:#{1,4}\s*|\*\*)?(?:when\s+to\s+(?:invoke|use)|use\s+when)\b",
    re.IGNORECASE,
)
NEGATIVE_BOUNDARY_RE = re.compile(
    r"(?:^|\n)\s*(?:#{1,4}\s*|\*\*)?(?:when\s+not\s+to\s+(?:invoke|use)|do\s+not\s+(?:invoke|use)|skip\s+when)\b",
    re.IGNORECASE,
)
MERGE_RESIDUE_RE = re.compile(
    r"\b(?:merged from|consolidated from|combined from|upstream skills?|"
    r"previous version of this skill|replaces the old|from the original skills?)\b",
    re.IGNORECASE,
)
PASSIVE_OPT_IN_RE = re.compile(
    r"\b(?:optionally\s+run|if\s+desired|when\s+convenient|try\s+to\s+(?:include|check|verify)|"
    r"consider\s+(?:checking|running|verifying))\b",
    re.IGNORECASE,
)
PROMPT_POISON_RE = re.compile(
    r"(?:take\s+a\s+deep\s+breath|think\s+step\s+by\s+step|<scratchpad>|"
    r"i\s+will\s+tip\s+you|CRITICAL!{2,}|YOU\s+MUST\s+NEVER)",
    re.IGNORECASE,
)
PATH_LEAK_RE = re.compile(
    r"(?:[A-Za-z]:\\Users\\(?![<\[]{1})[A-Za-z0-9._-]+|"
    r"/Users/(?![<\[]{1})[A-Za-z0-9._-]+|"
    r"/home/(?![<\[]{1})[A-Za-z0-9._-]+)"
)
VERIFY_SIGNAL_RE = re.compile(
    r"\b(?:verify|verification|prove|empirical|known-bad|blind|judge|audit|lint|exit\s+(?:code\s+)?0|test)\b",
    re.IGNORECASE,
)
SCOPE_SIGNAL_RE = re.compile(
    r"\b(?:scope\s+[abc123]|scope\s+calibration|surgical|modes?)\b",
    re.IGNORECASE,
)
DESC_NEG_RE = re.compile(
    r"\b(?:not\s+for|skip\s+(?:for|when)|don['\u2019]t\s+use|do\s+not\s+use)\b",
    re.IGNORECASE,
)


@dataclass
class AuditIssue:
    severity: str  # ERROR or WARNING
    code: str
    path: str
    message: str


def mask_code(text: str) -> str:
    """Replace fenced and inline code spans with spaces while preserving line count."""

    def _blank(match: re.Match) -> str:
        return "\n" * match.group(0).count("\n")

    no_fences = FENCE_RE.sub(_blank, text)
    return INLINE_CODE_RE.sub("", no_fences)


def parse_frontmatter(text: str) -> Tuple[bool, Dict[str, str], str, List[str]]:
    """Minimal YAML frontmatter parser supporting quoted, folded, and literal strings."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return False, {}, text, ["Missing opening '---' YAML frontmatter delimiter"]

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return False, {}, text, ["Missing closing '---' YAML frontmatter delimiter"]

    data: Dict[str, str] = {}
    errors: List[str] = []
    fm_lines = lines[1:end_idx]
    i = 0
    while i < len(fm_lines):
        raw = fm_lines[i]
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if raw.startswith((" ", "\t")):
            i += 1
            continue
        if ":" not in raw:
            errors.append(f"Frontmatter line {i + 2}: expected 'key: value'")
            i += 1
            continue
        key, val = raw.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val in (">", ">-", "|", "|-"):
            block: List[str] = []
            i += 1
            while i < len(fm_lines) and (fm_lines[i].startswith((" ", "\t")) or not fm_lines[i].strip()):
                if fm_lines[i].strip():
                    block.append(fm_lines[i].strip())
                i += 1
            data[key] = " ".join(block)
            continue
        if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
            val = val[1:-1]
        data[key] = val
        i += 1

    body = "\n".join(lines[end_idx + 1 :])
    return True, data, body, errors


def _is_external(target: str) -> bool:
    low = target.lower()
    return low.startswith(("http://", "https://", "mailto:", "tel:", "data:", "file://", "#"))


def _check_links(
    md_path: Path,
    root: Path,
    text: str,
    issues: List[AuditIssue],
    referenced: Set[Path],
) -> None:
    rel = md_path.relative_to(root).as_posix()
    masked = mask_code(text)
    for lineno, line in enumerate(masked.splitlines(), start=1):
        for match in LINK_RE.finditer(line):
            raw = match.group(1).strip()
            if not raw:
                continue
            target = raw[1 : raw.index(">")] if raw.startswith("<") and ">" in raw else raw.split()[0]
            if _is_external(target):
                continue
            clean = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not clean:
                continue
            resolved = (md_path.parent / clean).resolve()
            if not resolved.exists():
                issues.append(
                    AuditIssue(
                        "ERROR",
                        "BROKEN_LINK",
                        rel,
                        f"Line {lineno}: Relative link does not exist: '{clean}'",
                    )
                )
            else:
                referenced.add(resolved)


def _check_skill(
    skill_path: Path,
    root: Path,
    is_hub: bool,
    max_desc: int,
    max_hub: int,
    max_mod: int,
    seen_names: Dict[str, str],
    issues: List[AuditIssue],
) -> None:
    text = skill_path.read_text(encoding="utf-8", errors="replace")
    rel = skill_path.relative_to(root).as_posix()
    total_lines = len(text.splitlines())

    has_fm, data, body, fm_errors = parse_frontmatter(text)
    if not has_fm:
        issues.append(AuditIssue("ERROR", "MISSING_FRONTMATTER", rel, "Missing YAML frontmatter"))
        return
    for err in fm_errors:
        issues.append(AuditIssue("ERROR", "BROKEN_YAML", rel, err))

    name = data.get("name", "").strip()
    desc = data.get("description", "").strip()
    if not name:
        issues.append(AuditIssue("ERROR", "MISSING_FIELD", rel, "Missing frontmatter 'name'"))
    elif name in seen_names:
        issues.append(
            AuditIssue("ERROR", "DUPLICATE_NAME", rel, f"Duplicate skill name '{name}' (see {seen_names[name]})")
        )
    else:
        seen_names[name] = rel

    if not desc:
        issues.append(AuditIssue("ERROR", "MISSING_FIELD", rel, "Missing frontmatter 'description'"))
    elif len(desc) > max_desc:
        issues.append(
            AuditIssue("ERROR", "OVERSIZED_DESCRIPTION", rel, f"Description is {len(desc)} chars (max {max_desc})")
        )
    elif is_hub and len(desc) > 120 and not DESC_NEG_RE.search(desc):
        issues.append(
            AuditIssue(
                "WARNING",
                "MISSING_NEGATIVE_TRIGGER",
                rel,
                "Hub description has no explicit negative boundary ('Not for ...' / 'Skip for ...')",
            )
        )

    if is_hub and total_lines > max_hub:
        issues.append(AuditIssue("ERROR", "HUB_OVER_BUDGET", rel, f"Hub SKILL.md is {total_lines} lines (max {max_hub})"))
    if not is_hub and total_lines > max_mod:
        issues.append(AuditIssue("ERROR", "MODULE_OVER_BUDGET", rel, f"Module SKILL.md is {total_lines} lines (max {max_mod})"))

    masked_body = mask_code(body)
    if not is_hub:
        if not POSITIVE_BOUNDARY_RE.search(masked_body):
            issues.append(
                AuditIssue("ERROR", "MISSING_MODULE_BOUNDARY", rel, "Module must declare 'When to invoke' / 'Use when'")
            )
        if not NEGATIVE_BOUNDARY_RE.search(masked_body):
            issues.append(
                AuditIssue("ERROR", "MISSING_MODULE_BOUNDARY", rel, "Module must declare 'When NOT to invoke' / 'Skip when'")
            )
    else:
        if not VERIFY_SIGNAL_RE.search(masked_body):
            issues.append(
                AuditIssue(
                    "ERROR",
                    "MISSING_VERIFICATION_GATE",
                    rel,
                    "Hub SKILL.md lacks any empirical verification gate, lint, test, or judge criterion",
                )
            )
        if total_lines > 80 and not SCOPE_SIGNAL_RE.search(masked_body):
            issues.append(
                AuditIssue(
                    "WARNING",
                    "MISSING_SCOPE_CALIBRATION",
                    rel,
                    "Hub SKILL.md > 80 lines should define Scope Calibration or Modes",
                )
            )

    for lineno, line in enumerate(masked_body.splitlines(), start=1):
        m = MERGE_RESIDUE_RE.search(line)
        if m:
            issues.append(
                AuditIssue(
                    "ERROR",
                    "MERGE_RESIDUE",
                    rel,
                    f"Body line {lineno}: merge meta-residue '{m.group(0)}' belongs in references/provenance.md",
                )
            )
        p = PASSIVE_OPT_IN_RE.search(line)
        if p:
            issues.append(
                AuditIssue(
                    "ERROR",
                    "PASSIVE_OPT_IN",
                    rel,
                    f"Body line {lineno}: passive hedge '{p.group(0)}' weakens execution; bind to a Scope tier or delete",
                )
            )
        q = PROMPT_POISON_RE.search(line)
        if q:
            issues.append(
                AuditIssue(
                    "ERROR",
                    "PROMPT_POISON",
                    rel,
                    f"Body line {lineno}: legacy prompt poison '{q.group(0)}' handicaps frontier models",
                )
            )


def audit_skill(
    target_dir: Path,
    max_desc: int = 280,
    max_hub: int = 200,
    max_mod: int = 180,
) -> Dict[str, Any]:
    root = target_dir.resolve()
    issues: List[AuditIssue] = []
    hub = root / "SKILL.md"
    if not hub.is_file():
        issues.append(AuditIssue("ERROR", "MISSING_HUB", "SKILL.md", "Skill directory must contain root SKILL.md"))
        return _report(root, 0, 0, issues)

    seen_names: Dict[str, str] = {}
    referenced: Set[Path] = set()
    modules: List[Path] = []
    references: List[Path] = []
    md_files: List[Path] = []
    text_files: List[Path] = []

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            parts = [p.lower() for p in fpath.relative_to(root).parts]
            suf = fpath.suffix.lower()
            if suf == ".md":
                md_files.append(fpath)
                text_files.append(fpath)
                if fname == "SKILL.md" and parts[0] == "modules":
                    modules.append(fpath)
                elif parts[0] in ("references", "reference"):
                    references.append(fpath)
            elif suf in (".py", ".sh", ".ps1", ".js", ".ts", ".json", ".yaml", ".yml"):
                text_files.append(fpath)

    _check_skill(hub, root, True, max_desc, max_hub, max_mod, seen_names, issues)
    for mod in modules:
        _check_skill(mod, root, False, max_desc, max_hub, max_mod, seen_names, issues)

    for md in md_files:
        text = md.read_text(encoding="utf-8", errors="replace")
        _check_links(md, root, text, issues, referenced)

    for tf in text_files:
        text = tf.read_text(encoding="utf-8", errors="replace")
        rel = tf.relative_to(root).as_posix()
        for lineno, line in enumerate(text.splitlines(), start=1):
            if "PATH_LEAK_RE" in line:
                continue
            m = PATH_LEAK_RE.search(line)
            if m:
                issues.append(
                    AuditIssue("ERROR", "PATH_LEAK", rel, f"Line {lineno}: hardcoded local user path '{m.group(0)}'")
                )

    for cand in modules + references:
        if cand.resolve() not in referenced:
            issues.append(
                AuditIssue(
                    "WARNING",
                    "ORPHAN_FILE",
                    cand.relative_to(root).as_posix(),
                    "File is never linked from SKILL.md or any reference doc",
                )
            )

    return _report(root, len(modules), len(references), issues)


def _report(root: Path, mod_count: int, ref_count: int, issues: List[AuditIssue]) -> Dict[str, Any]:
    errors = sum(1 for i in issues if i.severity == "ERROR")
    warnings = sum(1 for i in issues if i.severity == "WARNING")
    score = max(0, 100 - errors * 15 - warnings * 5)
    return {
        "root": root.as_posix(),
        "passed": errors == 0,
        "craft_score": score,
        "summary": {
            "module_count": mod_count,
            "reference_count": ref_count,
            "error_count": errors,
            "warning_count": warnings,
        },
        "issues": [asdict(i) for i in issues],
    }


def render_md(rep: Dict[str, Any]) -> str:
    s = rep["summary"]
    status = "PASS" if rep["passed"] else "FAIL"
    lines = [
        f"# Skill Forge Audit: {status} ({rep['craft_score']}/100)",
        "",
        f"- **Target:** `{rep['root']}`",
        f"- **Modules:** {s['module_count']} | **References:** {s['reference_count']}",
        f"- **Errors:** {s['error_count']} | **Warnings:** {s['warning_count']}",
    ]
    if rep["issues"]:
        lines.extend(["", "| Severity | Code | Path | Detail |", "|---|---|---|---|"])
        for i in rep["issues"]:
            lines.append(f"| {i['severity']} | `{i['code']}` | `{i['path']}` | {i['message'].replace('|', '\\\\|')} |")
    else:
        lines.extend(["", "All structural, link, budget, boundary, hygiene, and craft checks passed."])
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Audit an agent skill for structural and craft rigor.")
    ap.add_argument("path", nargs="?", default=".", help="Skill root directory")
    ap.add_argument("--strict", action="store_true", help="Exit 1 on any error")
    ap.add_argument("--fail-on-warnings", action="store_true", help="Also fail on warnings when --strict is set")
    ap.add_argument("--max-desc-chars", type=int, default=280)
    ap.add_argument("--max-hub-lines", type=int, default=200)
    ap.add_argument("--max-module-lines", type=int, default=180)
    ap.add_argument("--format", choices=("md", "json"), default="md")
    args = ap.parse_args(argv)

    target = Path(args.path)
    if not target.is_dir():
        print(f"Error: directory does not exist: {target}", file=sys.stderr)
        return 2

    rep = audit_skill(target, args.max_desc_chars, args.max_hub_lines, args.max_module_lines)
    print(json.dumps(rep, indent=2) if args.format == "json" else render_md(rep))

    if args.strict:
        if rep["summary"]["error_count"] > 0:
            return 1
        if args.fail_on_warnings and rep["summary"]["warning_count"] > 0:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
