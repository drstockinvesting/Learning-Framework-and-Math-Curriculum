# Roadmap & Project Tracker
### Companion file to `framework.md`, `math-curriculum.md`, `prerequisite-map.md`, and `skills.csv`

This file tracks *process* — decisions, progress, and open work. The content documents hold *content* only. Keep the two separate; do not duplicate full content here, only pointers/summaries.

**This file is the single owner of open work.** Open Items previously lived in three places — here, in `framework.md`, and in `math-curriculum.md` — and the three lists disagreed. They are consolidated into the Backlog below.

---

## Project Files

| File | Layer | Revision rate | Hand-edited? |
|---|---|---|---|
| `framework.md` | Premise — general to any subject | Low | Yes |
| `math-curriculum.md` | Development — the Pre-K–12 linear progression | High | Yes |
| `skills.csv` | Source of truth for the atomic dependency graph | High | **Yes — edit this** |
| `build.py` | Generator: `skills.csv` → `prerequisite-map.md` | Low | Yes |
| `prerequisite-map.md` | Generated analysis | Every build | **No — never hand-edit** |
| `ROADMAP.md` | Process tracker | Every session | Yes |
| `DECISIONS.md` | Pending decisions, expanded for human judgment | As decisions resolve | Yes |
| `non-negotiable-skills.md` | Hand-curated critical-path spine, by track | Low-medium | Yes |

Edit `skills.csv`, re-run `python3 build.py` from the repo root. Everything in the map — full chains, reverse index, traffic counts, convention onsets — is derived.

---

## Premise Layer (Locked)
*Top-down assumptions, established first, changed rarely. Full text lives in `framework.md` — this is a pointer/summary only.*

- **Vision:** Four-part arc — parental readiness → birth-to-school-age parenting aims → K-12 teaching aims → post-K-12 self-sufficiency. Framework applies to life broadly; math is the subject in current focus.
- **Purpose:** A clean, simple, reasonable, effective approach to math education that keeps working and producing — stripping out commercial curriculum bloat and spin.
- **Design Philosophy:** All methods/approaches must be evaluated as **simple** (few moving parts), **certain** (works every time), **generalizable** (extends cleanly without modification). Final judgment on specific methods is the user's call — Claude flags, does not decide.
- **Developmental Model:** Piagetian stages (Sensorimotor → Preoperational → Concrete Operational → Formal Operational → Post-Formal extension to ~25), used for **order and minimum-requirement**, not age. Boundaries are fuzzy by design and personalized per learner — the stage sequence is what matters, not when someone reaches it.
- **Reasoning stance:** Inductive/deductive reasoning is not taught — it is innate. The framework provides *opportunities* to exercise, develop, and eventually bring that reasoning to conscious awareness.

**Derived principles** (also in `framework.md`, added after the original document): content dependency and level of mastery are separate axes; the output-form principle; skills become conventions once taught.

---

## Active Work
*What's currently being built or decided right now.*

- **Graph state:** **complete.** Every band Pre-K through Grade 12 authored at atomic grain — 279 skills, 595 edges, max chain depth 30. No stubs remain. (Synthetic division cut 2026-07-26, see Decision Log.)
- **Integrity:** zero unresolved references, zero cycles, zero backward-in-time edges, zero backward-developmental edges.
- **Next pass:** the simple/certain/generalizable filter, method by method, starting at the top of §1's direct-uses ranking, now under the Method Selection: Longitudinal Alignment refinement (`math-curriculum.md`, ruled 2026-07-27) — a recurring concept's full teaching sequence is evaluated as a chain, not grade by grade in isolation. #1, Understand division as the inverse of multiplication (Grade 3), reviewed 2026-07-27: passes at every stage in its chain (G3 arrays/fact-family → G6 symbolic undo → G8-9 undo of a new operation → G10-11 undo generalized to functions → G12 undo generalized to operators). #2, Plot a point on the coordinate plane (Grade 5), reviewed 2026-07-27: passes — G5 reuses Pre-K positional language rather than inventing new vocabulary; consumers either feed located points into new operations or generate points by rule and locate them the same way; G12 polar coordinates generalizes the underlying structure (origin + reference direction) rather than the literal procedure, ruled a valid call-back. #3 not yet started — paused in favor of the non-negotiable-skills pass below; resume when that's done.
- **Parallel track — non-negotiable skills: complete.** Doc requested a separate lens on the graph: which skills, if not genuinely mastered, cause structural/compounding damage rather than an isolated gap. Answerable exactly, since `skills.csv` edges are AND-relationships — a skill's downstream count is literally how many skills become unreachable without it. Curated into `non-negotiable-skills.md`, by track, since it's hand-picked judgment layered on generated data rather than a build output itself. All four tracks done 2026-07-27: Arithmetic → Algebra, Geometry, Trigonometry → Precalculus → Calculus, Statistics & Probability.
- **Blocked queue: cleared 2026-07-25.** All six items ruled.

