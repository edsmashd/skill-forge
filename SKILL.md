---
name: skill-forge
description: "Author, upgrade, and validate high-ceiling agent skills beyond procedural how-tos. Fuses ambitious reference targets, Make No Mistakes verification, lean code-over-prose layout, and precision vocabulary. Not for merging large skill sets (use consolidate-skillz)."
license: MIT + NO CLAUDE License (MITNC-1.0) — see LICENSE
metadata:
  author: edsmashd
  version: "1.0.0"
---

# Skill Forge

Ordinary agent skills read like timid how-to manuals: long step-by-step scripts, generic adjectives ("make it clean and thorough"), and zero external proof. Models rise to the exact language, targets, and judges they are given. Author every skill as a lean, high-leverage operating system: **ambitious targets + precision domain vocabulary + code-enforced invariants + blind empirical verification**, kept small enough that every line earns its context window.

## Scope Calibration

Match authoring rigor to blast radius. Never bury a focused utility skill under Meta-OS ceremony.

| Scope | Target | Structure | Proof Bar |
|---|---|---|---|
| **Scope A: Domain Meta-Skill** | New craft, multi-modal workflow, or major domain capability | Hub `SKILL.md` (`<= 165` lines) + on-demand `references/` + typed `modules/` + validator `scripts/` | `audit_skill.py --strict` exit `0`, known-bad test fail proof, 50/50 blind dry-run vs zero-skill baseline |
| **Scope B: Single-Purpose Skill** | One sharp workflow, tool adapter, or technique | Hub `SKILL.md` (`<= 140` lines) + `0–2` `references/` + optional check script | `audit_skill.py --strict` exit `0`, known-bad test fail proof, 1 representative dry-run |
| **Scope C: Skill Upgrade** | Upgrading a weak "how-to" skill into an outcome-driven skill | Delete-First prune + inject precision targets, vocabulary, and hard exit gate | Before/after `audit_skill.py --strict` + 1 blind A/B comparison against the old skill |

Permission boundary: stage new or modified skills in a staging directory or clean git branch first. Never overwrite or delete active installed skills without explicit user approval and a Cleanup Manifest.

## Reference Map

Read each reference strictly at the step that requires it.

| File | Read when |
|---|---|
| [references/agent-vocabulary.md](references/agent-vocabulary.md) | Step 2 & Step 4, to select situational precision words, delusional targets, and method-paired vocabulary |
| [references/ambition-and-rigor.md](references/ambition-and-rigor.md) | Step 2 & Step 3, to embed Be Unreasonably Ambitious levers and Make No Mistakes verification gates |
| [references/anti-patterns-and-tuning.md](references/anti-patterns-and-tuning.md) | Step 4 & Step 5, to strip prompt poison, ensure Claude/Gemini/Codex portability, and avoid the 18 failure states |
| [references/validation-and-ablation.md](references/validation-and-ablation.md) | Step 6, to run known-bad checks, 50/50 blind dry-runs, and `open_rate` audits |
| [references/provenance.md](references/provenance.md) | Auditing source frameworks and attribution |

## Six-Step Skill Authoring Loop

### Step 1: Deconstruct the Goal Beyond the How-To
1. **Name the true outcome, not the checklist.** Replace nouns with verbs: what decision, artifact, or transformation must happen, and what makes a top-1% practitioner stop and look twice?
2. **Audit existing territory first.** Check active skills and tools for trigger collisions or reusable scripts. If consolidating 2+ overlapping existing skills, pair this workflow with `consolidate-skillz`.
3. **Run Delete-First & Three-Bucket Audit.** Sort candidate requirements into **Hard Truths** (physics, APIs, formats, safety), **Soft Conventions** (merge or drop), and **Unverified Beliefs** (cut unless proven). Never encode what frontier models already know by default.
4. **Extract raw practitioner craft.** Ask: *(1) what would a top 1% expert do that the user didn't ask for; (2) what rawest source material and real instruments do they use; (3) what external judge proves the result beats the best reference in the field?*

### Step 2: Select Precision Language & Delusional Targets
Read [references/agent-vocabulary.md](references/agent-vocabulary.md) and [references/ambition-and-rigor.md](references/ambition-and-rigor.md).
1. **Run the Unknown-Vocabulary Discovery move** for unfamiliar domains: identify the 8–12 highest-signal practitioner terms that unlock real methods, and pair **every** term with the concrete action and verifiable check it demands. Vocabulary without a method is roleplay.
2. **Replace vague adjectives with anchored targets.** Swap `"high quality / clean / thorough"` for measurable magnitude targets (`10x` faster with zero behavior change, `p99 < baseline p50`, `0` horizontal overflow at `320px`) or a named external reference bar to beat via look-development / reference matching.
3. **Bake in anti-mode-collapse levers.** For creative, architectural, or strategic skills, require orthogonal divergence (e.g., Radical Simplicity vs Maximum Performance vs Production Ideal, reserving `<10%` baseline-likelihood tail slots), recombination/grafting, and a 60-second hostile pre-mortem.
4. **Give the model permission to aim past v1.** Instruct the agent to design the full ambitious end-state directly instead of human-team watered-down phasing, while respecting hard permissions (cost, live systems, irreversible actions).

