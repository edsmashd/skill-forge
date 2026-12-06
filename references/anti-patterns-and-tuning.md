# Anti-Patterns, Failure States, and Cross-Model Portability

Read at Step 4 (architecting and drafting) and Step 5 (pre-ship audit).

---

## 1. Purge on Sight (Legacy Prompt Poison)

Delete these patterns from every skill immediately:

| Pattern | Why It Degrades Modern Agents | Replacement |
|---|---|---|
| **How-to micro-scripting for judgment tasks** ("Step 1: brainstorm 3 ideas; Step 2: reflect...") | Caps native reasoning and produces templated outputs | State the target outcome, hard invariants, reference bar, and verification gate |
| **Pressure shouting** (`CRITICAL!!!`, `YOU MUST NEVER`, walls of `ALL CAPS`) | Triggers over-caution, timidity, or false refusals on Claude; adds noise on Gemini/Codex | Calm conditional rule + 1-line **why** + deterministic check |
| **Passive opt-in hedges** (`optionally run`, `try to`, `if desired`, `consider checking`) | Read as permission to skip verification under load | Bind unconditionally to a Scope tier, or delete |
| **Thinking choreography** (`think step by step`, `<scratchpad>`, `"explain your reasoning in the reply"`) | Handicaps native reasoning models and can trigger `reasoning_extraction` refusals | Delete completely; use effort/scope tiers and concrete output schemas |
| **Locked harness tool names** (`Bash`, `MultiEdit`, `invoke_subagent`, `mcp__foo__bar`) in core `SKILL.md` | Breaks portability across Claude Code, Antigravity, Codex, and Cursor | Use plain capability verbs (`run in shell`, `read file`, `spawn a fresh read-only subagent if available`); keep exact tool names only inside `modules/tools/` |
| **Unanchored self-critique** (`"review your work and improve it until great"`) | Builder bias inflates self-pass rates (`0.72 -> 0.94`) while real accuracy stays low | Pair mechanical probes with a fresh-context blind judge or commit-first rubric |
| **Merge/changelog archaeology** (`"merged from skill-x"`, `"on 2026-07-12 this broke so..."`) | Distracts execution and bloats activation context | Single authoritative voice in `SKILL.md`; keep history in `references/provenance.md` |
| **Personal/machine leaks** (`C:\Users\<name>\...`, `/Users/<name>/...`, fixed GPU specs) | Fails on other machines and leaks private data | Relative paths, env vars, dynamic runtime probing, or `profiles/_template/` |

---

## 2. One Portable Core Across Claude, Gemini, and Codex

Never maintain separate forked copies per model (`SKILL-claude.md`, `SKILL-gemini.md`). Write one portable core that satisfies all three model families simultaneously:

1. **For Gemini (Antigravity / Gemini CLI):**
   - Lead with a crisp Scope table, numbered phases, and exact CLI commands—cut philosophical preambles and heavy custom XML wrappers.
   - Put hard stop-and-prove gates at phase boundaries (`"Claim pass only after holding exit code 0 and inspecting rendered output"`).
   - Mark independent reads, audits, and variant builds as parallelizable.
   - Pair deterministic scripts with direct multimodal inspection of screenshots, frames, or audio where supported.
2. **For Claude (Opus / Sonnet / Fable):**
   - State a 1-line **why** behind strict rules so Claude generalizes accurately instead of over-triggering.
   - Never assume native audio hearing—mandate objective waveform/spectrogram/telemetry scripts before audio judgments.
   - Pair open-ended goals with a named external reference bar and known-bad test proof to prevent polite early stopping.
   - Anchor non-negotiable invariants directly in root `SKILL.md` and portable `scripts/`/`hooks/` (Claude plugins ignore third-party `rules/AGENTS.md`).
3. **For ChatGPT / Codex (GPT-5 / o-Series):**
   - Never script internal thought processes; specify exact end-state, edge cases, file paths, JSON/Markdown schemas, and exact verification commands.
   - Define explicit missing-dependency fallbacks (`"if X is absent, report MISSING and stop; never fabricate"`).
   - Ensure critical checks run via one self-contained CLI command.

---

## 3. Pre-Ship 18-Failure-State Checklist

Verify zero violations before Step 6 validation:

1. **Contradictory defaults** across files without explicit medium/domain scoping.
2. **Cross-file duplication** copy-pasting hub rules into modules or references.
3. **Franken-skill voice** with leftover merge notes or conflicting terminology.
4. **Prose replacing code** where a 30-line script, schema, or linter would verify mechanically.
5. **Dead-weight references** or modules never opened (`0%` `open_rate`) or unlinked orphans.
6. **Router trigger collisions** overlapping sibling skills' `description` keywords.
7. **Uncalibrated ceremony** missing 3-tier Scope Calibration.
8. **Example-vs-rule contradiction** where a bundled snippet violates the skill's own rules.
9. **Personal/machine leaks** (hardcoded home paths, usernames, static hardware assumptions).
10. **Passive opt-in dead rules** (`optionally`, `if convenient`, `try to`).
11. **Cross-harness parity drift** (critical rule exists only in one editor's rules file).
12. **Stale/model-handicapping guidance** (deprecated flags, legacy prompt cargo cult).
13. **Mushy conflict averaging** (`"aim for balanced values"` instead of a sharp falsifiable default).
14. **Speculative empty modules** with no real source craft behind them.
15. **Stale constant drift** where markdown and `scripts/` disagree on numeric thresholds.
16. **Unverified self-graded ship** with no known-bad proof or blind dry-run.
17. **Cross-model mismatch** (unported tool names, sensory assumptions, or shouting).
18. **Orphaned superseded skills** left active beside a newly compiled replacement.