---

## Backlog / Open Items
*Status options: Not Started / In Progress / Blocked / Done*

### Curriculum & dependency graph

| Item | Status |
|---|---|
| Decompose Grades 12–9 to atomic grain | Done — 2026-07-25 |
| Decompose Grades 8–6 to atomic grain | Done — 2026-07-25 |
| Decompose Grades 5–3 to atomic grain | Done — 2026-07-25 |
| Decompose Grades 2–Kindergarten–Pre-K to atomic grain | Done — 2026-07-25, including the Kindergarten band, which had no grade slot until this pass |
| Resolve the 2 conceptual-vs-sequential edges (midpoint ↔ mean, vertex/axis ↔ midpoint) | Done — 2026-07-25, encoded as `related_to` |
| Rule on the 4 skills ambiguous between convention and content (`prerequisite-map.md` §4b) | Done — 2026-07-25. Three ruled content; convert-linear-forms ruled a convention with a Grade 9 onset, dropping its edge into solve-by-elimination |
| Confirm order of operations as a Grade 5 convention | Done — 2026-07-25. Ruled content at introduction, convention thereafter; this refined the model for every convention, not just this one |
| Assign onset points to any further conventions named in the progression | Done — 2026-07-26. Reviewed all currently-terminal skills for the same shape (notational/representational, real prerequisites, zero downstream edges). Found one: sigma notation (G11) — Riemann sums (G12) express a sum conceptually without gating on the notation, per the output-form principle. Five now carry onsets: order of operations (G5), convert linear forms (G9), simplify a radical (G11), rationalize a denominator (G11), sigma notation (G11) |
| Name a node for "letter as unknown" below Grade 6 | Done — 2026-07-26. Ruled leave as-is: Grade 6 is likely the genuine inception point; no new node authored. See `DECISIONS.md` #7 |
| Rule on the orphaned measurement strand | Done — 2026-07-25. Ruled under-connected; three edges added. Telling time did not hold up and stays terminal |
| Decide whether telling time (G1) earns its place | Done — 2026-07-26. Kept: time-based word problems root back to telling time, even though no downstream skill currently expresses that in the graph. Remains terminal — see `DECISIONS.md` #5 |
| Decide whether scientific notation (G8) earns its place | Done — 2026-07-26. Kept: bridges exponent properties to practical/calculator use and conceptually to logarithms, though the logarithm tie is conceptual, not a solving prerequisite. Remains terminal — see `DECISIONS.md` #6 |
| Apply the simple/certain/generalizable filter to the Linear Progression | Not Started — Doc's call; methods brought one at a time, not pre-filtered |
| Rule on the §5 filter flags raised so far (synthetic division, special right triangles, quadratic formula ordering, long division) | Done — 2026-07-26. Synthetic division cut, special right triangles kept, quadratic formula ordering confirmed, long division edge confirmed as-is. See `DECISIONS.md` #1-4 |
| Decide whether Piagetian stage tags should be finer than per-band | Done — 2026-07-26. Ruled keep per-band. See `DECISIONS.md` #8 |

