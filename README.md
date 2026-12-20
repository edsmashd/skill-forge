# Skill Forge

A cross-agent meta-skill for authoring, upgrading, and empirically validating high-ceiling agent skills that surpass procedural how-to manuals.

Works across **Antigravity**, **Claude Code**, **Codex**, **Cursor**, and **Gemini CLI**.

## Why Skill Forge

Most agent skills read like timid step-by-step checklists with vague adjectives (`"high quality"`, `"clean"`, `"thorough"`) and zero external proof. **Skill Forge** fuses four disciplines into one lean, progressive-disclosure system:

1. **Unreasonable Ambition:** named external reference bars, 10x measurable targets, orthogonal divergence + grafting, Delete First, and First-Principles Bedrock Reconstruction.
2. **Make No Mistakes Rigor:** 3-tier Scope Calibration, locked spec-before-build contracts, Known-Bad-First tests, Builder != Verifier 50/50 blind adjudication, and bounded retry-vs-replan.
3. **Ruthless Leanness (Code Over Prose):** `<= 280`-char frontmatter, `<= 200`-line hub, `<= 180`-line delta-only modules with positive & negative boundaries, mechanical checks moved into `scripts/` (`0` prompt tokens), and cross-model portability.
4. **Precision Agent Vocabulary:** situational domain lexicons (systems, UI/UX, game feel, 3D/rendering, delusional targets, numeric-diff loops) paired 1:1 with concrete methods and checks.

## Layout

- [SKILL.md](SKILL.md) — Lean entry hub (`<= 165` lines)
- [references/agent-vocabulary.md](references/agent-vocabulary.md) — Situational precision vocabulary & delusional target matrix
- [references/ambition-and-rigor.md](references/ambition-and-rigor.md) — Fusing ambition, verification rigor, and anti-bloat promotion
- [references/anti-patterns-and-tuning.md](references/anti-patterns-and-tuning.md) — Prompt-poison purge list, Claude/Gemini/Codex portability, 18 failure states
- [references/validation-and-ablation.md](references/validation-and-ablation.md) — Known-bad proofs, 50/50 blind dry-runs, and `open_rate` audits
- [scripts/audit_skill.py](scripts/audit_skill.py) — Zero-dependency deterministic skill auditor
- [tests/test_audit_skill.py](tests/test_audit_skill.py) — Known-bad-first and self-audit tests

## Quick Start

Install into your agent skills directory (for example `~/.agents/skills/skill-forge`), then audit any skill deterministically:

```bash
python scripts/audit_skill.py /path/to/your-skill --strict --fail-on-warnings
python tests/test_audit_skill.py -v
```

## License

Licensed under the MIT + NO CLAUDE License (MITNC-1.0) — see [LICENSE](LICENSE) and [references/provenance.md](references/provenance.md).
