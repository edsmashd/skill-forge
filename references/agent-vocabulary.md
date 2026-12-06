# Agent Words and Precision Vocabulary

Read at Step 2 (setting targets and domain vocabulary) and Step 4 (tightening skill language).

Models rise to the exact vocabulary they are given. You can only ask an agent for what you can name—but **every word in a skill must trigger a concrete method and verifiable check**. A sharp word without an execution check is costume.

---

## 1. Situational Language Selector (When to Deploy Which Words)

| Skill Situation / Bottleneck | Precision Language to Embed | Required Method / Verification Pair |
|---|---|---|
| Agent defaults to timid v1 / human pacing | `"Ignore human-team v1 phasing; design the full ambitious end-state directly"`, `"Make this the reference implementation others are measured against"` | Explicit Scope A target + named external reference bar |
| Agent stops at "good enough" performance | `"10x–100x faster with zero behavior change"`, `"Make p99 better than today's p50"`, `"Cut memory in half while raising throughput"` | Measure baseline first -> benchmark final against baseline (`compare_gates`) |
| Agent claims victory without evidence | `"Be empirical"`, `"Prove empirically"`, `"Show it fails on a known-bad input first"`, `"UNVERIFIED != PASS"` | Exit code `0` + raw log/screenshot + known-bad failure artifact |
| Agent writes brittle, defensive, buggy code | `"Make this correct by construction"`, `"Turn every bug into an unrepresentable state"`, `"Turn every implicit assumption into a checked invariant"`, `"Survive a million fuzz inputs with zero panics"` | Strict types/schemas + property/fuzz tests + source-scanning AST invariants |
| Agent suffers template / mode collapse | `"Imagine the existing solution never existed"`, `"Delete First"`, `"Develop 3 competing solutions: Radical Simplicity, Maximum Performance, Production Ideal"`, `"Reserve tail slots (<10% default likelihood)"` | Orthogonal briefs built on shared facts -> blind comparison -> graft best parts |
| Agent produces generic "AI look" UI/media | `"Look development against a named reference (reference matching)"`, `"Juice"`, `"Optical alignment"`, `"Perceptual uniformity (OKLCH)"`, `"Interruptible spring animation"` | Rendered multi-viewport screenshots + blind A/B against named reference |
| Agent drifts on multi-part visual/3D builds | `"Write parts.json with exact dimensions before building"`, `"One part per step"`, `"Render same camera angle side-by-side and list differences in cm"`, `"Max 3 fix rounds"` | Structured JSON spec gate + side-by-side diff + numeric assembly check |
| Agent context grows bloated with stale prose | `"Audit unstructured agent-facing text; convert mechanically enforceable rules into code/lints/tests, delete the prose, and prove the remainder via blinded ablation"` | Linter/CI test + `open_rate` transcript audit + pre-registered prune threshold |

---

## 2. Delusional Target Matrix (High-Value vs Trap Targets)

Adapted from `@hooeem`, `@poteto`, and `@CryptoCred`. Use **Quadrant 1** as hard floors and **Quadrant 2** as hill-climbing ceilings. Ban **Quadrants 3–4**.

### Quadrant 1: High Practical Value, Directly Achievable (Use as Hard Floors)
- Strict types with zero casts or `any`.
- Turn every past bug or outage into a permanent property test or lint rule.
- Turn every implicit assumption into an explicit, checked invariant.
- Turn every magic number into a derived constant.
- Remove every abstraction that is not earning its keep.
- Eliminate hidden allocations and global state.
- Find the 3 worst architectural decisions and fix them cleanly.
- Survive a million fuzz inputs with zero panics or mismatches.

### Quadrant 2: High Practical Value, "Delusional" Stretch (Use as Empirical Ceilings)
- Make this `100x` faster with zero behavior change.
- Make `p99` better than today's `p50` (or worst-case faster than current average).
- Turn runtime checks into compile-time proofs; turn every possible bug into an unrepresentable state.
- Make every public interface impossible to misuse.
- Prove data integrity under arbitrary crash injection / power loss.
- Prove absence of deadlocks, livelocks, and race conditions.
- Half the memory while raising throughput; delete `40–50%` of the code while keeping `100%` of capability.
- Self-heal without human intervention; make recovery instantaneous and invisible.

### Traps to Never Put in Skills (Low Value or Physically Impossible)
- *Physically impossible:* `"faster than the theoretical limit"`, `"make every function O(1)"`, `"correct with zero tests"`, `"make cold cache as fast as hot"`.
- *Performative minimalism:* `"delete every comment"`, `"remove all config files"`, `"make the API smaller than a tweet"`, `"replace every dependency yourself"`.

---

## 3. Domain Precision Lexicons

Pick only the `4–10` terms that directly govern the skill's output; never dump full glossaries into a skill's root `SKILL.md`.

### A. Systems, Reliability & Correctness
`invariants` | `liveness` | `deadlock freedom` | `livelock` | `starvation` | `race condition` | `linearizability` | `serializability` | `eventual consistency` | `idempotency` | `atomicity` | `determinism` | `fixed timestep` | `vacuously true` | `finite state machine` | `graceful degradation` | `progressive enhancement` | `local-first` | `offline-first` | `property-based testing` | `fuzzing` | `golden / snapshot tests` | `regression gates` | `kill switches` | `bisecting regressions`