*Superseded: "Granular skill breakdowns below the current progression grain (if needed later)". That item was the parent of the whole decomposition effort and was still marked Not Started while the graph was already 179 nodes deep. Replaced by the per-band rows above.*

### Framework layer

| Item | Status |
|---|---|
| Pattern recognition & spatial reasoning — placement relative to number sense | Done — 2026-07-26. Ruled: both run parallel to number sense at Pre-K, not dependent on it; confirmed already modeled that way in `skills.csv`. Numeric pattern recognition would be the exception, needing number sense as a prerequisite. See `DECISIONS.md` #10 |
| Symbolic language (numerals, operators) vs. conceptual language (more/less/same) — timeline distinction | Done — 2026-07-26. Ruled: conceptual language precedes symbolic language developmentally; comparison symbols (>, <, =, ≠) come later still, curricularly. See `DECISIONS.md` #11 |
| Readiness markers — how to know a concept can be introduced with reasonable expectation of learning | Done — 2026-07-26. Ruled: a three-tier assessment model (general expectation, anecdotal expectation, individual assessment). Promoted to `framework.md` § Derived Principles. See `DECISIONS.md` #12 |
| Extension into post-12 reasoning (frontal lobe development continues to ~25) | In Progress — Doc's first-pass framing recorded 2026-07-26 (over-training vs. under-training depending on the student's path), explicitly flagged as still being workshopped. See `DECISIONS.md` #13 |
| Does the framework eventually warrant its own project, separate from the mathematics curriculum? | Done — 2026-07-26. Ruled: eventually yes, stays part of this project for now. The "math for strongly supported reasoning, not math for math's sake" stance promoted to `framework.md` § Derived Principles. See `DECISIONS.md` #14 |

---

## Decision Log
*Dated, one line per entry. Purpose: remember* why *a call was made, not just that it was.*

*Entries marked **[reconstructed]** were recovered from file evidence — `framework.md` §Derived Principles and the `note` column of `skills.csv` — rather than transcribed from the session that produced them. They record rulings that were made and applied but never logged here.*

- **2026-07-25** — Adopted Piagetian stages (S/PO/CO/FO/PF) as the developmental framework; agreed to treat stage *order* as fixed and stage *boundaries/timing* as fuzzy/personalized.
- **2026-07-25** — Confirmed U.S. scope-and-sequence (roughly Common Core shape) as the baseline for the Linear Progression — not yet filtered for necessity.
- **2026-07-25** — Established that Claude does not apply the simple/certain/generalizable filter unilaterally; user brings specific methods to evaluate.
- **2026-07-25** — Decided to split process tracking (this file) from content (framework doc) rather than blend them.
- **2026-07-25** — Scoped this project to foundational documentation only — no downstream content (games, lessons, marketing) inside this project.
- **2026-07-25** — Split the single framework document into a premise layer (`framework.md`) and a development layer (`math-curriculum.md`), on revision rate: the premise changes rarely, the curriculum often. **[reconstructed]**
- **2026-07-25** — Made `skills.csv` the single source of truth, holding *immediate* prerequisites only, with everything else generated. One edge, authored once; chains and traffic counts are derived, never hand-written. **[reconstructed]**
- **2026-07-25** — Content dependency and level of mastery are separate axes. Recognition and transfer belong to mastery, not content; a dependency structure that absorbs them stops being able to answer sequencing questions. Mastery is out of scope for now and taken as implied. **[reconstructed]**
- **2026-07-25** — The output-form principle: a skill that *produces* a result in some form does not depend on the skill that *transforms* that form. Where a form transformation genuinely gates something, the edge belongs on the downstream skill that needs that form as input. Derived from the √50 / distance-formula correction. **[reconstructed]**
- **2026-07-25** — Skills become conventions once taught. A convention carries an *onset point*, not consumer edges: before onset it gates nothing, after onset it is in force across all subsequent work. Modeling one as a prerequisite would require an edge to every downstream skill that could ever produce that output form. **[reconstructed]**
- **2026-07-25** — Pythagorean and distance-formula results may stand as an exact radical, an integer, or a decimal approximation. Radical simplification is not a gate on them. **[reconstructed]**
- **2026-07-25** — Midpoint roots in the Grade 1 sense of partitioning into halves. Mean-as-average is an instructional resemblance used to *explain* it after Grade 6, not a prerequisite — encoded as `related_to`, not as an edge. **[reconstructed]**
- **2026-07-25** — Standard deviation does not exist in Pre-K–12 content outside high-school statistics, and must not gate anything outside the statistics track. **[reconstructed]**
- **2026-07-25** — Added mean to the progression at Grade 6, to anchor the midpoint-as-average resemblance. **[reconstructed]**
- **2026-07-25** — Consolidated Open Items into this file. The three lists had drifted apart; the content documents now hold content only, per this file's own stated rule.
- **2026-07-25** — Deferred the four §4b convention/content rulings rather than guessing. All four stay modeled as content, keeping their edges, until ruled on.
- **2026-07-25** — When authoring a band, split a stub only where the halves have different prerequisites or different consumers — not for grain's own sake. Applied to transformations, integer exponents, and ratio; explicitly declined for rational-number operations, which the progression names as a single scope.

