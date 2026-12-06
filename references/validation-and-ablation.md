# Empirical Skill Validation, Known-Bad Proofs, and Blind Ablation

Read at Step 6 before declaring any authored or upgraded skill production-ready.

A skill is unvalidated prose until three proofs hold: (1) its mechanical checks fail on broken inputs, (2) its own structure passes strict linting, and (3) a fresh agent executing with the skill measurably beats a fresh zero-skill (or old-skill) baseline under blind grading.

---

## 1. Gate 1: Known-Bad-First Proof

Before trusting exit code `0` from any validator script bundled with the skill:
1. Build a concrete **known-bad fixture** violating each major invariant the script claims to guard (e.g., oversized description, missing negative module boundary, broken relative link, path leak, passive opt-in hedge, unanchored fluff, missing verification gate).
2. Run the script against the known-bad fixture and verify it exits non-zero (`1`) and emits the exact expected diagnostic codes.
3. Run the script against a **known-good fixture** and the skill itself, verifying exit `0` with zero errors and zero warnings.
4. Keep both fixtures in `tests/` so future edits cannot silently weaken the check.

---

## 2. Gate 2: Deterministic Structural & Craft Lint

Run both the skill's own auditor and (when installed) `consolidate-skillz/scripts/lint_compiled_skill.py`:

```bash
python "<skill-forge-dir>/scripts/audit_skill.py" "<target-skill-dir>" --strict --fail-on-warnings
```

Verify:
- `description <= 280` chars with clear positive triggers and negative boundary (`Not for ...` / `Skip for ...`).
- Hub `SKILL.md <= 200` lines; every `modules/**/SKILL.md <= 180` lines with `When to invoke` and `When NOT to invoke`.
- Zero broken links, zero orphan files, zero path leaks, zero merge residue, zero passive opt-in hedges on gates, zero legacy prompt poison.
- Every numeric threshold cited in markdown matches constants in `scripts/`.

---

## 3. Gate 3: Blind Dry-Run & 50/50 Adjudication (Scope A & Scope C)

### Step A: Pre-Register the Task and Prune Rule
Pick 1–2 realistic tasks that stress the skill's hardest rules (edge cases, anti-slop discipline, verification gates, module routing). Before running anything, lock the acceptance threshold:
- **New skill (Scope A):** `skill_score - zero_skill_score >= +2.0` (on a 10-point rubric) with `0` critical defects.
- **Upgraded skill (Scope C):** `new_skill_score >= old_skill_score + 1.0` OR equal quality at `>= 30%` lower always-on token cost.
- **Prune rule:** Any reference or module with `0%` `open_rate` across tasks that should have used it is dead weight—delete it, inline its 3-line core, or sharpen its hub routing link.

### Step B: Run Isolated Fresh Contexts
Spawn fresh subagents (or clean isolated sessions) differing **only** in whether the skill is loaded:
- **Condition A (`with_skill`):** loads the new skill + task brief.
- **Condition B (`baseline`):** zero-skill baseline (or previous skill version for Scope C) + identical task brief.
- Record `files_opened` for Condition A to audit module/reference reachability.

### Step C: 50/50 Blind Grading
Strip all identifying labels, paths, and skill names; randomize submission order (`CAND_A`, `CAND_B`):
- **50 pts Mechanical Probes:** deterministic scripts, schema/lint checks, rendered measurements, or automated tests run against each output.
- **50 pts Blinded Fresh-Context Judge:** pass only the task prompt, named reference bar, anonymized artifacts, and probe results to a fresh judge with commit-first rubric rules and an automatic `critical_defect` veto.

### Blind Judge Prompt Template
```text
You are grading two anonymized agent outputs (CAND_A, CAND_B) for the task below.
Do not guess which condition produced which output. Assume defects remain until evidence proves otherwise.

1. First, state 4 concrete invariants a top-1% practitioner output MUST satisfy for this task (commit-first).
2. Inspect mechanical probe results and both artifacts against those invariants and the named reference bar.
3. Score each candidate 0-10:
   - Mechanical correctness & verifiable proof (0-4)
   - Domain craft, precision, and freedom from generic slop (0-4)
   - Restraint, clarity, and absence of defects/unearned complexity (0-2)
4. Flag critical_defect: true for any fabricated proof, broken artifact, or skipped hard gate.
5. Return a structured verdict naming the winner, per-axis scores, 1 concrete strength, and 1 concrete weak point per candidate.
```

---

## 4. Defect Promotion After Validation

If the dry-run exposes a failure mode:
1. Promote the fix down the anti-bloat ladder: deterministic check in `scripts/` first, profile/fixture second, concise 1–2 line rule with **why** last.
2. Re-run `audit_skill.py --strict` and the failing dry-run case before shipping.