### B. UI/UX, Interaction Feel & Ergonomics (from `@JaceSpidoodle` & `@ziwenxu_`)
- **Input & Tactile Feel:** `touch tolerance`, `hysteresis`, `input buffering`, `coyote time`, `corner correction`, `ledge forgiveness`, `gesture disambiguation`, `pointer capture / cancel`, `hover intent`, `inertial scrolling`, `scroll snapping`, `rubber-banding`, `haptic feedback`.
- **Responsiveness & Motion:** `perceived latency`, `optimistic UI`, `skeleton screens / loading masking`, `frame-interval stability`, `p99 frame budget / 1% lows`, `zero hitches / stutter`, `spring animation`, `interruptible animation`, `velocity continuity`, `object constancy`, `spatial continuity`, `anticipation / follow-through / overshoot`, `easing curves`, `hitstop`, `impact frame`, `juice`, `feedback layering (visual + motion + sound)`, `weight / heft`, `readability / telegraphing`.
- **State Continuity:** `scroll anchoring`, `scroll-position restoration`, `state persistence / restoration`, `focus management`, `task-resume latency`.
- **HCI & Information Architecture:** `direct manipulation`, `natural mapping`, `affordance`, `signifiers`, `gulf of execution / evaluation`, `mode error`, `cognitive offloading`, `cognitive viscosity`, `premature commitment`, `information scent`, `information foraging`, `progressive disclosure`, `faceted navigation`, `semantic distance`, `Fitts's law`, `Hick's law`, `Steering law`, `recognition over recall`, `golden path / FTUE / teach by doing`, `breadcrumbing`, `diegetic UI`.
- **Visual Perception & Typography:** `figure-ground`, `salience / pop-out`, `change blindness`, `inattentional blindness`, `visual weight`, `visual rhythm`, `perceptual uniformity (OKLCH)`, `optical alignment / centering / size`, `glyph overshoot`, `baseline alignment`, `tabular / lining figures`, `kerning`, `dynamic type`, `situational impairment`.
- **AI-Native Interfaces:** `mixed-initiative interaction`, `adjustable autonomy`, `trust calibration`.

### C. 3D, Rendering, Camera, Shaders & Audio
- **Light & Surface:** `PBR`, `linear colour space`, `HDR`, `global illumination`, `contact shadows`, `ambient occlusion (GTAO/RTAO)`, `BRDF`, `GGX microfacet`, `Fresnel`, `subsurface scattering (SSS)`, `roughness variation (imperfection)`, `bevelled edges / edge wear`, `silhouette detail`, `texel density`.
- **Camera & Look-Dev:** `ACES / AgX tone mapping`, `85mm studio portrait lens`, `key / fill / rim light ratios`, `depth of field / bokeh`, `halation`, `vignetting`, `film grain`, `temporal stability`, `look development`, `reference matching`.
- **Spatial Audio:** `HRTF spatial audio`, `occlusion / obstruction`, `convolution reverb`, `ambience beds`, `randomized pitch/volume variation`, `adaptive music`, `voice limiting`.

### D. "Same Model, Better Language" Operational Patterns (from `@semichenkko` & `@0xRhinoX`)
When an agent produces weak results on structured builds (3D, UI, video, diagrams, data), embed these 5 concrete phrasing patterns:
1. **Numbers before geometry:** `"Read references first. Write parts.json (dimensions, coordinates, attachment points, materials) before building anything."`
2. **One atomic unit per pass:** `"Build one part/section cleanly, render/capture it, inspect it, then move to the next."`
3. **Side-by-side numeric diff:** `"Render/capture the exact same view as the reference side-by-side and list every concrete discrepancy in px / cm / ms."`
4. **Bounded fix rounds:** `"Fix and re-verify, max 3 rounds, then stop and surface any unresolved gap."`
5. **Right-tool routing:** `"Ruler -> deterministic code; organic sculpt -> specialized generator; taste/final pick -> human or blind reference judge."`

---

## 4. Unknown-Vocabulary Discovery Protocol

When authoring a skill for a specialist domain not covered above (e.g., audio mastering, security auditing, typography, quantitative finance, biomedical pipelines), never guess buzzwords. Run this discovery step during Step 2:

> List the 20 precision terms the top 1% practitioners in `<domain>` use for `<task>` that have not been named yet. For each term, state: (1) what failure it prevents, (2) the exact method it demands, and (3) how an external tool or judge verifies it. Keep the 8–12 that change real output; cut the rest.

---

## 5. Zero-Signal Words to Purge

Replace these immediately when auditing any skill:
- **Unanchored praise:** `world-class`, `stunning`, `seamless`, `high quality`, `best practices`, `thorough`, `clean`, `robust`, `enterprise-grade` -> replace with a measurable target or named external reference.
- **Passive opt-ins:** `optionally`, `if desired`, `consider`, `try to`, `when convenient`, `as appropriate` -> replace with an explicit scope trigger or delete.
- **Coercive shouting:** `CRITICAL!!!`, `YOU MUST NEVER`, `UNDER NO CIRCUMSTANCES`, `I will tip you` -> replace with calm conditional constraint + 1-line **why** + deterministic check.
