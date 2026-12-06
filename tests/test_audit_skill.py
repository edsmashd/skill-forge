#!/usr/bin/env python3
"""Known-bad-first and self-audit tests for skill-forge/scripts/audit_skill.py."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
AUDIT_SCRIPT = SKILL_ROOT / "scripts" / "audit_skill.py"
sys.path.insert(0, str(SKILL_ROOT / "scripts"))

import audit_skill  # noqa: E402


class TestAuditSkill(unittest.TestCase):
    def test_known_bad_skill_fails_every_planted_fault(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "references").mkdir()
            (root / "modules" / "tools" / "badmod").mkdir(parents=True)

            # Orphan reference file
            (root / "references" / "orphan.md").write_text("# Never linked\n", encoding="utf-8")

            # Bad module missing positive and negative boundaries
            (root / "modules" / "tools" / "badmod" / "SKILL.md").write_text(
                "---\nname: badmod\ndescription: A bad module.\n---\n# Bad Mod\nJust do stuff.\n",
                encoding="utf-8",
            )

            # Bloated bad hub with oversized description, broken link, merge residue,
            # passive opt-in, prompt poison, path leak, and zero verification gate
            long_desc = "A " + ("very verbose " * 30) + "description."
            bad_hub = (
                f"---\nname: bad-skill\ndescription: {long_desc}\n---\n"
                "# Bad Skill\n"
                "This was merged from old skills.\n"
                "Take a deep breath and think step by step.\n"
                "Optionally run a check if desired.\n"
                "Read [missing](references/nope.md) and open C:\\Users\\alice\\secret.txt\n"
            )
            (root / "SKILL.md").write_text(bad_hub, encoding="utf-8")

            rep = audit_skill.audit_skill(root)
            codes = {i["code"] for i in rep["issues"]}

            self.assertFalse(rep["passed"])
            for expected in (
                "OVERSIZED_DESCRIPTION",
                "BROKEN_LINK",
                "MERGE_RESIDUE",
                "PASSIVE_OPT_IN",
                "PROMPT_POISON",
                "PATH_LEAK",
                "MISSING_VERIFICATION_GATE",
                "MISSING_MODULE_BOUNDARY",
                "ORPHAN_FILE",
            ):
                self.assertIn(expected, codes, f"Expected audit_skill to catch {expected}, got {codes}")

            # Verify CLI exits non-zero under --strict
            proc = subprocess.run(
                [sys.executable, str(AUDIT_SCRIPT), str(root), "--strict"],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 1)

    def test_skill_forge_passes_own_strict_audit(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(AUDIT_SCRIPT), str(SKILL_ROOT), "--strict", "--fail-on-warnings"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, f"Self-audit failed:\n{proc.stdout}\n{proc.stderr}")


if __name__ == "__main__":
    unittest.main()