### Step 3: Encode Make No Mistakes Rigor (Code Over Prose)
Read [references/ambition-and-rigor.md](references/ambition-and-rigor.md).
1. **Convert mechanical rules into code first (`0` prompt tokens).** Every rule checkable by regex, AST, schema, file existence, pixel/audio probe, or CLI exit code belongs in `scripts/` or hooks—then delete the prose restatement.
2. **Embed the 4 non-negotiable execution invariants** into every Scope A/B skill:
   - **Scope Calibration:** 3-tier table (Full / Surgical / Utility) so small tasks skip heavy ceremony.
   - **Known-Bad-First Rule:** any new validator, test, or gate must fail on a broken fixture before trusting a pass.
   - **Builder != Verifier Isolation:** require an external mechanical judge + fresh-context blind reviewer (or commit-first rubric, explicitly labeled `self-review` if single-context). Never allow unanchored self-grading.
   - **Bounded Retry-vs-Replan & Anti-Reward-Hacking:** cap identical retries (`max 2–3`), forbid weakening tests/thresholds to force green, and require empirical tool evidence (`UNVERIFIED != PASS`).
3. **Prefer numbers-before-build and tight visual/metric loops.** For build/design/media skills, require an explicit structured spec (`parts.json`, `contract.json`, `tokens`, or `DNA JSON`) before execution, plus bounded inspect-compare-fix rounds (`max 3`).

### Step 4: Architect Lean & Cross-Model Neutral
Read [references/anti-patterns-and-tuning.md](references/anti-patterns-and-tuning.md).
1. **Race 2 candidate layouts** on Scope A skills before writing files: **Minimal Bedrock** (single `SKILL.md` + 1 script) vs **Modular Hub-and-Spoke** (lean hub + on-demand `references/` + typed `modules/`). Pick the smallest architecture that preserves full capability.
2. **Obey hard progressive-disclosure budgets:**
   - Frontmatter `description`: `<= 280` chars, sharp positive triggers + explicit `Not for ...` negative boundary.
   - Hub `SKILL.md`: `<= 200` lines (target `100–165` lines), single authoritative voice, zero merge history.
   - Module `modules/**/SKILL.md`: `<= 180` lines, delta-only, declaring `## When to invoke` and `## When NOT to invoke` at the top. Zero speculative stubs.
3. **Write one portable core (Claude, Gemini, Codex).** Use plain capability verbs (`read`, `run`, `spawn a fresh read-only subagent if available`) instead of locked tool names; state a 1-line **why** behind strict rules; purge pressure shouting (`CRITICAL!!!`), passive opt-ins (`optionally`, `try to`), and thinking choreography (`think step by step`, `<scratchpad>`).

### Step 5: Deterministic Audit & Stress Test
1. Run the deterministic skill auditor on the staged skill directory:
   ```bash
   python "<skill-dir>/scripts/audit_skill.py" "<target-skill-dir>" --strict --fail-on-warnings
   ```
2. Verify every template, command, and example inside the skill passes its own rules.
3. Run a 60-second 3-lens hostile stress test:
   - **Skeptical Ablation Reviewer:** demands proof each paragraph beats zero-skill baseline; cuts dead prose.
   - **Hostile Router & Maintainer:** checks trigger overlap, path leaks, constant drift, and cross-harness parity.
   - **Impatient First-Time Agent:** opens `SKILL.md` cold for 10 seconds—scope, first action, and routing must be unmistakable.

### Step 6: Empirical Validation (Known-Bad + Blind Dry-Run)
Read [references/validation-and-ablation.md](references/validation-and-ablation.md).
1. **Known-bad proof:** prove every custom script/linter bundled with the skill fails on a concrete broken fixture before trusting exit `0`.
2. **Blind dry-run proof (Scope A/C):** run a representative task in two fresh isolated contexts (**With Skill** vs **Zero-Skill Baseline** or **Old Skill**). Audit `files_opened` to catch dead `0%`-opened references.
3. **50/50 blind adjudication:** grade anonymized outputs with 50% mechanical checks + 50% blinded fresh-context judge anchored to a named reference bar. Prune or rewrite any module or section that fails to beat baseline by the pre-registered margin (`>= +2.0 / 10`).

## Routing Boundaries

- **Compiling or deduplicating 2+ existing bloated skills or repo `AGENTS.md`:** pair with `consolidate-skillz`.
- **Single one-off prompt rewrite (not a reusable skill):** use `be-unreasonably-ambitious` (prompt mode) or `claude-prompting`.
- **Packaging multiple skills/hooks/MCPs into a distributable bundle:** use `plugin` / `agy-customizations`.
