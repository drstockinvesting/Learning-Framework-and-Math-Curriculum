# Non-Negotiable Skills: The Critical-Path Spine

### Companion file to `skills.csv`, `prerequisite-map.md`, `math-curriculum.md`, and `ROADMAP.md`

> **Scope.** This document answers a different question than `prerequisite-map.md` does.
> The map's traffic rankings (§1) measure where a *method choice* propagates —
> useful for the simple/certain/generalizable filter, but dominated by proximity to the
> Pre-K root once the whole graph is authored (see the map's own caveat on that).
> This document asks: **which skills, if not genuinely mastered, do the most
> structural damage to everything built on top of them?**
>
> That question is answerable exactly, not just impressionistically, because every edge
> in `skills.csv` is an AND-relationship — a skill's prerequisites are all required, not
> alternatives. So a skill's full downstream count *is* the number of skills that become
> structurally unreachable without it. The raw ranking is noisy, though: it mixes true
> operation-level gates with skills that just happen to sit close to the root (naming
> shapes, sorting by one attribute) and score high for free. This document is the
> curated, hand-picked spine pulled out of that noise — organized by track, in teaching
> order, with the reasoning for why each link is non-negotiable rather than merely
> upstream.
>
> **Not generated.** Unlike `prerequisite-map.md`, this file is hand-curated judgment,
> not a mechanical build output. Traffic numbers cited below are pulled from the same
> `skills.csv` data but the selection and grouping are editorial. Do not treat this as a
> source of truth for the dependency graph itself — `skills.csv` remains that.
>
> **Revision rate:** Low-to-medium. Update when a new track is curated or when a change
> to `skills.csv` materially changes a cited number.

---

## How to read this

Each track is a chain of milestone skills — not every skill in that band of the graph,
only the ones where weak mastery is a well-documented, common failure point that
compounds silently (the student can still produce answers, but the *reasoning* underneath
degrades, and everything built on top inherits that weakness). Figures shown are **direct
uses** (skills that name this one as an immediate prerequisite) and **downstream**
(total skills structurally unreachable without it), both from `skills.csv`.

---

## Track 1: Arithmetic → Algebra

*Curated 2026-07-27. This is the trunk — nearly every other track eventually roots back
into it.*

**Counting & number sense (Pre-K–K)** — the floor everything else stands on
- Rote count 1-10 (263 downstream) → one-to-one correspondence (260) → cardinality (257)
- Without genuine cardinality — knowing the last count *is* the total, not just a
  recitation — addition has nothing to operate on.

**Addition/subtraction (K–Grade 2)** — concrete → abstract, each stage required before the next
- Add/subtract within 10 (objects) → within 20 (concrete → number line → mental) → place
  value (tens/ones, to 1000) → within 100/1000 with regrouping
- Regrouping is the first place a weak foundation becomes invisible-but-fatal: a student
  who never internalizes *why* carrying/borrowing works will fail multi-digit
  multiplication and long division later, with the failure untraceable back to here
  unless someone looks.

**Multiplication (Grade 2–4)**
- Repeated addition (242) → arrays (240) → multiplication facts (239 downstream, 10
  direct uses) → multi-digit multiplication (187)
- Multiplication facts is the highest direct-use node below Grade 3 — weak fact fluency
  here is the classic silent killer of every fraction, ratio, and algebra skill
  downstream.

**Division (Grade 3–4)**
- Division as the inverse of multiplication (230 downstream, **14 direct uses — the
  single widest branching point in the entire 279-node graph**) → long division (172)
- Everything from fractions to logarithms to antiderivatives resolves back to "undo an
  operation," rooted here. See `prerequisite-map.md` §4b / `ROADMAP.md` 2026-07-27 for
  the full call-back chain.

**Fractions (Grade 3–6)** — built directly on division
- Fraction as part-of-whole (207) → equivalent fractions (196, 11 direct uses) → compare
  fractions (158) → add/subtract like → unlike denominators (116/115) → multiply (118) →
  divide by a whole number (117) → divide fraction by fraction (116)
- A student who never gets *equivalent fractions* as a real concept (not a memorized
  cross-multiply trick) cannot do unlike-denominator addition honestly, and everything
  past that point becomes rote pattern-matching rather than math.

**Decimals (Grade 4–5)**
- Decimal notation as extension of fraction notation (167) → four operations with
  decimals (166, 9 direct uses)

**Negative numbers / integers (Grade 6–7)**
- Negative numbers and integers (155 downstream, 10 direct uses) → operate on rational
  numbers including negatives (113)
- This is where the number line itself expands. Weak mastery here doesn't just limit
  arithmetic — it breaks slope, solving equations with negative coefficients, and the
  entire coordinate plane.

**Algebraic symbol manipulation (Grade 6–8)** — the transition point itself
- Write an algebraic expression (189, 8 direct uses) → evaluate an algebraic expression
  (82) → solve a one-step equation (116) → multi-step equations (54) → solve a linear
  equation in one variable (20)
- "Letter as unknown." Everything past Grade 8 assumes this is solid.

**Exponents (Grade 8–9)**
- Integer exponent rules (87, 6 direct uses) → product/quotient/power-of-power rules
  (66/1/27) → zero/negative exponent rules
- Exponents are literally repeated multiplication, so this chain cannot stand without
  multiplication facts already being automatic.

**Polynomials & factoring (Grade 9)**
- Add/subtract polynomials (42) → multiply monomial×polynomial (60) → multiply
  polynomial×polynomial (53, 6 direct uses) → factor GCF (53, 7 direct uses) → factor
  trinomial (46)
- Factoring is unforgiving of a shaky foundation in a way earlier topics can mask — this
  is where weak arithmetic/exponent mastery becomes undeniable.

**Functions (Grade 9)** — the doorway out of pure algebra
- Is a relation a function (13) → evaluate a function at a value (37, 6 direct uses)
- Downstream counts drop sharply here, not because the concept matters less, but because
  this is the branch point where geometry/trig and precalc/calculus diverge into their
  own chains (Tracks 2 and 3).

---

## Track 2: Geometry

*Curated 2026-07-27. Geometry has two roots, not one — spatial/shape sense (its own
line, Pre-K onward) and the arithmetic spine (multiplication → area; the coordinate
plane → coordinate geometry). It also has an internal dependency most people wouldn't
expect: formal proof (Grade 10) is required infrastructure for congruence and similarity
criteria, and that Logic & Proof chain itself is gated by an algebra skill
(`g10.logic.conditional_statements` requires *write an algebraic expression*, Grade 6) —
so "geometry" at the proof level is not actually separable from the algebra spine.*

**Spatial/shape foundations (Pre-K–K)**
- Positional language: up/down, in/out, over/under (247 downstream) → name basic shapes
  (249) → name 2D shapes (248) → name 3D shapes (244)
- This is the geometry track's own root, parallel to counting rather than built on it
  (confirmed in `DECISIONS.md` #10 — pattern recognition and spatial reasoning run
  parallel to number sense at Pre-K, not dependent on it).

**Shape classification (Grade 1–4)**
- Compose 2D/3D shapes from smaller shapes (243) → categorize shapes by shared
  attributes (68, Grade 3) → angle types (67, Grade 4) → classify shapes by angle/side
  properties (13, Grade 4)
- A student who can't categorize by genuine shared attributes (not surface appearance)
  has nothing for congruence/similarity to formalize later.

**Area as an extension of multiplication (Grade 3)** — the bridge to the arithmetic spine
- Understand area as an extension of multiplication (128 downstream, 6 direct uses)
- This is the node that keeps geometry from becoming a second, disconnected set of
  formulas to memorize. Perimeter, composite area, volume, and the Pythagorean theorem
  itself all resolve back to "area is a multiplication," not a new idea per shape.

**Coordinate plane entry (Grade 5)** — the second bridge
- Plot a point on the coordinate plane (179 downstream, 14 direct uses — tied with
  division-as-inverse for the widest branching point in the graph)
- Everything in coordinate geometry (distance, midpoint, circle equations, coordinate
  proof) and half of Precalculus (standard position, polar coordinates) depends on this
  single node. See `ROADMAP.md` 2026-07-27 for the full call-back chain including the
  polar-coordinates generalization.

**The Pythagorean theorem (Grade 8)** — geometry's central hinge
- Apply the Pythagorean theorem (32 downstream), resting on area-as-multiplication,
  perfect-square roots (arithmetic spine), and angle relationships
- Everything in right-triangle trig, the distance formula, special right triangles, and
  (via the unit circle) all of Grade 11 trigonometry resolves back to this one theorem.

**Transformations (Grade 8)** — the concrete foundation for congruence/similarity, before formal proof exists
- Rigid motions: translation, reflection, rotation (44) → congruence via transformations
  (42) → dilation (30) → similarity via transformations (29)
- This is the CO-to-FO bridge: congruence and similarity are first established by
  *moving shapes and watching what's preserved*, concretely, a full two years before
  Grade 10 asks students to prove the same facts formally.

**Logic & Proof (Grade 10)** — required infrastructure, not an optional add-on
- Conditional statements (59 downstream, 4 direct uses) → law of detachment (51) →
  justify a step by citing a definition/postulate/theorem (48) → law of syllogism (5) →
  two-column proof (3) → paragraph/flow proof
- Congruence criteria (SSS/SAS/ASA/AAS/HL) *require* `justify_step` directly in
  `skills.csv` — a student cannot do Grade 10 geometry's core content without this chain
  first. See `DECISIONS.md` #9 on why formal (given-prove) proof is deliberately placed
  here rather than earlier.

**Congruence & similarity, formalized (Grade 10)** — the proof-based upgrade of Grade 8's transformation-based version
- Congruence criteria (40 downstream) → congruence statements → CPCTC
- Similarity criteria (28) → similar-figure proportions → scale factor ratios

**Triangle relationships (Grade 10)**
- Triangle angle sum (22 downstream, 5 direct uses) → exterior angle, triangle
  inequality, isosceles theorems (14), midsegment → concurrency points
- Polygon angle sums (7) → quadrilateral properties
- Triangle angle sum alone gates five further theorems; a shaky grasp here propagates
  into every polygon and circle theorem that follows.

**Right-triangle trigonometry (Grade 10)** — geometry's bridge into Grade 11 trig
- Pythagorean theorem → special right triangles (13) → define sine/cosine/tangent as
  side ratios (22, 3 direct uses) → solve for a side → solve for an angle (inverse trig)
  → elevation/depression word problems
- `define_ratios` is also a direct prerequisite of the unit circle (Grade 11) — weak
  trig-ratio fluency here is inherited whole by every trig identity and equation later.

**Coordinate geometry (Grade 10)** — combines the Pythagorean theorem with the coordinate plane
- Distance formula (5 downstream, 5 direct uses) → midpoint formula (4, 3 direct uses)
  → circle equation, coordinate proof, partition-a-segment
- Both formulas are the Pythagorean theorem and the halving concept respectively,
  applied to coordinates — not new facts to memorize (per the existing notes on both
  nodes in `skills.csv`).

---

## Track 3: Trigonometry → Precalculus → Calculus

*Curated 2026-07-27. Like Geometry, this track has two roots rather than one — right
triangle trig ratios (Track 2's endpoint, `g10.trig.define_ratios`) and functions
(Track 1's endpoint, `g9.fn.evaluate_function`) — which converge at the unit circle and
at limits, respectively. Calculus itself then has its own two-root structure inside it:
derivatives and integrals are built independently and converge a second time at the
Fundamental Theorem of Calculus.*

**Trigonometry (Grade 11)** — extends right-triangle trig to all angles
- Convert between degrees and radians (20 downstream) → place an angle in standard
  position (19, 3 direct uses) → define the trig functions on the unit circle (15, 4
  direct uses)
- The unit circle definition is the hinge: it requires `define_ratios` and the
  Pythagorean theorem from Track 2 *and* standard position built on the coordinate plane
  from Track 1 — everything from here treats trig as functions of a real number, not
  just triangle-side ratios.
- Evaluate special angles → use quadrant signs and reference angles → graph sine and
  cosine (4 direct uses) — graphing is itself a call-back to Grade 8 transformations and
  dilation (amplitude/period/phase shift *are* a vertical/horizontal stretch and shift,
  not new concepts).
- Pythagorean identities → sum/difference identities → double-angle identities. A
  weak grip on the unit circle definition makes every identity here a memorized list
  instead of a derived consequence — the single biggest place trig becomes "plug and
  pray" if rushed.

**Exponential & Logarithmic functions (Grade 11)** — the function-based generalization of exponents
- Evaluate an exponential function (16 downstream, 3 direct uses) → convert between
  exponential and logarithmic form (8 downstream, 3 direct uses) → evaluate a logarithm
  → apply log properties → solve exponential/logarithmic equations
- `convert_exp_log_form` is the actual "undo an operation" pattern from Track 1's
  division-as-inverse spine, applied to exponentiation — logs are not a separate topic,
  they're that same idea generalized one more time (see `ROADMAP.md` 2026-07-27 and
  `skills.csv`'s note on this exact node).

**Polynomial & rational functions (Grade 11)** — direct prerequisites of Limits
- Classify by degree and leading coefficient → determine end behavior (23 downstream, 4
  direct uses) → sketch a polynomial graph from zeros
- Simplify a rational expression by factoring (25 downstream, 5 direct uses) → identify
  domain restrictions (10) and asymptotes/holes (8)
- These four skills — end behavior, simplify-by-factoring, domain restrictions,
  asymptotes/holes — are named directly as prerequisites of Limits below. A student who
  reaches Grade 12 without them doesn't struggle with calculus, they cannot start it.

**Sequences & Series (Grade 11)** — feeds Riemann sums
- Identify a sequence as arithmetic or geometric → explicit formulas → nth term → sum a
  finite series → sigma notation
- Lower-traffic than the rest of this track individually, but `sum_finite_arithmetic` is
  a named prerequisite of Riemann sums (Grade 12) — the concrete "sum of many small
  pieces" idea that a definite integral formalizes.

**Limits (Grade 12 Precalculus)** — the actual gateway into Calculus
- Estimate from a table/graph → evaluate by direct substitution → evaluate by factoring
  and simplifying (12 downstream) → one-sided limits → limits at infinity → continuity →
  distinguish average from instantaneous rate of change (13 downstream) → state the
  limit definition of the derivative (11 downstream)
- This entire chain rests on the Grade 11 polynomial/rational skills above, *plus* a
  direct call-back to Grade 8's slope and rate-of-change (average rate of change over an
  interval, shrunk to an instant, is literally slope generalized — not a new concept).
  `derivative_definition` is the single node every one of Calculus's 20 downstream
  skills passes through — there is no path into differentiation or integration that
  skips it.

**Derivatives (Grade 12 Calculus)**
- Compute from the limit definition → apply the power rule (9 downstream, 5 direct
  uses) → product/quotient rules → chain rule (2 direct uses) → differentiate
  transcendental functions
- Interpret a derivative as a rate in context → related rates, optimization, curve
  sketching
- The power rule is where calculus stops being "take this limit by hand" and becomes a
  usable tool — every other differentiation rule and every application (related rates,
  optimization, curve sketching) is downstream of it.

**Integrals (Grade 12 Calculus)** — its own two-root convergence
- Find an antiderivative (built on the power rule *and* a direct call-back to
  division-as-inverse from Track 1 — antidifferentiation is "undo" applied to
  derivatives, per the note already on that node)
- Express a definite integral as a limit of Riemann sums (built on limits at infinity
  *and* finite arithmetic series *and* Grade 3 area-as-multiplication — a sum of
  rectangle areas, shrunk)
- Apply the Fundamental Theorem of Calculus — the moment these two independently built
  ideas (undoing a derivative, and summing infinitely many slices) are proven to be the
  same operation. If either root is weak, FTC is memorized as a rule rather than
  understood as the convergence it actually is.

---

## Track 4: Statistics & Probability

*Curated 2026-07-27. This track reads differently from the other three: it is
thin-rooted and late-blooming. Almost the entire content lives in Grade 12, resting on
only a handful of Grade 2, 6, and 7 seeds. That shape makes weak mastery here a **delayed
failure** rather than an immediate one — the other tracks punish a weak link right away
(a student who never learned multiplication facts struggles visibly at fractions, a year
or two later). A student with a shaky Grade 6 grasp of mean and variability can coast for
five years with no visible symptom, then hit Grade 12 Statistics and find nothing makes
sense at once. That delay is worth naming as its own kind of non-negotiability — the
damage is real even though it is invisible for years.*

**Data & measures of center (Grade 2, 6)** — the seeds
- Read a picture graph and bar graph (14 downstream) — first exposure to organizing
  data, not just counting objects.
- Compute and interpret the mean (13 downstream, 3 direct uses) — built directly on
  division as the inverse of multiplication (Track 1): "a total shared equally," per the
  note already on this node. Another instance of the same call-back that surfaced in
  Tracks 1 and 3.
- Read and describe a distribution (12) → describe statistical variability (10, 3 direct
  uses)
- A student who computes a mean mechanically without grasping "division = fair share"
  cannot later make sense of standard deviation, z-scores, or what a sampling
  distribution's spread even represents. The entire inferential half of statistics is
  "how much does this vary" — introduced here, in plain language, not in Grade 12.

**Sampling & probability (Grade 7)** — the conceptual seed of Inference
- Construct and use probability models (7 downstream, 2 direct uses) → draw a
  representative sample (6, 2 direct uses) → draw an inference from a sample (5)
- "Does this sample represent the population, and what can I honestly conclude from it"
  is asked here in plain language, years before confidence intervals and hypothesis
  tests formalize the same question numerically.

**Descriptive statistics & the normal model (Grade 12)**
- Describe a distribution by shape/center/spread and compute mean/standard deviation
  both trace directly back to Grade 6 variability and mean — Grade 12 does not
  introduce a new concept of "spread," it formalizes the Grade 6 one numerically.
- Compute z-scores and use the normal model, built on mean/standard deviation.

**Sampling distributions & Inference (Grade 12)** — the payoff of the Grade 7 seed
- Identify sampling methods and sources of bias ← draws directly on Grade 7 sampling and
  inference-from-sample.
- Describe a sampling distribution and apply the Central Limit Theorem — converges
  descriptive statistics, sampling methods, *and* probability models. The most joints of
  any single node in this track.
- Construct and interpret a confidence interval → state hypotheses and interpret a
  p-value → carry out a t-test for a mean.
- Hypothesis testing draws directly on Logic & Proof (Track 2) — `conditional
  statements` and `counterexample` are named prerequisites. A hypothesis test *is* a
  conditional argument (if the null hypothesis were true, how surprising is this
  sample), so statistical inference isn't a new kind of reasoning, it's the Grade 10
  logic chain applied to data.

**Regression (Grade 12)** — statistics merges back into the algebra spine
- Least-squares regression line ← slope from two points and slope-intercept form
  (Track 1, Grade 8-9) plus interpreting rate in context.
- Interpret r and r-squared → construct and read a residual plot (which reads back
  against `read a bar graph`, the very first data-display skill in this track) →
  recognize the limits of extrapolation.
- A regression line is literally a line — found from data instead of two chosen points —
  and everything about reading its meaning was already taught for lines in general back
  in Track 1. Nothing here is a new mathematical object, only a new source for one.

---

## Changelog

- **2026-07-27** — Created. Track 1 (Arithmetic → Algebra) and Track 2 (Geometry)
  curated from `skills.csv` traffic data, per Doc's request to identify skills where
  weak mastery causes structural, compounding damage rather than an isolated gap.
- **2026-07-27** — Added Track 3 (Trigonometry → Precalculus → Calculus). Two-root
  structure like Geometry: right-triangle trig ratios and functions converge at the
  unit circle and at Limits, respectively; Calculus itself has a second convergence
  inside it, derivatives and integrals meeting at the Fundamental Theorem of Calculus.
- **2026-07-27** — Added Track 4 (Statistics & Probability), completing all four tracks.
  Structurally different from the other three: thin-rooted and late-blooming, almost
  entirely Grade 12 content resting on a handful of Grade 2/6/7 seeds (bar graphs, mean,
  variability, sampling, probability models). Named this a **delayed failure** shape —
  unlike the other tracks, a weak link here produces no visible symptom for years, then
  collapses all at once in Grade 12. Mean confirmed as a third instance of the
  division-as-inverse call-back (after Tracks 1 and 3). Hypothesis testing traced to
  Logic & Proof (Track 2). Regression traced to the linear-equations spine (Track 1).