- **2026-07-25** — Pre-K → grade -1 and Kindergarten → grade 0, so Grades 1–12 keep their numbers and no existing ID or edge moves. Kindergarten previously had no grade slot at all despite being a named band with ~10 skills.
- **2026-07-25** — Concrete-to-abstract movement is modeled as *separate nodes per phase*, chained by prerequisite, rather than as one node with a note. Applied where the progression or `framework.md` names a concrete and an abstract form explicitly — not invented for every skill.
- **2026-07-25** — The graph's floor is Pre-K. Pre-K skills are roots. Where a root is honestly non-mathematical (positional language, numeral recognition — both Stage 1 language development), that is recorded in the `note` column rather than modeled as a node.
- **2026-07-25** — Added a Piagetian `stage` column and a matching integrity check: a prerequisite may never require a later developmental stage than the skill depending on it. Where the progression hedges ("CO transitioning to FO", "FO/PF"), the **minimum** stage named is recorded, per the Key's definition of the tag as a minimum requirement.
- **2026-07-25** — Rank load-bearing skills by *direct uses* rather than total downstream. Completing the graph made total-downstream count measure proximity to the root instead of importance; both rankings are now generated, with the caveat stating which answers which question.

- **2026-07-25** — Conventions are **two-phase**: content at the grade they are introduced, where they are ordinary skills with prerequisites, and a convention from the following grade, where they become a standing expectation rather than a gate. `kind` could not express this — it forced a node to be one or the other for its whole life — so conventions are now `kind=content` plus an `onset` column. This generalizes Doc's order-of-operations ruling to every convention in the graph.
- **2026-07-25** — Ruled the four §4b form-transformation skills. Simplify a rational expression, radical ↔ rational-exponent conversion, and standard → vertex form are content. Converting among linear forms is a convention with a Grade 9 onset, so its edge into solve-by-elimination comes out.
- **2026-07-25** — The orphaned measurement skills were under-connected rather than peripheral. Circumference rests on perimeter (circumference *is* perimeter generalized to a curve), decimal notation on money (a child's first two-place decimal), scale drawings on unit conversion. Telling time had no link that held up and remains terminal, deliberately, rather than being given a rationalized edge.
- **2026-07-25** — Removed the edge from half-angle identities to simplify-a-radical. Half-angle *produces* a radical rather than consuming a simplified one, so the edge violated the output-form principle — the same error the √50 / distance-formula ruling corrected. Caught by the new after-onset half of the convention audit.
- **2026-07-26** — Ruled the first three §5 filter flags, via `DECISIONS.md`. Synthetic division (G11): cut — confirmed zero downstream connections in `skills.csv`, per Doc's own rule that an unconnected fail-generalizable node gets cut. Special right triangles (G10): kept — they're the Pythagorean theorem specialized to two variables, and ground the unit circle in a familiar concrete case. Quadratic formula ordering (G9): confirmed as already correct — completing the square before the formula, since deriving the formula from the general quadratic is the intended payoff of the completing-the-square method, not a separate memorized artifact.
- **2026-07-26** — Ruled the fourth §5 filter flag and the two remaining orphaned-skill questions, via `DECISIONS.md`. Long division (G4): confirmed as-is — numeric and polynomial long division are the same algorithm, taught by direct reference back to the numeric procedure, not an inferred transfer. Telling time (G1): kept — time-based problems root back to it, though no downstream skill currently expresses that dependency; stays terminal. Scientific notation (G8): kept — bridges exponents to practical/calculator use and conceptually to logarithms, but the logarithm tie is conceptual (shared ancestor in integer exponent rules), not a solving prerequisite; stays terminal, no `related_to` edge added without a specific request to add one.
- **2026-07-26** — Ruled five more items via `DECISIONS.md`. "Letter as unknown" (#7): leave as-is — Grade 6 is likely the genuine inception point, no earlier node authored. Stage-tag granularity (#8): keep per-band. Grade 10 logic block placement (#9): leave as-is — informal statement-reason proof happens before Grade 10, but *formal* given-prove proof belongs there specifically because geometry at that level is uniquely tangible/definition-heavy in a way algebra isn't yet; the node's high traffic argues Grade 10 is the right home, not that it should move. Pattern recognition & spatial reasoning (#10): both run parallel to number sense at Pre-K (spatial reasoning clarified as positional/spatial vocabulary); confirmed `pk.pattern.extend_repeating` and `pk.geo.positional_language` are already independent roots in `skills.csv`, so no change was needed. Symbolic vs. conceptual language (#11): conceptual language (more/less/same) precedes symbolic language (numerals/operators) developmentally, with comparison symbols (>, <, =, ≠) coming later still, curricularly.
- **2026-07-26** — Ruled the final three framework-layer items via `DECISIONS.md`, closing out the original Backlog. Readiness markers (#12): a three-tier assessment model (general expectation from literature/curricular materials, anecdotal expectation from teacher experience, individual reality from direct assessment) — promoted to `framework.md` § Derived Principles as durable guiding content, not just a process ruling. Post-12 extension (#13): Doc explicitly flagged this as a first-pass framing still being workshopped (over-training vs. under-training depending on the student's eventual path) — left open, not promoted, not marked Done. Framework-as-own-project (#14): ruled eventually yes, stays part of this project for now; the underlying stance — "math for strongly supported reasoning," not "math for math's sake," applying and amplifying inductive/deductive reasoning via mathematical tools for reason-based rather than feelings-based conclusions — promoted to `framework.md` § Derived Principles alongside #12.
- **2026-07-26** — Assigned a fifth convention onset: sigma notation (G11), per pure authoring (not a decision — `DECISIONS.md` names this class of backlog row as work, not judgment). Checked every currently-terminal skill for the order-of-operations shape (real prerequisites, zero consumer edges, a notational/representational skill rather than an end-of-line topic). Sigma notation was the only match — Riemann sums (G12) express a definite integral as a sum conceptually but do not gate on the notation itself, per the output-form principle. `skills.csv` row updated with `onset=11`; `prerequisite-map.md` §4b regenerated with the new entry; rebuild clean (279 nodes, 595 edges, no integrity violations).
- **2026-07-27** — Doc's ruling: refined how the simple/certain/generalizable filter applies to teaching *methods* as the simple/certain/generalizable pass through the Linear Progression begins. A recurring concept is evaluated as its whole teaching sequence across grades, not one grade's method in isolation — the method at first introduction must be developmentally reachable *and* a genuine instance of the same structure the concept takes in its most general form, so nothing taught early needs to be unlearned later; as cognition matures, teaching calls back to the same idea and re-expresses it more generally. Superior/emergent methods are welcome but must clear both bars — the filter and in-practice developmental fit — not just one. The point is longitudinal alignment maximizing learning efficiency, not any single grade's method. Math-specific, so recorded in `math-curriculum.md` (new § Method Selection: Longitudinal Alignment) rather than `framework.md`'s general Derived Principles. Applied it to §1's #1 ranked skill, understand division as the inverse of multiplication (G3): passes at every stage of its 14-consumer chain. Added a TEACHING METHOD note to its `skills.csv` row recording the method (arrays/fact-family/missing-factor) and the call-back chain; rebuild clean.
- **2026-07-27** — Applied Longitudinal Alignment to §1's #2 ranked skill, plot a point on the coordinate plane (G5): passes. The G5 method reuses Pre-K positional language ("over and up") rather than inventing new vocabulary; its 14 consumers either feed located points into a new operation (slope, distance, midpoint, transformations, negative numbers/quadrants) or generate points by rule and locate them the same way (linear/quadratic/exponential/polynomial graphing). Doc ruled the G12 polar-coordinates case (`r, theta` instead of horizontal/vertical displacement) a valid call-back rather than a break: it generalizes the underlying structure — origin plus reference direction locates a point — not the literal procedure, with G11 standard position as the explicit bridge. TEACHING METHOD note added to the `skills.csv` row; rebuild clean.
- **2026-07-27** — Created `non-negotiable-skills.md` at Doc's request: a hand-curated critical-path spine, distinct from `prerequisite-map.md`'s traffic rankings. Since every edge in `skills.csv` is an AND-relationship, a skill's downstream count is literally how many skills become structurally unreachable without it — the raw ranking answers the question exactly, but is noisy (mixes true operation-level gates with skills that just sit near the Pre-K root). Curated Track 1 (Arithmetic → Algebra: counting → addition/subtraction → multiplication → division → fractions → decimals → negative numbers → algebraic symbol manipulation → exponents → polynomials/factoring → functions) and Track 2 (Geometry: spatial/shape sense → area-as-multiplication and the coordinate plane as the two bridges to the arithmetic spine → the Pythagorean theorem → transformations → Logic & Proof as required infrastructure for formal congruence/similarity → triangle relationships → right-triangle trig → coordinate geometry). Flagged that Logic & Proof (G10) is itself gated by an algebra skill (`write an algebraic expression`, G6), so formal geometry isn't actually separable from the algebra spine. Track 3 (Trig → Precalculus → Calculus) and Track 4 (Statistics & Probability) not yet curated.
- **2026-07-27** — Added Track 3 (Trigonometry → Precalculus → Calculus) to `non-negotiable-skills.md`. Same two-root pattern as Geometry: right-triangle trig ratios and functions converge at the unit circle and at Limits respectively. Chain: radians/standard position → unit circle definition → identities; exponentials → logarithms as the division-as-inverse pattern generalized again; polynomial/rational function skills (end behavior, simplify-by-factoring, domain restrictions, asymptotes/holes) named directly as Limits prerequisites; sequences feeding Riemann sums; Limits itself resting on a call-back to Grade 8 slope/rate-of-change, converging at `derivative_definition` — the single node every downstream Calculus skill passes through. Calculus has its own internal two-root convergence: antiderivatives (built on division-as-inverse) and Riemann sums (built on area-as-multiplication and finite series) meet at the Fundamental Theorem of Calculus.
- **2026-07-27** — Added Track 4 (Statistics & Probability) to `non-negotiable-skills.md`, completing all four tracks. Structurally distinct from the other three: thin-rooted and late-blooming — almost entirely Grade 12 content resting on a handful of Grade 2/6/7 seeds (bar graphs, mean, variability, sampling, probability models). Named this shape a **delayed failure**: unlike the other tracks, a weak link here produces no visible symptom for years, then collapses all at once in Grade 12 Statistics. Mean confirmed as a third instance of the division-as-inverse call-back (after Tracks 1 and 3). Hypothesis testing traced to Logic & Proof (Track 2); regression traced to the linear-equations spine (Track 1).

---

## Changelog
*Dated summary of what changed across the project files.*

- **2026-07-25** — Initial document created: Stage 1 (birth–early childhood), Stage 2 (Pre-K–12 concrete-to-abstract), Design Philosophy.
- **2026-07-25** — Added Vision section (four-part arc) and updated Purpose statement.
- **2026-07-25** — Added full Linear Progression, Pre-K through Grade 12, with Piagetian stage tags per skill.
- **2026-07-25** — Reordered document so Open Items sits at the end, after completed content, for better top-to-bottom flow. (Open Items itself has since moved to this roadmap file.)
- **2026-07-25** — Split `math-curriculum-framework.md` into `framework.md` (premise) and `math-curriculum.md` (development). **[reconstructed]**
- **2026-07-25** — Created `skills.csv`, `build.py`, and the generated `prerequisite-map.md`. Grades 12–9 authored at atomic grain — 179 skills. **[reconstructed]**
- **2026-07-25** — Split the combined irrational-numbers stub into *evaluate a perfect square root* and *approximate an irrational root*, per the output-form principle. **[reconstructed]**
- **2026-07-25** — Added the `kind` and `related_to` columns to `skills.csv`; added *mean* (Grade 6) and *partition into halves and fourths* (Grade 1). **[reconstructed]**
- **2026-07-25** — Imported all project files into version control for the first time.
- **2026-07-25** — Repaired `build.py`, which had drifted from `skills.csv` and would have deleted §4b on its next run. Added `related_to` handling, restored §4b generation from `kind`, made the §5 traffic figure computed instead of hardcoded (it read 90 against §1's 61), and derived the status and caveat text from the authoring frontier instead of hardcoded grade bands. The rebuild dropped backward-in-time edges from 2 to 0 — both had already been fixed in the CSV and were only mis-reported by the stale map.
- **2026-07-25** — Authored Grades 8, 7, and 6 to atomic grain. 38 stubs authored plus 4 new nodes; 4 new stubs added at the receding boundary. Graph went 237 → 245 nodes, 179 → 221 authored, 388 → 497 edges, chain depth 12 → 14. Stub boundary moved from Grade 8 to Grade 5.
- **2026-07-25** — Consolidated Open Items from `framework.md` and `math-curriculum.md` into this file's Backlog.
- **2026-07-25** — Added Kindergarten to the grade encoding (Pre-K → -1, K → 0) and a `stage` column to `skills.csv`, with a `build.py` check for edges that run backward developmentally. The check came up clean across all 497 existing edges.
- **2026-07-25** — Authored Pre-K through Grade 5 to atomic grain. 24 stubs authored in place plus 35 new nodes, including the entire Kindergarten band. Graph went 245 → 280 nodes, 221 → 280 authored, 497 → 595 edges, chain depth 14 → 30. **No stubs remain — the graph is complete.**
- **2026-07-25** — Reworked §1 to rank by direct uses as well as total downstream, and excluded conventions from the terminal-skills list since they are terminal by construction rather than orphaned.
- **2026-07-26** — Removed synthetic division (G11) from `skills.csv` per the §5 filter ruling in `DECISIONS.md` #1 — confirmed zero downstream connections before cutting. Graph: 280 → 279 nodes, 596 → 595 edges. `prerequisite-map.md` regenerated; rebuild clean.
- **2026-07-25** — Cleared the blocked queue. Added the `onset` column and rewrote §4b around the two-phase model, stating for each skill the grade it is content and the grade from which it is a convention. The audit now checks both phases; its new after-onset half immediately caught a real violation (half-angle → simplify a radical), which was removed. Added three measurement edges, dropped the convert-linear-forms edge, and rewrote §5's orphan observation now that one skill rather than four is affected. Graph: 595 → 596 edges; `kind=convention` and `kind=ambiguous` no longer appear in the schema.
