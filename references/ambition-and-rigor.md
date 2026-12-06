# Fusing Ambition, Rigor, and Leanness Into Every Skill

Read at Step 2 and Step 3 to design a skill's operational mechanics without creating bloated ceremony.

---

## 1. The Four-Pillar Skill Blueprint

Every high-performing skill balances four forces. Removing any one breaks execution:

| Pillar | What It Prevents | How to Bake It Into a Skill |
|---|---|---|
| **1. Unreasonable Ambition** (`be-unreasonably-ambitious`) | Timid v1 defaults, mode collapse, human-politeness ceilings | Named external reference bar, 10x measurable targets (baseline -> target), Diverge-Compare-Recombine-Iterate, Delete First, tail-slot exploration (`<10%` likelihood), hostile pre-mortem |
| **2. Make No Mistakes Rigor** (`code-optimizer`) | Hallucinated passes, silent regressions, reward hacking, patch archaeology | Locked spec/contract before build, Known-Bad-First proof, Builder != Verifier 50/50 split, diff separation, bounded retry-vs-replan (`max 2–3`), `3x` clean runs for flaky/stateful targets |
| **3. Ruthless Leanness** (`consolidate-skillz`) | Context bloat, router collisions, dead modules, passive opt-in decay | Frontmatter `<= 280` chars, hub `<= 200` lines, modules `<= 180` lines with positive/negative boundaries, code-over-prose (`scripts/` = `0` tokens), 3-tier Scope Calibration |
| **4. Precision Language** (`agent-vocabulary.md`) | Generic "AI slop" outputs caused by vague adjectives | Domain practitioner vocabulary paired 1:1 with concrete methods and verifiable checks |

---

## 2. How to Embed Ambition Without Bloating the Skill

Do **not** copy-paste `be-unreasonably-ambitious` into every skill. Distill only the levers that move the needle in the target domain:

1. **Name the Altitude (Goal Beyond the Goal):**
   State in the opening 2 sentences what makes the output stop an expert cold—not merely "follow these steps."
2. **Require Baseline-First Magnitude or Reference Matching:**
   - *Measurable domains (code, perf, SEO, data):* require measuring the current baseline before setting a target, then hill-climb empirically against an automated metric.
   - *Taste/craft domains (design, video, writing, architecture):* require naming a concrete external reference bar (or extracting reference DNA first) and comparing rendered outputs side-by-side against it.
3. **Require Orthogonal Divergence ONLY Where Selection Matters:**
   - Do not ask for 5 variants of a 3-line bugfix.
   - On greenfield architecture, design, or strategy (Scope A), require `3` structurally distinct directions (e.g., **Radical Simplicity / Delete-First**, **Maximum Performance / Bold**, **Production Ideal / Wildcard**), built on shared facts/tokens, then **graft the best parts** from 2–3 candidates into the winner.
4. **Embed Felix's Depth Move as a Planning Gate:**
   Before locking a Scope A plan, check: *(a) rawest primary material used? (b) real domain instruments used instead of hand-waving? (c) external judge outside builder and user defined?*
5. **Embed a 60-Second Hostile Pre-Mortem Before Handoff:**
   `"Assume this shipped today and failed badly. Name the top 2 failure mechanisms and fix or test them before delivering."`

---

## 3. How to Embed Make No Mistakes Rigor Without Slowing Small Tasks

1. **Always Include a 3-Tier Scope Calibration Table:**
   - **Scope A (Full / Greenfield / Multi-layer):** Full spec/contract, divergence, mechanical probes, blind fresh-context review.
   - **Scope B (Surgical / Local Edit `<= 25%`):** Preserve existing conventions, minimal contract, targeted repro + fix + lint.
   - **Scope C (Utility / Audit / Lookup):** Direct tool or read-only module run, exit code `0` + raw evidence.
2. **Enforce Spec-Before-Build:**
   Require a concrete intermediate artifact (`contract.json`, `parts.json`, `style_dna.json`, `tokens.css`, or beat sheet) before generating the heavy output. Catching structural flaws in a 40-line spec is 20x cheaper than debugging finished output.
3. **Enforce Known-Bad-First for Every Gate:**
   Whenever a skill ships a validator script, lint rule, or test suite, require proving the check **fails** on a broken fixture (or unfixed baseline) before accepting exit `0`.
4. **Enforce Builder != Verifier (50/50 Split):**
   - **50% Out-of-Band Mechanical Probes:** CLI validators, AST/schema checks, real browser screenshots, audio/frame telemetry, exit codes.
   - **50% Blinded Fresh-Context Judge:** Strip builder narration, branch names, and labels; require commit-first expected invariants before inspecting the artifact; veto on critical defects. If single-context, require an explicit `self-review` label.
5. **Enforce Bounded Retry-vs-Replan:**
   - `< 2` identical failures -> fix root cause cleanly.
   - `2` identical root-cause failures or `>= 3` total local failures -> **stop patching symptoms**, inspect raw traces, replan the broken slice.
   - `2` consecutive waves with `0` measurable gain -> **stall exit** cleanly and report the real limit.
6. **Enforce Honest Output Reporting:**
   Require every skill's final report to include: verdict against target, proof commands/artifact paths, and **at least one honest weak point, blind spot, or assumption**.

---

## 4. The Anti-Bloat Promotion Ladder

When a skill hits a failure mode in real use, fix it in strict priority order (never default to adding another paragraph of markdown):

1. **Deterministic code, linter, schema, hook, or CI test** (`0` prompt tokens).
2. **Isolated profile / preset entry** (`profiles/`).
3. **Regression fixture** (`tests/fixtures/`).
4. **Concise 1–2 line rule with a 1-line WHY** (only when tiers 1–3 cannot express the judgment call).
