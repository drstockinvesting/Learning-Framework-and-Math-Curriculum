# Teaching Methods: A Surveyed Inventory

### Companion file to `math-curriculum.md`, `framework.md`, `skills.csv`, and `ROADMAP.md`

> **Scope.** This document is the surveyed inventory of the methods commonly used to
> teach each topic in the Pre-K–12 progression, each assessed against the
> **simple / certain / generalizable** filter (`framework.md` § Design Philosophy) as
> refined by **Method Selection: Longitudinal Alignment** (`math-curriculum.md`).
>
> It exists because the filter had no candidate list. Until now the intake was
> one-at-a-time — Doc brought a method, Claude assessed it — which makes the filter
> reactive: it can only judge methods someone thinks to name. That is precisely how a
> FOIL or a lattice grid survives in a curriculum. Nobody puts it on a list next to the
> method it displaced. Doc asked to select from a list instead. **Claude surveys and
> assembles the evidence; Doc selects.**
>
> **Every verdict here is provisional and non-binding.** Per `ROADMAP.md`, final
> judgment on specific methods is Doc's call — Claude flags, does not decide. A verdict
> is settled only once its marker reads **RESOLVED** with a dated attribution. Nothing
> in this file changes `skills.csv`, the Linear Progression, or the graph; a ruling is
> what does that, afterward.
>
> **Companion documents:**
> - `framework.md` — the three criteria and their original worked examples
> - `math-curriculum.md` — the Linear Progression, and the Longitudinal Alignment ruling
>   this file applies at scale
> - `non-negotiable-skills.md` — the same four tracks, viewed as a critical-path spine
> - `skills.csv` — source of truth; carries the `TEACHING METHOD` note once a method is
>   ruled
> - `ROADMAP.md` — status, decision log, changelog
>
> **Not generated.** Hand-authored survey and judgment. Skill IDs and traffic figures are
> pulled from `skills.csv` and `prerequisite-map.md` §1, but the selection of which
> methods to survey, and every assessment below, is editorial.
>
> **Revision rate:** High while the survey is being authored; medium afterward — updated
> as rulings land, or as a method comes into or falls out of common use.

---

## How to read this

Methods are grouped by **track → concept → competing methods**, matching the four tracks
of `non-negotiable-skills.md`. They are deliberately *not* grouped by grade. Longitudinal
Alignment evaluates a method's full teaching sequence across the whole span a concept
recurs in, so a grade-band layout would split the very chains the filter is applied to —
and could not state a claim like "long multiplication and long division are
algorithmically similar" in one place, which is the kind of claim this file exists to
make.

Under each concept: the longitudinal chain in one line, then the competing methods. The
method the curriculum would carry is listed first, then the alternatives it displaces.
That adjacency is the point — a rejected method is only actionable next to the method
covering the same ground.

### Verdict vocabulary

Inherited from `prerequisite-map.md` §5, whose standing header reads *"Flags only — the
judgment is the user's."* Not a new vocabulary.

| Marker | Meaning |
|---|---|
| **PASSES (provisional)** | Clears all three criteria and holds across its full chain. |
| **FAILS — \<criterion\> (provisional)** | Breaks at least one criterion, named in the marker. An **Alternative** is mandatory. |
| **AMBIGUOUS (provisional)** | A genuine tension. Both readings are stated and no recommendation is given. |
| **RESOLVED \<date\>, \<verb\>.** | Doc has ruled. Replaces the provisional marker; carries a dated attribution. |

PASSES and FAILS are *assessments*. Adopt and reject would be *acts*, and the acts are
Doc's — which is why the vocabulary stops short of them. Every marker that is not
RESOLVED carries the literal word `(provisional)`.

### The `Role` field

Each entry names whether the method is a **bridge** (a concrete representation used to
establish why something works, then set down), a **terminal algorithm** (what the student
computes with from then on), or **both**. This matters because the two readings can give
opposite verdicts on the same method — the area model is the clearest case. Whether the
simplicity criterion applies to bridges the same way it applies to terminal algorithms is
an open doctrinal question, raised as `DECISIONS.md` #15. Until it is ruled, methods in
that class are marked AMBIGUOUS with the tension stated rather than resolved silently.

### Entry format

Fixed field order, every field present on every entry. **Alternative** appears on FAILS
and AMBIGUOUS entries only. **Graph** is never blank — an entry either names a node or
says "no node," because a blank field is indistinguishable from an unchecked one.

```
#### <Method name>  ·  **<VERDICT>**

- **Commonly taught:** <grade band> — <standard algorithm / reform curriculum /
  mnemonic / manipulative / test-prep shortcut>.
- **Used for:** <the task it performs>.
- **Role:** <bridge | terminal algorithm | both>.
- **Simple:** <verdict + the count of moving parts>.
- **Certain:** <verdict + whether guesswork or a case split enters>.
- **Generalizable:** <verdict + the exact case where it stops working, or the
  extension that keeps working>.
- **Longitudinal:** <the chain across grades; called back and re-expressed, or
  discarded and replaced>.
- **Alternative:** <the method covering the same ground>.   [FAILS / AMBIGUOUS only]
- **Graph:** `skill.id` (<direct uses>/<downstream>) — or "no node."
```

---

## The list

**87 methods surveyed: 39 PASSES, 30 FAILS, 13 AMBIGUOUS, 5 already RESOLVED.**

This is the selection list. Every verdict below is provisional except the five marked
RESOLVED — those carry Doc's dated rulings and are settled. Full reasoning for each entry
is in the body of the document, under the same name.

Nothing here is a recommendation to act. A FAILS verdict says the method broke a named
criterion and that a method covering the same ground is named in its entry; it does not
say the method has been removed from anything. That call is Doc's.

**What this list does not yet cover.** The survey went where competing methods are, so
coverage is deliberately uneven and a few Linear Progression strands are thin or absent.
Named honestly rather than left to be discovered: **patterns** and **comparison and
classification** (Pre-K); **measurement and data** as a strand — telling time, money, unit
conversion, and picture and bar graphs (G1–G4); **sequences and series** (G11); **conic
sections** and **polar coordinates** (G12 Precalculus); and the **circle theorems**
(G10), which are surveyed only through the congruence and proof entries. Some of these
are genuinely uncontested — there is no rival method for reading a bar graph — but that
is a judgment this survey has not made explicitly for them, and it should not be assumed
from their absence.

**Part 1: Arithmetic → Algebra**

| Method | Where | Verdict |
|---|---|---|
| Counting physical objects while touching them | PK–G2 | PASSES |
| Ten frames and rekenreks | PK–G2 | AMBIGUOUS |
| Number bonds | PK–G2 | PASSES |
| The standard algorithm with regrouping | K–G4 | PASSES |
| Counting on, make-a-ten, and doubles | K–G4 | PASSES |
| Partial sums / expanded-form addition | K–G4 | AMBIGUOUS |
| Counting up / number-line jumps for subtraction | K–G4 | FAILS — certain |
| Key-word strategy for word problems | K–G4 | FAILS — certain, generalizable |
| Long multiplication (standard algorithm) | G2–4 | PASSES |
| Repeated addition, equal groups, and arrays | G2–4 | PASSES |
| Box / area-model multiplication | G2–4 | AMBIGUOUS |
| Partial products | G2–4 | AMBIGUOUS |
| Lattice multiplication | G2–4 | FAILS — simple, generalizable |
| "Add a zero" for multiplying by ten | G2–4 | FAILS — generalizable |
| The nines finger trick | G2–4 | FAILS — generalizable |
| Division as the inverse of multiplication — arrays, fact families, missing factor | G3–4 | RESOLVED 2026-07-27, confirmed as-is |
| Long division | G3–4 | RESOLVED 2026-07-26, confirmed as-is |
| Partial quotients division | G3–4 | FAILS — simple, certain |
| Repeated subtraction | G3–4 | FAILS — simple |
| Equivalent fractions by multiplying by a form of one | G3–6 | PASSES |
| The fraction number line | G3–6 | PASSES |
| The butterfly method | G3–6 | FAILS — generalizable |
| Cross-multiplication for comparing fractions | G3–6 | FAILS — generalizable |
| Keep-Change-Flip | G3–6 | FAILS — generalizable |
| Common-denominator fraction division | G3–6 | AMBIGUOUS |
| Decimal notation as extended place value | G4–7 | PASSES |
| "Move the decimal point" | G4–7 | FAILS — generalizable |
| "Count the decimal places" for decimal multiplication | G4–7 | AMBIGUOUS |
| "Of means multiply" for percent problems | G4–7 | FAILS — certain, generalizable |
| Ratio tables and scaling to a unit rate | G6–7 | PASSES |
| Cross-multiplication for solving proportions | G6–7 | FAILS — generalizable |
| Tape diagrams / bar models | G6–7 | PASSES |
| The number line extended left | G6–7 | PASSES |
| Subtraction as adding the opposite | G6–7 | PASSES |
| Keep-Change-Change / Same-Change-Change | G6–7 | FAILS — generalizable |
| "Two negatives make a positive" | G6–7 | FAILS — certain |
| Two-color counters and zero pairs | G6–7 | AMBIGUOUS |
| Doing the same thing to both sides | G6–9 | PASSES |
| "Move it to the other side and change the sign" | G6–9 | FAILS — generalizable |
| "Cancel" | G6–9 | FAILS — certain |
| PEMDAS as an ordered list | G6–9 | FAILS — certain |
| The function machine | G6–9 | PASSES |
| Substitution and elimination taught as one idea | G8–9 | PASSES |
| Solving a system by graphing | G8–9 | AMBIGUOUS |
| Exponent rules derived from expanded form | G8–11 | PASSES |
| Exponent and logarithm rules as memorized lists | G8–11 | AMBIGUOUS |
| Logarithms as the inverse of exponentiation | G8–11 | PASSES |
| Simplifying radicals and rationalizing denominators | G8–11 | PASSES |
| The distributive property, extended to multi-term quantities | G9–11 | PASSES |
| FOIL | G9–11 | FAILS — generalizable |
| Synthetic division | G9–11 | RESOLVED 2026-07-26, cut |
| Polynomial long division | G9–11 | PASSES |
| Factoring by grouping | G9–11 | PASSES |
| "Slide and divide" / "bottoms up" / the AC method | G9–11 | FAILS — generalizable |
| Guess-and-check factoring | G9–11 | FAILS — certain |
| Completing the square, then the quadratic formula as its general result | G9–11 | RESOLVED 2026-07-26, order confirmed |

**Part 2: Geometry**

| Method | Where | Verdict |
|---|---|---|
| Naming shapes by defining attributes rather than by appearance | PK–G4 | PASSES |
| Composing and partitioning shapes | PK–G4 | PASSES |
| Area as an extension of multiplication | G3–10 | PASSES |
| Formula memorization without derivation | G3–10 | AMBIGUOUS |
| Perimeter and area taught together as contrasting quantities | G3–10 | PASSES |
| Two crossed number lines, located by positional language | G5–10 | RESOLVED 2026-07-27, confirmed as-is |
| Congruence defined by rigid motions | G8–10 | PASSES |
| "Same shape, same size" as the definition of congruence | G8–10 | FAILS — certain |
| Mnemonic-only congruence criteria (SSS, SAS, ASA, AAS, HL) | G8–10 | AMBIGUOUS |
| Two-column proof | G10 | PASSES |
| Two-column proof taught as the terminal form | G10 | FAILS — generalizable |
| The contrapositive taught alongside converse and inverse | G10 | PASSES |

**Part 3: Trigonometry → Precalculus → Calculus**

| Method | Where | Verdict |
|---|---|---|
| Trig ratios as constants determined by the angle | G10 | PASSES |
| SOHCAHTOA | G10 | AMBIGUOUS |
| The unit circle derived from special right triangles | G11 | PASSES |
| The memorized unit-circle chart | G11 | FAILS — generalizable |
| "All Students Take Calculus" (ASTC) | G11 | FAILS — generalizable |
| Pythagorean identities derived from the unit circle | G11 | PASSES |
| The derivative introduced as the limit of a difference quotient | G12 | PASSES |
| The differentiation rules taught before the definition | G12 | FAILS — generalizable |
| Related rates and optimization taught as problem templates | G12 | FAILS — generalizable |
| The integral introduced as a limit of Riemann sums | G12 | PASSES |
| The antiderivative as the undo of the derivative | G12 | PASSES |
| u-substitution taught as pattern recognition | G12 | AMBIGUOUS |

**Part 4: Statistics & Probability**

| Method | Where | Verdict |
|---|---|---|
| The mean computed as fair-sharing, then as a balance point | G2–6 | PASSES |
| Mean, median, and mode taught as a set of three to compute | G2–6 | FAILS — generalizable |
| Probability from experiments before formulas | G7–12 | PASSES |
| Sampling taught without bias as the organizing idea | G7–12 | FAILS — generalizable |
| Hypothesis testing rooted in the contrapositive | G12 | PASSES |
| Inference as a calculator procedure | G12 | FAILS — generalizable |
| Correlation taught alongside residuals and the limits of extrapolation | G12 | PASSES |
---

## Part 1: Arithmetic → Algebra

*The trunk. Nearly every other track roots back into it, so a method choice here
propagates further than anywhere else in the curriculum.*

### Counting & number sense (Pre-K–Grade 2)

*Chain: rote counting (Pre-K) → one-to-one correspondence (Pre-K) → cardinality (K) →
place value (G1–G2) → every operation in the curriculum.*

#### Counting physical objects while touching them  ·  **PASSES (provisional)**

- **Commonly taught:** Pre-K–Kindergarten — universal; manipulatives of any kind.
- **Used for:** establishing one-to-one correspondence and, from it, cardinality.
- **Role:** bridge — but see below, this is the bridge the whole framework is built on.
- **Simple:** passes. One object, one number word, one touch.
- **Certain:** passes. Nothing to choose and nothing to estimate.
- **Generalizable:** passes. `framework.md` § Stage 2 names this exact case as the
  archetype of the concrete-to-abstract pipeline: "counting physical objects while
  touching them associates the number with the object. Later, the objects are removed —
  the child conceptualizes, visualizes, or symbolizes the count without them physically
  present."
- **Longitudinal:** the pattern repeats and compounds across every operation — counting
  with objects becomes counting without, adding with objects becomes adding without, and
  the same movement continues through multiplication and division. Nothing is unlearned;
  the objects are simply set down.
- **Graph:** `pk.count.one_to_one` (1 direct use / 260 downstream) →
  `k.count.cardinality` (5 / 257).

#### Ten frames and rekenreks  ·  **AMBIGUOUS (provisional)**

- **Commonly taught:** Kindergarten–Grade 2 — Eureka Math / EngageNY use both heavily;
  ten frames are near-universal, rekenreks are Dutch in origin and less widespread.
- **Used for:** subitizing, seeing five- and ten-structure, "make a ten."
- **Role:** bridge.
- **Simple:** passes as a bridge. One fixed frame, no procedure to remember.
- **Certain:** passes. The structure is fixed, so nothing varies between uses.
- **Generalizable:** passes in the direction that matters. Ten-structure is place value
  made visible before place value has a name, so what it establishes is exactly what
  Grade 2 formalizes.
- **Longitudinal:** the tool is set down but what it teaches is not. Ten-structure carries
  directly into regrouping, and regrouping into every multi-digit algorithm.
- **The tension.** Assessed as a bridge it is unambiguous. It is listed AMBIGUOUS only
  because whether the simplicity criterion applies to bridges at all is open — see
  `DECISIONS.md` #15. If #15 rules that bridges are assessed on generalizability and
  longitudinal fit, this becomes a clean PASSES.
- **Alternative:** none needed; the question is the doctrinal one, not this method.
- **Graph:** no node for the tool; it serves `pk.count.subitize_4` (1 / 258) and
  `k.ops.add_subtract_within_10_objects` (1 / 250).

#### Number bonds  ·  **PASSES (provisional)**

- **Commonly taught:** Kindergarten–Grade 2 — Singapore in origin, adopted wholesale by
  Eureka Math / EngageNY; a circle holding a total with two branches holding its parts.
- **Used for:** composing and decomposing numbers; later, the "make a ten" strategy.
- **Role:** both — a drawing at Kindergarten, a way of thinking thereafter.
- **Simple:** passes. Three quantities and one relationship.
- **Certain:** passes. No guesswork; the third value is determined by the other two.
- **Generalizable:** passes, and unusually well. A number bond *is* the part-part-whole
  structure — the same structure that makes addition and subtraction inverses, that
  Grade 3 meets again as fact families for multiplication and division, and that Grade 6
  meets again as solving a one-step equation for a missing value.
- **Longitudinal:** never unlearned. Decomposing 12 into 10 and 2 to subtract 9 is the
  same move as decomposing 47 into 40 and 7 to add, which is the same move as
  decomposing a quadratic's middle term to factor by grouping at Grade 9.
- **Graph:** `k.compose.decompose_to_10_objects` (1 / 251).

### Addition & subtraction (Kindergarten–Grade 4)

*Chain: within 10 with objects (K) → within 20, objects → number line → mental (G1) →
place value to 1000 (G2) → regrouping within 100 and 1000 (G2) → every later algorithm.*

Regrouping is the first place a weak foundation becomes invisible but fatal, per
`non-negotiable-skills.md` Track 1 — a student who never internalizes *why* carrying and
borrowing work will fail multi-digit multiplication and long division later, with the
failure untraceable back to here unless someone looks. Method choice matters more here
than the modest grade level suggests.

#### The standard algorithm with regrouping  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 2 (within 100), Grade 3–4 (within 1000 and beyond) — the
  standard algorithm; named by the standards as the terminal expectation, though many
  programs delay it in favor of the strategies below.
- **Used for:** adding and subtracting multi-digit numbers.
- **Role:** terminal algorithm.
- **Simple:** passes. One column at a time, right to left, with a single carry or
  borrow. Steps grow with the number of digits and with nothing else.
- **Certain:** passes. No estimation, no choice, no case split.
- **Generalizable:** passes. Identical on 3-digit and 30-digit numbers, extends to
  decimals at Grade 5 by aligning the point, and its column-and-carry structure is the
  same structure long multiplication uses to accumulate partial products.
- **Longitudinal:** the place-value reasoning it depends on is called back constantly —
  decimals (G5), scientific notation (G8), and polynomial arithmetic (G9), where "like
  terms" is the same idea as "like places."
- **Graph:** `g2.add.within_100_regrouping` (3 / 246) → `g2.add.within_1000`; rests on
  `g2.pv.place_value_1000` (8 / 248).

#### Counting on, make-a-ten, and doubles  ·  **PASSES (provisional)**

- **Commonly taught:** Kindergarten–Grade 2 — universal across programs; Eureka builds
  "make a ten" explicitly out of number bonds and ten frames.
- **Used for:** fluency within 20 without counting all.
- **Role:** bridge, to fact fluency rather than to a written algorithm.
- **Simple:** passes. Each is one move.
- **Certain:** passes within its range.
- **Generalizable:** passes. Make-a-ten is regrouping before it has a name — 8 + 5 as
  8 + 2 + 3 is the same decomposition the standard algorithm performs mechanically.
- **Longitudinal:** the strategies are outgrown, but not unlearned: they become the
  reason the algorithm makes sense rather than a competing procedure.
- **Graph:** `g1.add.within_20_mental` (1 / 247).

#### Partial sums / expanded-form addition  ·  **AMBIGUOUS (provisional)**

- **Commonly taught:** Grade 2–4 — Everyday Mathematics and most reform programs, often
  taught before and sometimes instead of the standard algorithm. Add the hundreds, add
  the tens, add the ones, then total.
- **Used for:** multi-digit addition.
- **Role:** contested — bridge or terminal algorithm, depending on the program.
- **Simple:** fails as a terminal algorithm. It produces one intermediate line per place
  plus a final sum, so a 4-digit addition writes five lines where the standard algorithm
  writes one. Moving parts grow with digits *and* with the bookkeeping of holding
  several unfinished partial sums at once.
- **Certain:** passes. Nothing is estimated.
- **Generalizable:** passes. It is place-value decomposition written out, and it extends
  to decimals and to polynomial addition without modification.
- **Longitudinal:** as a bridge it is the same structure the standard algorithm compresses,
  so nothing is unlearned. As a terminal algorithm it never compresses, and the student
  carries the long form into contexts where the short one is expected.
- **The tension.** This is the same shape as the box model, one operation earlier, and it
  turns on the same question: whether simplicity is assessed against the bridge or the
  algorithm it hands off to. See `DECISIONS.md` #15.
- **Alternative:** the standard algorithm as the terminal method; partial sums' standing
  as a bridge pending #15.
- **Graph:** no node; the concept is `g2.add.within_100_regrouping` (3 / 246).

#### Counting up / number-line jumps for subtraction  ·  **FAILS — certain (provisional)**

- **Commonly taught:** Grade 2–4 — the "open number line," widespread in reform programs
  and in the Dutch tradition they draw on. To compute 82 − 47, jump from 47 up to 50, to
  80, to 82, and total the jumps.
- **Used for:** multi-digit subtraction, especially mental subtraction.
- **Role:** terminal algorithm in the programs that teach it.
- **Simple:** fails. The number of jumps is not fixed — it depends on the numbers and on
  the student's choices — so neither the step count nor the recording is predictable.
- **Certain:** **fails.** The student chooses where to jump. Two students get different
  correct workings for the same problem, and a student who chooses badly gets a longer
  one. Choice is exactly what the certainty criterion excludes: `framework.md` defines
  certain as "works every time, with no guesswork."
- **Generalizable:** partially. The underlying idea — subtraction as difference, as
  distance on a line — is genuinely general and worth having. The *procedure* is not: it
  does not extend to decimals cleanly, and has no analogue past arithmetic.
- **Longitudinal:** the idea survives (it reappears as distance on a number line at G6,
  and as the definition of the definite integral's interval at G12); the procedure does
  not. Under Longitudinal Alignment that split is the diagnosis — keep the idea, do not
  make the procedure the method.
- **Alternative:** the standard algorithm with regrouping as the terminal method, with
  subtraction-as-difference retained as a *concept* introduced on the number line at
  Grade 1, where the graph already places it.
- **Graph:** no node for the procedure; the concept is `g1.add.within_20_number_line`
  (2 / 248).

#### Key-word strategy for word problems  ·  **FAILS — certain, generalizable (provisional)**

- **Commonly taught:** Grades 1–6, and well past that — "altogether means add," "left
  means subtract," "of means multiply," "per means divide." Not usually a program's
  official position; near-universal as classroom and test-prep practice.
- **Used for:** deciding which operation a word problem calls for.
- **Role:** terminal — it is what the student actually does.
- **Simple:** passes, which is precisely why it spreads.
- **Certain:** **fails.** The mapping is not reliable and the counterexamples are
  ordinary, not exotic. *"Sam has 3 marbles. He has 5 fewer than Kim. How many does Kim
  have?"* — "fewer" says subtract; the problem is addition. The strategy produces
  confident wrong answers, which is worse than producing none.
- **Generalizable:** **fails.** It scales inversely with problem difficulty: the harder
  the problem, the less the key word predicts. By multi-step problems, ratio, and
  algebraic modelling it is not merely unhelpful but actively misleading, and the student
  must unlearn the habit of scanning for words instead of reading for structure.
- **Longitudinal:** fails retroactively at whichever grade it was introduced. It is not a
  concrete instance of a general structure — it is a correlation that decays. Nothing
  downstream can call it back, and the habit it builds is the opposite of the one Grade 6
  algebraic modelling needs.
- **Alternative:** model the situation before choosing an operation — bar models or a
  part-whole number bond at Grades 1–5, an explicit expression at Grade 6 and after. This
  is the same part-whole structure already adopted at
  `k.compose.decompose_to_10_objects`, and it feeds directly into
  `g6.expr.write_expression` (8 direct uses / 189 downstream),
  where reading for structure is the whole skill.
- **Graph:** no node; it competes with the modelling that feeds
  `g6.expr.write_expression` (8 / 189).

### Multiplication (Grade 2–4)

*Chain: repeated addition (G2) → arrays (G2) → multiplication facts (G3) → area as
multiplication (G3) → multi-digit multiplication (G4) → decimals (G5) → volume (G5) →
distributive property and polynomial multiplication (G9).*

This is the densest cluster of competing methods in the curriculum, and the one where
Doc's worked examples concentrate.

#### Long multiplication (standard algorithm)  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 4 — the standard algorithm, named in the Linear Progression
  as *multi-digit multiplication* and named by the standards as the terminal expectation.
- **Used for:** multiplying multi-digit whole numbers; later, decimals.
- **Role:** terminal algorithm.
- **Simple:** passes. One partial product per digit of the multiplier, written in place
  and summed. Steps grow with the *sum* of the digit counts, not their product, and place
  value does the bookkeeping a drawn grid would otherwise have to hold explicitly.
- **Certain:** passes. No estimation, no case split, no choice at any step. The procedure
  is identical on 23 × 4 and on 4,096 × 875.
- **Generalizable:** passes. Extends to decimals at Grade 5 without modification, and its
  accumulate-and-shift structure is the structure the student meets again multiplying
  polynomials at Grade 9, where "shift by a place" becomes "shift by a power."
- **Longitudinal:** **this is Doc's stated case, and it is the strongest longitudinal
  argument in elementary arithmetic.** Long multiplication and long division are
  algorithmically similar — same vertical setup, same place-by-place march, same
  accumulate-or-reduce rhythm — so teaching both reinforces that multiplication and
  division undo each other. That is `g3.mult.division_as_inverse`, the widest branching
  node in the graph at 14 direct uses. No other pairing of methods buys that for free.
- **Graph:** `g4.mult.multi_digit_multiplication` (6 direct uses / 187 downstream).

#### Repeated addition, equal groups, and arrays  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 2–3 — universal; the Linear Progression names both as
  *early multiplication foundations*.
- **Used for:** establishing what multiplication *is*, before any facts are fluent.
- **Role:** bridge.
- **Simple:** passes. Equal groups counted, or a rectangle of rows and columns.
- **Certain:** passes.
- **Generalizable:** passes. An array is commutativity made visible (turn it ninety
  degrees and the product is unchanged), and it is the direct ancestor of area as
  multiplication at Grade 3 — which the graph already treats as the same move, and which
  Grade 5 volume extends to three dimensions with a note in `skills.csv` calling it "the
  same move again."
- **Longitudinal:** never unlearned. Repeated addition explains why the facts are what
  they are; arrays explain why area is a product; both are still doing work at Grade 5
  volume and Grade 9 when a rectangle's partition explains distribution.
- **Graph:** `g2.mult.repeated_addition` (8 / 242) → `g2.mult.arrays` (3 / 240) →
  `g3.mult.multiplication_facts` (10 / 239) and `g3.area.area_as_multiplication` (6 / 128).

#### Box / area-model multiplication  ·  **AMBIGUOUS (provisional)**

*Doc named this one: "Box method multiplication breaks simplicity." That objection is
recorded here as stated. What follows is the countervailing fact, not a rebuttal — the
question is escalated, not answered.*

- **Commonly taught:** Grade 3–5 — a reform-curriculum staple, in Everyday Mathematics,
  Investigations, and widely as a supplementary strategy elsewhere. A rectangle is
  partitioned by place value, each cell filled with a partial product, and the cells
  summed. Reappears at Grade 9 as the "box method" for multiplying polynomials.
- **Used for:** multi-digit multiplication; later, polynomial multiplication.
- **Role:** **contested — this is the flag.**
- **Simple:** **fails as a terminal algorithm.** A 3-digit by 2-digit product means
  drawing and tracking six cells before any adding starts, where the standard algorithm
  carries a running partial product and needs no drawing at all. Moving parts grow as the
  *product* of the digit counts rather than their sum. This is Doc's objection, and on the
  terminal-algorithm reading it is straightforwardly correct.
- **Certain:** passes. Every cell is determined; nothing is estimated or chosen.
- **Generalizable:** **passes, and this is the tension.** The box *is* the distributive
  property drawn as a rectangle partition — the same structure `framework.md` § Design
  Philosophy adopts for polynomials when it rejects FOIL. It extends to any number of
  terms in either factor, which is exactly what FOIL cannot do.
- **Longitudinal:** the curriculum already leans on this structure.
  `g3.area.area_as_multiplication` (6 direct uses / 128 downstream) is authored as the
  Grade 3 concrete anchor, and Grade 5 volume is noted in `skills.csv` as the same move
  extended a dimension. Rejecting the area model wholesale would reject a bridge the
  graph is already built on.
- **The tension, stated plainly.** Read as a *bridge* — a drawing used once to establish
  why the algorithm works, then set down — it is a genuine instance of the general
  structure and clears Longitudinal Alignment's harder bar. Read as a *terminal
  algorithm* — what the student computes with from then on — it fails simplicity for
  exactly the reason Doc gave, and it never compresses as digit count grows. This catalog
  does not resolve that: it turns on whether the simplicity criterion applies to concrete
  bridges the same way it applies to terminal algorithms, which is doctrine and Doc's
  call. Raised as `DECISIONS.md` #15.
- **Alternative:** long multiplication as the terminal algorithm. The area model's
  standing as a bridge is pending #15.
- **Graph:** no node for the method; the concept is
  `g4.mult.multi_digit_multiplication` (6 / 187), and the structure it draws on is
  `g3.area.area_as_multiplication` (6 / 128).

#### Partial products  ·  **AMBIGUOUS (provisional)**

- **Commonly taught:** Grade 4 — Everyday Mathematics and most reform programs; the same
  decomposition as the box model, written as a list instead of a grid.
- **Used for:** multi-digit multiplication.
- **Role:** contested — bridge in some programs, terminal algorithm in others.
- **Simple:** fails as a terminal algorithm, for the same reason as the box model and to
  the same degree: 4-digit by 2-digit writes eight lines before totalling.
- **Certain:** passes.
- **Generalizable:** passes — it is distribution written out longhand.
- **Longitudinal:** same shape as the box model. As a bridge it is what the standard
  algorithm compresses, so nothing is unlearned; as a terminal method it never compresses.
- **The tension:** identical to the box model's, and governed by the same open question.
  See `DECISIONS.md` #15. Noted separately only because programs that reject the grid
  often keep the list, so Doc may want to rule on them together or apart.
- **Alternative:** long multiplication as the terminal algorithm; bridge standing
  pending #15.
- **Graph:** no node; the concept is `g4.mult.multi_digit_multiplication` (6 / 187).

#### Lattice multiplication  ·  **FAILS — simple, generalizable (provisional)**

- **Commonly taught:** Grade 4–5 — carried as a named alternate algorithm in Everyday
  Mathematics; circulates widely as a standalone worksheet strategy independent of any
  program.
- **Used for:** multiplying multi-digit whole numbers.
- **Role:** terminal algorithm.
- **Simple:** **fails.** A correctly sized grid must be drawn and diagonally split before
  any arithmetic happens, and the diagonal-carry read-off is a second procedure layered
  on top of the multiplication itself. The student must get the grid right to get the
  product right, which adds a failure mode the arithmetic does not have.
- **Certain:** passes. Executed correctly it works every time; there is no guesswork.
- **Generalizable:** **fails.** The grid is dimensioned to the digit counts of two
  specific whole numbers. It needs a separate bolted-on rule for the decimal point, and
  it has no polynomial analogue — the diagonals encode place value positionally, and
  polynomials have no fixed positions to encode.
- **Longitudinal:** a dead end. Nothing downstream calls it back, and the place-value
  reasoning the diagonals hide is precisely what polynomial long division needs at
  Grade 11. It is the multiplication counterpart of synthetic division: certain, tidy,
  and terminal in the bad sense.
- **Alternative:** long multiplication, which `framework.md` already pairs with long
  division as the filter's positive example.
- **Graph:** no node; it competes with `g4.mult.multi_digit_multiplication` (6 / 187).

#### "Add a zero" for multiplying by ten  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 3–5 — near-universal as classroom shorthand rather than
  program doctrine. Named as a trick to eliminate in *Nix the Tricks*.
- **Used for:** multiplying a whole number by 10, 100, 1000.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes on whole numbers, and only on whole numbers.
- **Generalizable:** **fails, and fails destructively.** It is false the moment decimals
  arrive at Grade 5: 4.5 × 10 is 45, not 4.50. The student who learned "add a zero" has
  learned a rule that silently produces wrong answers a year later, and must not merely
  extend it but discard it.
- **Longitudinal:** fails retroactively at introduction. What is actually happening —
  every digit shifts one place left — is a place-value fact that would have generalized to
  decimals, to scientific notation at Grade 8, and to multiplying by powers of ten
  anywhere. "Add a zero" describes the *appearance* of that fact in one special case and
  hides the fact itself.
- **Alternative:** "each digit shifts one place," taught from
  `g2.pv.place_value_1000` (8 / 248), which the student already has.
- **Graph:** no node; it competes with the place-value reasoning in
  `g2.pv.place_value_1000` (8 / 248) and `g5.dec.four_operations` (9 / 166).

#### The nines finger trick  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 3 — folk method, universal, no program claims it. Hold up
  ten fingers, fold down the *n*th, read tens and ones off either side.
- **Used for:** recalling the nine times table.
- **Simple:** passes.
- **Certain:** passes, for 9 × 1 through 9 × 10.
- **Generalizable:** **fails completely.** It covers one factor, over one range, and
  nothing else. There is no eights trick of the same shape, and no extension past 9 × 10.
- **Longitudinal:** a dead end that displaces something better. The pattern it exploits —
  that the digits of every multiple of nine sum to nine, and that 9n is 10n − n — is
  genuinely general: it explains divisibility rules, it is the same "multiply by a
  friendly number and adjust" move that makes mental arithmetic work, and *that* is worth
  teaching. The fingers hide it.
- **Alternative:** 9n as 10n − n, which rests on place value the student already has and
  generalizes to 11n, 99n, and to the compensation strategies used throughout.
- **Graph:** no node; it competes with `g3.mult.multiplication_facts` (10 / 239).

### Division (Grade 3–4)

*Chain: division as the inverse of multiplication (G3) → long division (G4) → fraction
division (G5–6) → polynomial long division (G11) → antiderivatives (G12).*

#### Division as the inverse of multiplication — arrays, fact families, missing factor  ·  **RESOLVED 2026-07-27, confirmed as-is.**

*Doc's ruling, 2026-07-27. Migrated into this file from the per-skill pass that preceded
it; the ruling and its reasoning are unchanged.*

- **Commonly taught:** Grade 3 — arrays and fact families, near-universal in US
  scope-and-sequence and named in the Linear Progression as *division as the inverse of
  multiplication*.
- **Used for:** establishing that division undoes multiplication, e.g. 3x4=12, so 12/4=3.
- **Role:** bridge — and an unusually durable one, because what it bridges to is not a
  different procedure but the same idea at higher abstraction.
- **Simple:** passes. One relationship, shown three ways (array, fact family, missing
  factor), with nothing to memorize beyond the facts themselves.
- **Certain:** passes. No guesswork and no case split.
- **Generalizable:** passes. It is a concrete instance of *an operation and its inverse
  undo each other* — not a disconnected trick — so it needs no unlearning later.
- **Longitudinal:** the widest chain in the graph, called back and re-expressed at each
  consumer as cognition matures: symbolic undo (G6 one-step equations, unit rate,
  fraction division), undo applied to a new operation (G8 square roots, integer
  exponents; G9 quotient of powers), undo generalized to functions (G10 inverse trig;
  G11 logarithms), undo generalized to operators (G12 antiderivatives).
- **Graph:** `g3.mult.division_as_inverse` (14 direct uses / 230 downstream) — the
  single widest branching point in the 279-node graph.

#### Long division  ·  **RESOLVED 2026-07-26, confirmed as-is.**

*Doc's ruling, 2026-07-26 (`DECISIONS.md` #4). `framework.md` § Design Philosophy already
carries this as the filter's original positive example; the entry is restated here so the
catalog is readable on its own.*

- **Commonly taught:** Grade 4 — the standard algorithm, named in the Linear Progression
  as *multi-digit division*.
- **Used for:** dividing multi-digit whole numbers; later, decimals.
- **Role:** terminal algorithm.
- **Simple:** passes. Short, repeatable process — divide, multiply, subtract, bring
  down — with place value doing the bookkeeping.
- **Certain:** passes. Works every time. The one place estimation enters (choosing each
  quotient digit) is bounded and self-correcting: too large and the subtraction goes
  negative, too small and the remainder exceeds the divisor.
- **Generalizable:** passes. The algorithm extends cleanly to harder division, and its
  structure is inherited directly by polynomial long division at Grade 11.
- **Longitudinal:** confirmed at `DECISIONS.md` #4, which also recorded the one honest
  caveat — that students *transfer* the numeric procedure to the polynomial one rather
  than learning it fresh is inference, worth testing against classroom experience.
- **Graph:** `g4.div.multi_digit_division` (172 downstream); extends to
  `g11.poly.long_division`.

#### Partial quotients division  ·  **FAILS — simple, certain (provisional)**

*Doc named this one: "Division by partial quotients breaks simplicity and certainty."
`framework.md` § Design Philosophy already carries it as the filter's "inefficient but
not invalid" negative example. Restated here in full so the catalog reads on its own.*

- **Commonly taught:** Grade 4–5 — Everyday Mathematics, Investigations, and widely as
  the "friendly numbers" or "big seven" method. Subtract convenient multiples of the
  divisor repeatedly, then total the multipliers.
- **Used for:** multi-digit division.
- **Role:** terminal algorithm in the programs that teach it.
- **Simple:** **fails.** The number of steps is not determined by the problem — it is
  determined by how good the student's chosen multiples are. A student who subtracts
  10 divisors at a time where 40 would do takes four times as many lines. `framework.md`
  states it as "longer processes, bigger intermediate numbers."
- **Certain:** **fails.** It works every time, but only in the sense that it terminates.
  The student *chooses* each multiple, so there is real guesswork at every step, and two
  correct workings of the same problem look nothing alike. `framework.md` defines certain
  as "works every time, with no guesswork" — the second clause is the one that fails.
- **Generalizable:** weak. It has no polynomial analogue: choosing a "friendly multiple"
  has no meaning when the divisor is `x + 3`, and the Grade 11 skill that needs a
  structural ancestor finds none here.
- **Longitudinal:** the idea it rests on — division as repeated subtraction — is true and
  worth having, and the graph already carries it as division's relationship to
  multiplication. The *procedure* is the problem: it stops at Grade 5, where long
  division continues to Grade 11.
- **Alternative:** long division, whose quotient-digit estimation is bounded and
  self-correcting where partial quotients' is open-ended, and which is the structural
  ancestor of `g11.poly.long_division`.
- **Graph:** no node; it competes with `g4.div.multi_digit_division` (172 downstream).

#### Repeated subtraction  ·  **FAILS — simple (provisional)**

- **Commonly taught:** Grade 3–4 — universal as the *concept* of division; problematic
  only when it becomes the computation method.
- **Used for:** introducing what division means; computing small quotients.
- **Role:** bridge, and legitimate as one.
- **Simple:** fails as a terminal method. Steps grow with the size of the quotient rather
  than with the number of digits — 847 ÷ 7 is 121 subtractions.
- **Certain:** passes. Nothing is chosen; it is partial quotients without the choosing,
  which is why it is certain and partial quotients is not.
- **Generalizable:** passes as a concept, fails as a procedure. "How many of these fit
  into that" is the right idea and recurs everywhere; subtracting one at a time does not.
- **Longitudinal:** the concept is called back constantly — it is what makes division the
  inverse of multiplication legible at Grade 3, and it is the intuition behind fraction
  division at Grade 6. The procedure is abandoned at Grade 4, which is fine, because it
  was never presented as a terminal method.
- **Alternative:** long division for computation; repeated subtraction retained as the
  concrete introduction it already is.
- **Graph:** no node; the concept is `g3.mult.division_as_inverse` (14 / 230).

### Fractions (Grade 3–6)

*Chain: fraction as part of a whole (G3) → fraction on a number line (G3) → equivalent
fractions (G4) → compare (G4) → add/subtract like then unlike denominators (G4–G5) →
multiply (G5) → divide by a whole number (G5) → divide fraction by fraction (G6) → ratio
and proportion (G6–G7) → rational expressions (G11).*

Per `non-negotiable-skills.md` Track 1, a student who never gets equivalent fractions as
a real concept "cannot do unlike-denominator addition honestly, and everything past that
point becomes rote pattern-matching rather than math." That file already names the failure
mode by name — *a memorized cross-multiply trick* — so the method choice here was flagged
before this survey began.

#### Equivalent fractions by multiplying by a form of one  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 4 — universal, though often stated as "whatever you do to
  the top you do to the bottom," which is the same procedure with the reason removed.
- **Used for:** generating equivalent fractions; common denominators; simplifying.
- **Role:** terminal — and the load-bearing one. This is rank #3 in the direct-uses
  ranking, the skill the per-skill pass was paused at.
- **Simple:** passes. One multiplication, applied twice.
- **Certain:** passes. No choice affects correctness; only efficiency.
- **Generalizable:** passes, and very widely. Multiplying by a disguised 1 is the same
  move as clearing a denominator at Grade 7, as rationalizing a denominator at Grade 11,
  as converting units at Grade 4, and as multiplying a rational expression by a form of 1
  at Grade 11. Stated as "multiply by a form of 1" it extends indefinitely; stated as "do
  the same to the top and bottom" it is a procedure with no forward reach.
- **Longitudinal:** the difference between the two statements is the whole longitudinal
  case, and it costs nothing to say it the general way at Grade 4. Unit conversion,
  proportion, and rational expressions all call it back; none of them calls back "do the
  same thing to the top and the bottom."
- **Graph:** `g4.frac.equivalent_fractions` (11 direct uses / 196 downstream).

#### The fraction number line  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 3 — pushed hard by the Common Core *Progressions*, which
  treat locating a fraction on a number line as the definitional move rather than a
  supplementary representation. Present in Eureka and Illustrative Mathematics; thinner
  in older programs, which lean on pie charts.
- **Used for:** establishing that a fraction is a *number*, not a shape or a pair of
  numbers.
- **Role:** both.
- **Simple:** passes. Partition the unit interval, count over.
- **Certain:** passes.
- **Generalizable:** passes, and it is the reason to prefer it over area models alone.
  Pie charts and fraction bars represent fractions between 0 and 1 comfortably and
  improper fractions awkwardly; the number line handles improper fractions, mixed numbers,
  and negative fractions with no change at all, and it is already the representation
  Grade 6 needs for integers and Grade 5 needs for the coordinate plane.
- **Longitudinal:** a student who only ever sees fractions as parts of a pie has to
  re-conceive what a fraction is when negatives arrive at Grade 6. A student who has
  located fractions on a line does not — the line simply extends left.
- **Graph:** `g3.frac.fraction_on_number_line`; alongside `g3.frac.fraction_of_whole`
  (5 / 207).

#### The butterfly method  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 4–5 — folk method, widespread, named as a trick to eliminate
  in *Nix the Tricks* (also called the "Jesus fish"). Cross-multiply the two fractions to
  get the numerators, multiply the denominators for the denominator.
- **Used for:** adding and subtracting fractions with unlike denominators.
- **Role:** terminal.
- **Simple:** passes. Three multiplications and an addition, no thinking required — which
  is the appeal and the problem.
- **Certain:** passes. It always produces a correct, usually unsimplified, answer.
- **Generalizable:** **fails.** It covers two fractions and stops. Three addends need a
  different procedure, and the student who has only the butterfly has no idea what to do.
  More seriously, it bypasses the common denominator entirely — so the student never
  learns *why* unlike denominators must be reconciled, and arrives at rational expressions
  in Grade 11 with a decorative memory instead of a method.
- **Longitudinal:** fails retroactively at Grade 4. It is not a concrete instance of the
  general structure; it is a shape drawn over a special case of it. Every downstream
  consumer — unlike-denominator addition, rational expressions, partial fractions — needs
  the common-denominator reasoning the butterfly exists to avoid.
- **Alternative:** the common denominator, reached by equivalent fractions — which the
  student already has from `g4.frac.equivalent_fractions` and which extends to any number
  of addends and to algebraic denominators without modification.
- **Graph:** no node; it competes with `g5.frac.add_unlike_denominators`.

#### Cross-multiplication for comparing fractions  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 4–6 — folk method and test-prep staple. To compare 3/7 and
  4/9, compare 3×9 against 4×7.
- **Used for:** deciding which of two fractions is larger.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes on positive fractions — and silently fails on negative ones, where
  the inequality reverses. Most students meet negatives at Grade 6, after this is
  entrenched.
- **Generalizable:** **fails.** Two fractions only; ordering three requires pairwise
  comparison with no ranking coming out of it. It also produces no *sense* of the sizes
  involved — the student learns which is bigger without learning by how much or why,
  which is precisely the number sense Grade 6 ratio reasoning depends on.
- **Longitudinal:** dead end. Grade 6 proportional reasoning needs the student to see a
  fraction as a single quantity with a magnitude; this method treats it as two numbers to
  be shuffled.
- **Alternative:** common denominators (exact, and reuses equivalent fractions), or
  benchmarking against 1/2 and 1 (fast, and builds the magnitude sense the ratio strand
  needs). Both are already available from `g4.frac.equivalent_fractions`.
- **Graph:** no node; it competes with `g4.frac.compare_fractions` (158 downstream).

#### Keep-Change-Flip  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 5–6 — near-universal as a mnemonic; named in *Nix the
  Tricks* alongside "flip and multiply" and "same-change-flip."
- **Used for:** dividing fractions.
- **Role:** terminal.
- **Simple:** passes — three words.
- **Certain:** passes mechanically, and this is what keeps it alive.
- **Generalizable:** **fails as taught.** The *operation* it names is correct and does
  generalize; the mnemonic does not, because it encodes no reason. A student holding only
  "keep-change-flip" cannot say why, cannot recover it when it half-fades into
  "change-keep-flip," and has nothing to apply when Grade 11 asks them to divide rational
  expressions or Grade 12 asks what dividing by a function means. Worse, the mnemonic
  collides head-on with "keep-change-change" for integer subtraction, learned in the same
  window — two nearly identical phrases governing unrelated operations.
- **Longitudinal:** the honest diagnosis is that the destination is right and the route is
  wrong. Multiplying by the reciprocal *is* the general method. Rooted in division as the
  inverse of multiplication — the student's own Grade 3 skill, and the widest node in the
  graph — it is not a new rule at all: dividing by 2/3 asks how many two-thirds fit, and
  the reciprocal is what answers that. Rooted in a rhyme, it is an unrelated fact.
- **Alternative:** multiply by the reciprocal, derived from `g3.mult.division_as_inverse`
  (14 / 230). Same computation, and the derivation is what carries to Grade 11.
- **Graph:** no node; it competes with `g5.frac.divide_unit_fractions` (117 downstream)
  and `g6.ns.divide_fraction_by_fraction` (116).

#### Common-denominator fraction division  ·  **AMBIGUOUS (provisional)**

- **Commonly taught:** Grade 5–6 — a minority method, present in Investigations and
  advocated in the reform literature. Give both fractions a common denominator, then
  divide the numerators: 3/4 ÷ 2/4 = 3 ÷ 2.
- **Used for:** dividing fractions.
- **Role:** terminal in the programs that use it; more often a bridge to the reciprocal.
- **Simple:** fails against the reciprocal method — it needs a common-denominator step
  first, which the reciprocal method does not.
- **Certain:** passes. Nothing is chosen.
- **Generalizable:** passes arithmetically, and it makes the *meaning* of fraction
  division visible in a way the reciprocal does not: it is transparently "how many of
  these fit into that." But it does not extend to rational expressions as cleanly, where
  the reciprocal is the operative move.
- **Longitudinal:** a legitimate bridge to the reciprocal rather than a competitor to it —
  it explains the answer the reciprocal computes.
- **The tension:** it is the rare case where the more conceptually transparent method is
  the less simple one, and where a method is worth teaching *because* it explains a
  second method rather than because it is used. Whether that earns a place in a curriculum
  that values simplicity is Doc's call; it is the same bridge-versus-terminal question as
  `DECISIONS.md` #15, in an unusual form.
- **Alternative:** multiplying by the reciprocal as the terminal method.
- **Graph:** no node; the concept is `g6.ns.divide_fraction_by_fraction` (116 downstream).

### Decimals & percent (Grade 4–7)

*Chain: decimal notation as an extension of fraction notation (G4) → four operations with
decimals (G5) → percent (G6–G7) → scientific notation (G8).*

#### Decimal notation as extended place value  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 4 — the Linear Progression names it exactly this way,
  *decimal notation as an extension of fraction notation*.
- **Used for:** introducing decimals.
- **Role:** terminal — it is the concept, not a procedure.
- **Simple:** passes. The place-value table the student has had since Grade 2 continues
  to the right.
- **Certain:** passes.
- **Generalizable:** passes. Every decimal operation then follows from place value rather
  than from its own rule, and the same extension carries to scientific notation at
  Grade 8 and to significant figures wherever they appear.
- **Longitudinal:** the alternative — treating decimals as a new number type with their
  own rules — forces a separate rule for each of the four operations, none of which
  generalizes. Treating them as place value extended means the Grade 2 algorithms already
  work, which is why `g5.dec.four_operations` sits at 9 direct uses without needing new
  machinery.
- **Graph:** `g4.dec.decimal_notation` → `g5.dec.four_operations` (9 / 166).

#### "Move the decimal point"  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 5–8 — universal shorthand for multiplying and dividing by
  powers of ten, and for converting between decimals and percents. Named in the
  *Nix the Tricks* family of place-value tricks.
- **Used for:** ×10, ÷10, ×100, decimal-to-percent conversion.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes, if the direction is remembered — and the direction is exactly what
  students reverse, because the phrase gives no reason to anchor it to. "Move it left or
  right?" is a question the method cannot answer from its own resources.
- **Generalizable:** **fails.** The decimal point does not move; it marks the boundary
  between whole and fractional place value and stays put while the *digits* shift. Taught
  as a moving point, the student has a rule with no explanation, no way to recover the
  direction, and nothing to bring to scientific notation at Grade 8 — where the whole
  skill is tracking how many places the digits shifted and in which direction.
- **Longitudinal:** the correct statement costs nothing extra at Grade 5 and pays at
  Grade 8 and Grade 11. The incorrect one has to be quietly abandoned when a student asks
  why, and it shares a root with "add a zero" — both describe the appearance of a
  place-value shift rather than the shift itself.
- **Alternative:** "each digit shifts one place per power of ten," from
  `g2.pv.place_value_1000` (8 / 248), which the student already has and which carries
  directly into `g8.exp.scientific_notation`.
- **Graph:** no node; it competes with the reasoning in `g5.dec.four_operations`
  (9 / 166).

#### "Count the decimal places" for decimal multiplication  ·  **AMBIGUOUS (provisional)**

- **Commonly taught:** Grade 5 — universal. Multiply as whole numbers, then place the
  point by totalling the decimal places in the factors.
- **Used for:** multiplying decimals.
- **Role:** terminal.
- **Simple:** passes. One count, one placement.
- **Certain:** passes.
- **Generalizable:** passes as a procedure — it works on any two decimals — but it is a
  rule the student cannot derive or check. It is correct precisely because it is fraction
  multiplication in disguise: tenths times hundredths is thousandths, so three places.
- **Longitudinal:** this is the whole question. Stated as a counting rule it is a dead
  end that gives the student nothing when the result looks wrong. Stated as *tenths times
  hundredths gives thousandths* it is `g4.dec.decimal_notation` doing exactly the work it
  was introduced to do, and it self-checks against estimation.
- **The tension:** unlike the butterfly or keep-change-flip, the procedure here is not
  merely defensible but standard, and no one proposes replacing it. What is at stake is
  whether a correct, certain, generalizable *procedure* still fails the filter when it is
  routinely taught without its reason. That is a question about the filter's scope rather
  than about this method, and it recurs — the quadratic formula and the exponent rules
  raise it again. Flagged for Doc rather than answered.
- **Alternative:** none as a procedure; the question is whether the derivation is required
  alongside it.
- **Graph:** no node; the concept is `g5.dec.four_operations` (9 / 166).

#### "Of means multiply" for percent problems  ·  **FAILS — certain, generalizable (provisional)**

- **Commonly taught:** Grade 6–7 — the percent branch of the key-word strategy;
  ubiquitous in test prep.
- **Used for:** translating percent problems into arithmetic.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** **fails.** It handles "what is 20% of 60" and breaks on "15 is what percent
  of 60" and "20% of what is 12," which are the same relationship read from different
  ends. Two of the three standard percent questions defeat it.
- **Generalizable:** **fails.** It is word-matching, so it inherits the key-word
  strategy's whole failure mode: it degrades exactly as problems get harder, and it
  teaches scanning for words instead of reading for structure — the habit Grade 6
  algebraic modelling has to undo.
- **Longitudinal:** dead end. Percent is a ratio with a fixed denominator, and every
  percent question is one proportion read from a different unknown. A student who sees
  that has one method for all three question types and carries it into Grade 7
  proportional reasoning intact.
- **Alternative:** percent as a ratio out of 100, solved as a proportion — reusing
  `g6.ratio.ratio_concept` (6 direct uses / 124 downstream) and
  `g7.prop.solve_proportion` (10 / 48), both of which the student needs anyway.
- **Graph:** no node; it competes with `g6.ratio.ratio_concept` (6 / 124).

### Ratio & proportion (Grade 6–7)

*Chain: ratio as multiplicative comparison (G6) → unit rate (G6) → constant of
proportionality (G7) → solve a proportion (G7) → slope (G8) → similar figures (G10) →
trigonometric ratios (G10).*

#### Ratio tables and scaling to a unit rate  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 6–7 — standard in Eureka, Illustrative Mathematics, and the
  Common Core *Progressions*, which treat the ratio table as the primary representation.
- **Used for:** finding equivalent ratios and solving proportion problems.
- **Simple:** passes. Multiply or divide both quantities by the same factor.
- **Certain:** passes.
- **Generalizable:** passes. It is `g4.frac.equivalent_fractions` applied to a pair of
  quantities — the same "multiply by a form of 1" move, one grade later, on a new object.
  Scaling to a unit rate then gives the constant of proportionality directly, which is
  the slope of the corresponding line at Grade 8.
- **Role:** both.
- **Longitudinal:** the constant of proportionality, unit rate, and slope are the same
  number under three names, and a student who reaches them by scaling sees that. The
  method carries into similar figures at Grade 10 and into trigonometric ratios, which
  are constants of proportionality for a given angle.
- **Graph:** `g6.ratio.ratio_concept` (6 direct uses / 124 downstream) →
  `g6.ratio.unit_rate` → `g7.prop.constant_of_proportionality` (6 / 117).

#### Cross-multiplication for solving proportions  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 6–8 — near-universal, often as "cross multiply and divide."
  Named separately from the fraction-comparison version in *Nix the Tricks*.
- **Used for:** solving a/b = c/d for an unknown.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes mechanically.
- **Generalizable:** **fails.** It is a single-purpose rule for a single equation shape.
  It does not extend to a/b = c/d + e, it obscures that the actual operation is
  multiplying both sides by both denominators — which *is* general — and it arrives just
  as the student is learning that equations are solved by doing the same thing to both
  sides, teaching a competing move at exactly the wrong moment.
- **Longitudinal:** fails retroactively. Grade 9 rational equations and Grade 11 rational
  expressions both need "multiply both sides by the denominators"; neither needs a cross.
  The student who has the cross has to learn the general move anyway and has spent two
  years building a habit that competes with it.
- **Alternative:** multiply both sides by the denominators, from
  `g7.eq.multi_step_equations` — the same balance reasoning used everywhere else, and
  the move that actually generalizes. Scaling by a unit rate handles most Grade 6–7
  proportion problems without any equation at all.
- **Graph:** no node; it competes with `g7.prop.solve_proportion` (10 direct uses /
  48 downstream).

#### Tape diagrams / bar models  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 3–7 — Singapore in origin; adopted by Eureka and
  Illustrative Mathematics, and the standard representation in the *Progressions*.
- **Used for:** representing part-whole and multiplicative comparison relationships,
  especially in word problems.
- **Role:** bridge.
- **Simple:** passes. Rectangles proportional to quantities; nothing to memorize.
- **Certain:** passes — it is a representation, not a procedure, so there is nothing to
  execute incorrectly.
- **Generalizable:** passes. The same diagram serves addition and subtraction at Grade 3,
  fractions at Grade 5, ratios at Grade 6, and the setup of a linear equation at Grade 7,
  where the bar becomes the expression.
- **Longitudinal:** this is the structural alternative to key-word matching, and it is
  what makes the transition to algebraic modelling continuous rather than abrupt: the
  student who has drawn the relationship can write it symbolically, because the diagram
  already *is* the relationship.
- **Graph:** no node; it serves `g6.expr.write_expression` (8 / 189) and
  `g6.ratio.ratio_concept` (6 / 124).

### Negative numbers & the number system (Grade 6–7)

*Chain: negative numbers on the number line (G6) → operations with rational numbers
including negatives (G7) → every algebraic manipulation thereafter.*

#### The number line extended left  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 6 — universal.
- **Used for:** introducing negative numbers and ordering them.
- **Role:** both.
- **Simple:** passes. The line the student has had since Grade 1 continues past zero.
- **Certain:** passes.
- **Generalizable:** passes. Ordering, absolute value as distance from zero, addition as
  movement, and subtraction as difference all read directly off the line, and the same
  line becomes an axis at Grade 5–6 and the real number line at Grade 8.
- **Longitudinal:** this is why the fraction number line at Grade 3 mattered. A student
  who already located fractions on a line extends it left with no re-conception; a
  student who only ever saw fractions as parts of a pie has nothing to extend.
- **Graph:** `g6.ns.negative_numbers` (10 direct uses / 155 downstream).

#### Subtraction as adding the opposite  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 6–7 — standard, though frequently displaced by the mnemonic
  below.
- **Used for:** subtracting signed numbers.
- **Role:** terminal.
- **Simple:** passes. One restatement, then addition.
- **Certain:** passes. No case split at all — which is the point, since the mnemonics
  exist to manage case splits this method dissolves.
- **Generalizable:** passes. It collapses subtraction into addition permanently, which is
  what makes combining like terms, polynomial subtraction, and vector subtraction the
  same operation as addition rather than a second one to learn.
- **Longitudinal:** called back constantly and never modified. Grade 9 polynomial
  subtraction is this rule applied term by term; Grade 12 antiderivatives rely on the
  same additive-inverse structure.
- **Graph:** `g7.rat.operations_with_negatives`.

#### Keep-Change-Change / Same-Change-Change  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 6–7 — near-universal mnemonic for signed subtraction; named
  in *Nix the Tricks*.
- **Used for:** rewriting a − b as a + (−b).
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes mechanically, but it is one of a family of nearly identical rhymes
  the student meets in the same two-year window — keep-change-flip for fraction division,
  keep-change-change for integer subtraction — governing unrelated operations. The
  collision is the practical failure mode, and it is predictable.
- **Generalizable:** **fails.** The operation it names is correct and fully general; the
  mnemonic carries none of the reason, so it cannot be recovered when misremembered and
  transfers to nothing. It is the same diagnosis as keep-change-flip: right destination,
  route with no map.
- **Longitudinal:** what the rhyme encodes — that subtracting is adding the opposite — is
  a permanent structural fact. Taught as the fact, it needs no mnemonic. Taught as a
  mnemonic, the fact is never available.
- **Alternative:** subtraction as adding the opposite, stated as such.
- **Graph:** no node; it competes with `g7.rat.operations_with_negatives`.

#### "Two negatives make a positive"  ·  **FAILS — certain (provisional)**

- **Commonly taught:** Grade 6–7 — folk rule, universal, and stated without qualification
  far more often than with one.
- **Used for:** intended for multiplication and division of signed numbers.
- **Role:** terminal.
- **Simple:** passes — which is why it survives despite being false as stated.
- **Certain:** **fails.** It is true for multiplication and division and false for
  addition: −3 + −5 is −8, not 8. Students apply it to addition constantly, and it is the
  rule that makes them do so, because as stated it names no operation. A method that
  produces confident wrong answers on a neighbouring operation fails certainty in the
  most damaging way available.
- **Generalizable:** fails with it. Even restricted to multiplication it is a memorized
  sign rule with no reason attached, so it gives the student nothing when they meet
  (−x)(−y) symbolically at Grade 9.
- **Longitudinal:** dead end, and an actively harmful one — it is unlearned rather than
  extended, and the unlearning happens through wrong answers.
- **Alternative:** state the operation. For multiplication, that a negative factor
  reverses direction on the number line, so two reversals restore it — visible on
  `g6.ns.negative_numbers` and consistent with multiplication as repeated addition. For
  addition, adding the opposite, which needs no sign rule at all.
- **Graph:** no node; it competes with `g7.rat.operations_with_negatives`.

#### Two-color counters and zero pairs  ·  **AMBIGUOUS (provisional)**

- **Commonly taught:** Grade 6–7 — standard manipulative in Eureka and most reform
  programs. Red and yellow chips; a red and a yellow cancel to zero.
- **Used for:** introducing signed addition and subtraction concretely.
- **Role:** bridge.
- **Simple:** fails as a terminal method — building and cancelling piles does not scale
  past small numbers and cannot represent non-integers at all.
- **Certain:** passes.
- **Generalizable:** passes as a concept. The zero pair *is* the additive inverse, which
  is a permanent structural fact and exactly what "adding the opposite" formalizes.
- **Longitudinal:** the counters are set down but the additive inverse is not — it
  reappears as the reason equations can be solved by adding to both sides, and again in
  every later system with an identity and inverses.
- **The tension:** same as ten frames and the box model. Assessed as a bridge it is
  clean; assessed on all three criteria the simplicity failure is real. Governed by
  `DECISIONS.md` #15.
- **Alternative:** adding the opposite as the terminal method; the counters' standing as
  a bridge pending #15.
- **Graph:** no node; it serves `g6.ns.negative_numbers` (10 / 155).

### Expressions, equations & functions (Grade 6–9)

*Chain: write an expression (G6) → one-step equations (G6) → multi-step (G7) →
inequalities (G7) → variable on both sides (G9) → literal equations (G9) → function
concept (G8) → function notation (G9) → every later solving task.*

#### Doing the same thing to both sides  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 6–9 — universal in principle; frequently displaced in
  practice by the shortcut below.
- **Used for:** solving any equation.
- **Role:** terminal.
- **Simple:** passes. One operation, applied twice.
- **Certain:** passes. No case split, no choice that affects correctness.
- **Generalizable:** passes as widely as anything in the curriculum. It is the same move
  on a one-step equation at Grade 6, a rational equation at Grade 11, a trigonometric
  equation at Grade 11, and a differential equation past Grade 12. It is also what makes
  extraneous solutions legible at Grade 11 — the student can see which step was not
  reversible.
- **Longitudinal:** rooted in division as the inverse of multiplication
  (`g3.mult.division_as_inverse`, 14 direct uses), which is where the student first meets
  "undo an operation." Solving is that idea applied to both sides at once, so Grade 6 is
  a re-expression of Grade 3, not a new topic.
- **Graph:** `g6.eq.one_step_equation` → `g7.eq.multi_step_equations` →
  `g9.lin.solve_both_sides`.

#### "Move it to the other side and change the sign"  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 7–9 — pervasive as classroom shorthand, rarely as program
  doctrine.
- **Used for:** isolating a variable.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes for additive terms and **fails** the moment the student generalizes
  it, as they invariably do, to multiplicative ones — "move the 3 over and make it −3"
  applied to 3x = 12. The rule gives no way to tell which case is which, because it never
  named an operation.
- **Generalizable:** **fails.** Terms do not move and signs do not spontaneously change;
  the same quantity is being subtracted from both sides, and the appearance of movement
  is the residue. Taught as movement, the student has nothing when the equation is
  `2/(x+1) = 5`, and nothing to say about why squaring both sides can introduce a
  solution but subtracting cannot.
- **Longitudinal:** fails retroactively. Grade 11 extraneous solutions require knowing
  *what operation was performed on both sides*; a student whose model is that terms
  migrate cannot answer that question, and this is the specific place the shortcut's bill
  comes due.
- **Alternative:** do the same thing to both sides, stated as such. Identical keystrokes,
  and it survives to Grade 12.
- **Graph:** no node; it competes with `g7.eq.multi_step_equations` and
  `g9.lin.solve_both_sides`.

#### "Cancel"  ·  **FAILS — certain (provisional)**

- **Commonly taught:** Grade 6–12 — the single most overloaded word in school
  mathematics. Used for additive inverses, multiplicative inverses, and crossing out
  matching symbols in a fraction.
- **Used for:** anything that makes symbols disappear.
- **Role:** terminal.
- **Simple:** passes, catastrophically — one word covers operations that are not the same.
- **Certain:** **fails.** "Cancel" licenses crossing the x's in (x + 3)/x, which is
  false, by exactly the same verbal rule that licenses it in 3x/x, which is true. The
  student cannot distinguish them because the word does not.
- **Generalizable:** fails. It names no operation, so nothing can be derived from it and
  no error can be caught by it. It is the reason simplifying rational expressions at
  Grade 11 is a reliable failure point.
- **Longitudinal:** a dead end that actively degrades. Its damage grows with the
  complexity of the expressions it is applied to, which is the opposite of what a method
  should do.
- **Alternative:** name the operation — "adds to zero" or "divides to one." Both are
  precise, both are already available from `g3.mult.division_as_inverse`, and the
  distinction between them is exactly what prevents the (x + 3)/x error.
- **Graph:** no node; it competes with `g11.rat.simplify_by_factoring`.

#### PEMDAS as an ordered list  ·  **FAILS — certain (provisional)**

- **Commonly taught:** Grade 5–9 — universal in the US as PEMDAS or "Please Excuse My
  Dear Aunt Sally"; BIDMAS and BODMAS elsewhere. Named in *Nix the Tricks*.
- **Used for:** order of operations.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** **fails as a list of six.** Multiplication and division share a level and
  are performed left to right, as do addition and subtraction. Read as an ordered list —
  which is how the acronym reads and how students use it — it gets 8 ÷ 2 × 4 wrong, and
  the national variants disagree with each other about whether division or multiplication
  comes "first," which is itself the evidence that neither does.
- **Generalizable:** fails as stated. The actual structure is a hierarchy of three levels
  reflecting how the operations were built — multiplication is repeated addition, so it
  binds tighter; exponentiation is repeated multiplication, so it binds tighter still.
  That reason generalizes to why exponent towers evaluate top-down and why function
  composition binds as it does. Six letters in a row generalize to nothing.
- **Longitudinal:** the repo already treats order of operations as a *convention* with a
  Grade 5 onset rather than as content (`skills.csv` `onset=5`,
  `prerequisite-map.md` §4b). That framing makes the failure sharper, not softer: a
  convention taught with a false mnemonic is a convention the student cannot apply
  correctly.
- **Alternative:** the three-level hierarchy — grouping, then exponents, then
  multiplication/division left to right, then addition/subtraction left to right — taught
  as a consequence of how the operations are built on each other, which is
  `g2.mult.repeated_addition` (8 / 242) doing work five grades later.
- **Graph:** `g5.ooo.order_of_operations` (convention, Grade 5 onset).

#### The function machine  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 6–9 — near-universal as the introduction to functions; input
  goes in, output comes out, one output per input.
- **Used for:** introducing the function concept.
- **Role:** bridge.
- **Simple:** passes. One box, one rule.
- **Certain:** passes.
- **Generalizable:** passes. The machine is the definition — a rule assigning exactly one
  output to each input — so nothing about it is discarded when the formal definition
  arrives at Grade 8. It also makes composition and inversion natural: machines in series,
  and the machine run backwards.
- **Longitudinal:** the "run it backwards" reading is the direct ancestor of inverse
  functions at Grade 10–11, which is `g3.mult.division_as_inverse` generalized to
  functions. The metaphor is set down, the structure is not.
- **Graph:** `g8.fn.function_concept` → `g9.fn.evaluate_function` (6 / 37).

### Systems of equations & inequalities (Grade 8–9)

*Chain: two-variable systems (G8) → graphing, substitution, and elimination (G9) →
classifying solutions (G9) → systems of inequalities (G9) → matrix methods beyond G12.*

Unusually, this is a topic where the curriculum deliberately teaches three methods for
one task. That is not a filter failure — the three answer different questions — but it
does mean the filter applies to the *set* rather than to each in isolation.

#### Substitution and elimination taught as one idea  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 9 — both are universal; teaching them as related is not.
- **Used for:** solving a two-variable linear system exactly.
- **Role:** terminal.
- **Simple:** passes. Each is a short, fixed procedure.
- **Certain:** passes. Both work on every linear system, and both reveal a dependent or
  inconsistent system by producing an identity or a contradiction rather than failing
  silently.
- **Generalizable:** passes. Both are the same move — reduce two unknowns to one by
  replacing one equation with an equivalent statement — and both extend to three-variable
  systems and to the matrix methods that follow. Elimination in particular is Gaussian
  elimination in miniature.
- **Longitudinal:** substitution generalizes further in one direction (it handles
  non-linear systems, which elimination often cannot), elimination in another (it scales
  to larger systems and to matrices). Taught as two unrelated recipes, the student picks
  by habit; taught as one idea with two entry points, the choice becomes a judgment about
  the system in front of them — which is the reasoning the framework is after.
- **Graph:** `g8.sys.two_variable_systems` → `g9.sys.solve_by_substitution`,
  `g9.sys.solve_by_elimination` → `g9.sys.classify_solutions`.

#### Solving a system by graphing  ·  **AMBIGUOUS (provisional)**

- **Commonly taught:** Grade 8–9 — usually first, as the introduction.
- **Used for:** finding the solution to a system.
- **Role:** contested — bridge in intent, terminal in some courses.
- **Simple:** passes.
- **Certain:** **fails as a solving method.** It reads an approximate answer off a
  picture, and it cannot produce a non-integer solution at all. A system whose solution is
  (7/3, −1/5) is invisible to it.
- **Generalizable:** passes as a *concept* and fails as a procedure — the same split as
  number-line subtraction at Grade 2. That a solution is where the graphs meet is the idea
  that makes systems mean something, that explains what "no solution" and "infinitely many"
  look like, and that carries to non-linear systems and to Grade 12 intersections. Reading
  coordinates off graph paper carries nowhere.
- **Longitudinal:** the graph is already authored with all three methods present, which is
  the curriculum taking the position that graphing earns its place. The question is what
  it earns it *as*.
- **The tension:** graphing is the clearest case in the catalog of a method that is
  indispensable as a bridge and unusable as a terminal algorithm — sharper even than
  two-column proof, because here the terminal failure is a wrong answer rather than a
  wrong format. Governed by `DECISIONS.md` #15.
- **Alternative:** substitution or elimination for the answer; graphing retained for what
  the answer means and for classifying the system.
- **Graph:** `g9.sys.solve_by_graphing` → `g9.sys.classify_solutions`;
  `g9.ineq.graph_system`.

### Exponents, radicals & logarithms (Grade 8–11)

*Chain: perfect square roots (G8) → integer exponent rules (G8) → zero and negative
exponents (G9) → rational exponents (G11) → radicals (G11) → logarithms as inverses
(G11).*

#### Exponent rules derived from expanded form  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 8–9 — the derivation is standard in better programs; the
  memorized list below is more common in practice.
- **Used for:** product, quotient, and power rules.
- **Simple:** passes. Write out the factors, count them.
- **Certain:** passes.
- **Generalizable:** passes. Counting factors gives every rule at once rather than three
  to memorize, and it makes the zero and negative cases *consequences* rather than new
  facts: x³/x³ is 1 and also x⁰, so x⁰ is 1; x²/x³ leaves one factor in the denominator,
  so x⁻¹ is 1/x. It extends to rational exponents at Grade 11 by the same argument.
- **Longitudinal:** the derivation is what makes Grade 11 rational exponents and Grade 11
  logarithm properties recognizable rather than novel — the log properties are the
  exponent rules restated, and a student who derived one can derive the other.
- **Graph:** `g8.exp.integer_exponent_rules` (6 direct uses / 87 downstream) →
  `g9.exp.zero_negative_exponents` → `g11.rad.rational_exponents`.

#### Exponent and logarithm rules as memorized lists  ·  **AMBIGUOUS (provisional)**

- **Commonly taught:** Grade 8–11 — the dominant classroom practice: three exponent rules
  and three log properties presented as facts to know.
- **Used for:** manipulating exponential and logarithmic expressions.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes — the rules as stated are correct.
- **Generalizable:** the rules generalize; the *list* does not. A student holding six
  unmotivated facts predictably invents a seventh — log(a + b) = log a + log b is the
  standard casualty — because nothing in a list says which patterns are and are not
  legitimate.
- **Longitudinal:** this is the same question raised by "count the decimal places" in
  Phase 1, now at higher stakes: whether a correct, certain, generalizable *procedure*
  still fails the filter when it is routinely taught without its derivation. Here the
  case is stronger than at decimals, because the log properties are literally the exponent
  rules restated, so the derivation is available at no extra cost and buys the whole
  second set free.
- **The tension:** the filter as written evaluates methods, and this is arguably not a
  method but a *manner of teaching* one. If the filter reaches it, a large class of
  standard practice is in scope; if it does not, the filter cannot speak to the most
  common way generalizable methods get taught non-generalizably. Doc's call.
- **Alternative:** derivation from expanded form for exponents, and from the
  exponential-logarithmic conversion for logs — both already in the graph.
- **Graph:** `g11.explog.log_properties`; `g8.exp.integer_exponent_rules` (6 / 87).

#### Logarithms as the inverse of exponentiation  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 11 — the Linear Progression names it exactly this way,
  *exponential and logarithmic functions introduced as inverse operations*.
- **Used for:** defining and evaluating logarithms.
- **Role:** terminal.
- **Simple:** passes. One conversion between two forms of the same statement.
- **Certain:** passes.
- **Generalizable:** passes. "What power gives this?" is the undo question, so the whole
  topic is one instance of a structure the student has had since Grade 3.
- **Longitudinal:** `skills.csv` already records this as a stage in the
  division-as-inverse call-back chain — undo generalized to functions. A student who met
  logs as a new species of object has to be told what they are for; a student who met
  them as the exponential's undo already knows.
- **Graph:** `g11.explog.convert_exp_log_form` → `g11.explog.evaluate_log` →
  `g11.explog.graph_log_as_inverse`.

#### Simplifying radicals and rationalizing denominators  ·  **PASSES (provisional)**

*Noted for completeness rather than contest — both are already modelled as conventions
with a Grade 11 onset (`skills.csv` `onset=11`), not as content, per the framework's
"skills become conventions once taught" principle.*

- **Commonly taught:** Grade 9–11 — universal.
- **Used for:** putting a radical answer in conventionally preferred form.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes.
- **Generalizable:** passes, with the caveat the framework already records: rationalizing
  is a *convention*, and the output-form principle means a skill producing a radical does
  not depend on the skill that transforms it. The filter applies to the procedure, which
  is fine; the question of whether the convention earns its place is separate and already
  settled by the onset model.
- **Longitudinal:** rationalizing is largely a pre-calculator convention whose practical
  value has narrowed, but it remains genuinely useful where an exact form must be compared
  or a limit evaluated — which is why Grade 11 onset, rather than removal, is the right
  treatment and is what the repo already does.
- **Graph:** `g11.rad.simplify_radical` and `g11.rad.rationalize_denominator`, both
  conventions with Grade 11 onset.

### Polynomials, factoring & quadratics (Grade 9–11)

*Chain: distributive property (G6) → monomial × polynomial (G9) → polynomial × polynomial
(G9) → factoring (G9) → quadratics (G9) → higher-degree polynomials and rational
expressions (G11).*

#### The distributive property, extended to multi-term quantities  ·  **PASSES (provisional)**

*`framework.md` § Design Philosophy names this as the adopted route when it rejects FOIL.
Restated here so the catalog reads on its own.*

- **Commonly taught:** Grade 9 — universal as a topic; frequently displaced in practice by
  FOIL for the binomial case specifically.
- **Used for:** multiplying any two polynomials.
- **Role:** terminal.
- **Simple:** passes. One rule — every term times every term — with no case analysis and
  nothing new to learn, since the student has had distribution since Grade 6.
- **Certain:** passes. The number of products is determined by the factors, and there is
  no ordering to remember.
- **Generalizable:** passes indefinitely. Binomial by binomial, trinomial by binomial,
  polynomial by polynomial of any size — the same rule, unmodified. `framework.md` states
  it directly: the distributive property "generalizes indefinitely and never needs to be
  'unlearned' later."
- **Longitudinal:** `prerequisite-map.md` §5 quantifies the case — the distributive route
  feeds a large share of the graph while FOIL feeds a dead end. Factoring is this rule
  run backwards, so a student who has it has half of factoring already; rational
  expressions at Grade 11 need it; and the limit-definition derivative at Grade 12
  expands a binomial power the student must handle without a mnemonic.
- **Graph:** `g9.poly.multiply_mono_poly` → `g9.poly.multiply_poly_poly` (6 direct uses /
  53 downstream).

#### FOIL  ·  **FAILS — generalizable (provisional)**

*Doc named this one. `framework.md` § Design Philosophy already carries it as the filter's
"does not generalize" negative example, and `skills.csv` records the rejection on two
rows. Restated in full here.*

- **Commonly taught:** Grade 9 — a mnemonic (First, Outer, Inner, Last), taught almost
  everywhere alongside or instead of the distributive property.
- **Used for:** multiplying two binomials.
- **Role:** terminal algorithm — which is the whole problem. It is presented as *the*
  method for the case, not as a picture of one.
- **Simple:** passes. Four products and a mnemonic to order them.
- **Certain:** passes. It works every time, on the one case it covers.
- **Generalizable:** **fails.** It covers binomial × binomial and nothing else. The moment
  a factor has three terms the mnemonic has no letters left, and the student needs a
  different procedure — so the method must be discarded rather than extended.
  `framework.md`: "completely useless the moment a polynomial has more terms."
- **Longitudinal:** fails retroactively at Grade 9, per Method Selection: Longitudinal
  Alignment. FOIL is not a concrete instance of the general structure — it is a
  term-ordering rule that happens to produce the right answer in one case, so nothing
  downstream can call it back. Every consumer of `g9.poly.multiply_poly_poly` — factoring,
  quadratics, rational expressions, and the Grade 12 limit-definition derivative — needs
  the general method the student would then have to learn from scratch.
- **Alternative:** the distributive property extended to multi-term quantities, above. The
  graph is already authored this way: `g9.poly.multiply_mono_poly` is noted "Distributive
  property - the generalizable root the framework prefers over FOIL," and
  `multiply_poly_poly` is noted "Framework explicitly rejects FOIL here."
- **Graph:** no node; FOIL is not in the graph. It competes with
  `g9.poly.multiply_poly_poly` (6 / 53).

#### Synthetic division  ·  **RESOLVED 2026-07-26, cut.**

*Doc's ruling (`DECISIONS.md` #1). The node `g11.poly.synthetic_division` was removed from
`skills.csv` after confirming zero downstream connections; the graph went 280 → 279 nodes.
Restated here because Doc named it, and because the catalog should record cut methods
rather than let them silently vanish.*

- **Commonly taught:** Grade 11 — standard in most Algebra II courses.
- **Used for:** dividing a polynomial by a linear factor.
- **Role:** terminal.
- **Simple:** passes — markedly so; it is faster than long division on the case it covers.
- **Certain:** passes.
- **Generalizable:** **fails.** It works only when the divisor is linear. The moment the
  divisor is quadratic, a separate procedure is needed — and that separate procedure is
  polynomial long division, which covers the linear case too.
- **Longitudinal:** same failure shape as FOIL, and Doc ruled it on those grounds:
  polynomial long division covers every case including this one, and is a direct
  structural extension of the Grade 4 numeric long division the framework already
  endorses. Teaching both means teaching a shortcut that is subsumed by the method the
  student needs anyway.
- **Alternative:** polynomial long division, which carries the full load unchanged.
- **Graph:** cut. Formerly `g11.poly.synthetic_division`; the load sits on
  `g11.poly.long_division`.

#### Polynomial long division  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 11 — universal.
- **Used for:** dividing any polynomial by any polynomial.
- **Role:** terminal.
- **Simple:** passes. The same divide-multiply-subtract-bring-down cycle as numeric long
  division.
- **Certain:** passes. No estimation at all — the leading terms determine each quotient
  term exactly, so it is *more* certain than its numeric ancestor.
- **Generalizable:** passes. Any divisor of any degree, unmodified.
- **Longitudinal:** the payoff of the Grade 4 choice. `skills.csv` notes it as a "direct
  structural extension of numeric long division," which is what makes Grade 11 a
  re-expression rather than a new topic — and which is exactly the efficiency Method
  Selection: Longitudinal Alignment exists to capture. It feeds the remainder and factor
  theorems.
- **Graph:** `g11.poly.long_division` → `g11.poly.remainder_factor_theorem`.

#### Factoring by grouping  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 9 — standard.
- **Used for:** factoring four-term polynomials, and trinomials with leading coefficient
  not 1 after splitting the middle term.
- **Role:** terminal.
- **Simple:** passes. Group, factor each group, factor the common binomial.
- **Certain:** passes.
- **Generalizable:** passes. It is distribution run backwards, applied twice, and it
  extends to higher-degree polynomials at Grade 11 without modification.
- **Longitudinal:** the general method for the a ≠ 1 case, which is where the shortcuts
  below cluster. It also reuses `g9.poly.factor_gcf` (7 direct uses / 53 downstream)
  rather than introducing new machinery.
- **Graph:** `g9.poly.factor_by_grouping`; rests on `g9.poly.factor_gcf` (7 / 53).

#### "Slide and divide" / "bottoms up" / the AC method  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 9 — widespread for factoring a trinomial with leading
  coefficient not 1. Multiply a by c, factor the easier trinomial, then divide the roots
  by a and reduce.
- **Used for:** factoring ax² + bx + c when a ≠ 1.
- **Role:** terminal.
- **Simple:** passes on the surface — and this is the trap. The steps are few, but one of
  them is mathematically unjustified as presented: the student multiplies by a, factors a
  *different* polynomial, then divides it back out, with nothing in the method explaining
  why that is legitimate.
- **Certain:** passes mechanically.
- **Generalizable:** **fails.** It handles quadratic trinomials and nothing else. It does
  not extend to cubics, to four-term polynomials, or to any expression the student meets
  at Grade 11, and it produces no insight that transfers. Worse, it displaces factoring by
  grouping, which handles this case *and* the others.
- **Longitudinal:** fails retroactively. Grade 11's `zeros_by_factoring` and
  `simplify_by_factoring` need a general factoring capability; a student whose only
  a ≠ 1 method is slide-and-divide has a procedure that stops at quadratics.
- **Alternative:** factoring by grouping after splitting the middle term — same
  arithmetic, one fewer unexplained step, and it generalizes.
- **Graph:** no node; it competes with `g9.poly.factor_trinomial_a_not_1` and
  `g9.poly.factor_by_grouping`.

#### Guess-and-check factoring  ·  **FAILS — certain (provisional)**

- **Commonly taught:** Grade 9 — the default in many classrooms for trinomials; list
  factor pairs and test until one works.
- **Used for:** factoring quadratic trinomials.
- **Role:** terminal.
- **Simple:** fails. The step count is unbounded and depends on luck and on the size of
  the coefficients.
- **Certain:** **fails** on the framework's own definition — "works every time, with no
  guesswork" — since guessing is the method. It also fails silently in the other
  direction: a student who has not found a factorization cannot tell whether none exists
  or they have not looked hard enough, which is a question the discriminant answers
  immediately and guess-and-check never does.
- **Generalizable:** fails. Testing pairs does not extend past small integer coefficients
  and has no analogue for higher-degree polynomials.
- **Longitudinal:** dead end. It also actively obscures the Grade 9 sequence Doc already
  ruled on at `DECISIONS.md` #3 — where the *limits* of factoring are what motivate
  completing the square and then the quadratic formula. A student who thinks factoring
  fails because they guessed badly has not learned the lesson the sequence is built to
  teach.
- **Alternative:** splitting the middle term and factoring by grouping — deterministic,
  and it tells you when no rational factorization exists.
- **Graph:** no node; it competes with `g9.poly.factor_trinomial_a1` and
  `g9.poly.factor_trinomial_a_not_1`.

#### Completing the square, then the quadratic formula as its general result  ·  **RESOLVED 2026-07-26, order confirmed.**

*Doc's ruling (`DECISIONS.md` #3). The ordering was already correct in `skills.csv`; the
ruling documented why.*

- **Commonly taught:** Grade 9 — both are universal; the ordering is not. Many courses
  present the formula first as a fact to memorize.
- **Used for:** solving any quadratic.
- **Role:** terminal.
- **Simple:** passes. The formula is one substitution.
- **Certain:** passes. It works on every quadratic, including those with irrational and
  complex roots, where factoring fails.
- **Generalizable:** passes.
- **Longitudinal:** the ordering is the whole point, and Doc's ruling laid out the
  progression: linear methods fail on quadratics; factoring succeeds via the zero-product
  property but only for factorable cases; completing the square generalizes further but is
  slow and clunky; and completing the square on the *general* quadratic produces the
  formula as the payoff of that method rather than an arbitrary artifact to memorize.
  Taught in that order the formula is derived; taught first it is a fact with no
  ancestry — the exponent-rules problem at a higher grade.
- **Graph:** `g9.quad.complete_square` (7 direct uses / 14 downstream) →
  `g9.quad.quadratic_formula`; edge noted in `skills.csv` as "Derived FROM completing the
  square."

---

## Part 2: Geometry

### Shape, spatial sense & measurement (Pre-K–Grade 4)

*Chain: naming shapes (Pre-K–K) → composing and partitioning shapes (G1) → categorizing
by shared attributes (G3) → classifying by angle and side properties (G4) → formal
congruence and similarity (G10).*

#### Naming shapes by defining attributes rather than by appearance  ·  **PASSES (provisional)**

- **Commonly taught:** Pre-K–Grade 3 — the attribute-based approach is standard in the
  *Progressions* and in Eureka; appearance-based naming is what happens by default when
  it is not taught deliberately.
- **Used for:** identifying and classifying shapes.
- **Role:** terminal.
- **Simple:** passes. A triangle is a closed figure with three straight sides — one
  sentence, no exceptions.
- **Certain:** passes, and this is where it separates from the alternative. Attribute
  definitions classify the "upside-down" triangle and the very long thin rectangle
  correctly; visual prototypes do not.
- **Generalizable:** passes. Defining by attributes is the same move Grade 3 makes
  categorizing by shared attributes, Grade 4 makes classifying by angle and side, and
  Grade 10 makes with congruence criteria and quadrilateral properties. It is also the
  first place a child meets a *definition* as mathematics uses the word, which is what
  Grade 10 proof rests on.
- **Longitudinal:** the alternative — the equilateral triangle sitting on its base as the
  mental image of "triangle" — has to be unlearned, and the unlearning is well documented
  as a persistent difficulty into secondary school. Under Longitudinal Alignment that is a
  retroactive failure at Pre-K.
- **Graph:** `k.geo.name_2d_shapes` (3 direct uses / 248 downstream) →
  `g3.geo.categorize_by_attributes` → `g4.geo.classify_by_angle_side`.

#### Composing and partitioning shapes  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 1 — pattern blocks and tangrams; universal.
- **Used for:** building shapes from smaller shapes; partitioning into halves and fourths.
- **Role:** bridge.
- **Simple:** passes.
- **Certain:** passes.
- **Generalizable:** passes. Partitioning a shape into equal parts is the concrete
  ancestor of fractions at Grade 3, and composing is the ancestor of composite area at
  Grade 6 and composite solids at Grade 10 — decomposing a hard figure into easy ones is
  the same move throughout.
- **Longitudinal:** unusually load-bearing for a Grade 1 skill — `g1.geo.compose_shapes`
  sits at 6 direct uses and 243 downstream, which is Grade-3-level branching two grades
  early. The decompose-into-known-pieces habit it builds is what makes composite area and
  volume routine rather than novel.
- **Graph:** `g1.geo.compose_shapes` (6 / 243), `g1.geo.partition_halves_fourths`.

### Area, perimeter & volume (Grade 3–10)

*Chain: area as an extension of multiplication (G3) → perimeter (G3) → composite area
(G6) → circle area (G7) → volume as multiplication in three dimensions (G5) → surface
area and volume of solids (G10).*

#### Area as an extension of multiplication  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 3 — the Linear Progression names it exactly this way; tiling
  a rectangle with unit squares and recognizing rows × columns.
- **Used for:** establishing what area is and why the formula works.
- **Role:** both.
- **Simple:** passes. It is the array the student already has, filled in.
- **Certain:** passes.
- **Generalizable:** passes. Every later area result is this one decomposed —
  a triangle is half a rectangle, a parallelogram is a rectangle rearranged, a trapezoid
  is two triangles, a circle is the limit of a rearrangement, and a composite figure is a
  sum. Volume at Grade 5 is the same move with a third dimension, noted in `skills.csv`
  as exactly that.
- **Longitudinal:** the alternative — area as a formula list to memorize — needs a new
  entry per shape and gives the student nothing when the shape is unfamiliar, which is
  precisely the Grade 10 composite-solids task.
- **Graph:** `g3.area.area_as_multiplication` (6 direct uses / 128 downstream) →
  `g5.vol.volume_as_multiplication` → `g6.geo.composite_area` → `g10.area.polygon_area`.

#### Formula memorization without derivation  ·  **AMBIGUOUS (provisional)**

- **Commonly taught:** Grade 6–10 — the dominant practice for area, surface area, and
  volume; a reference sheet of formulas, often supplied on the assessment itself.
- **Used for:** computing area, surface area, and volume of standard figures.
- **Role:** terminal.
- **Simple:** passes — a lookup.
- **Certain:** passes, given the right formula.
- **Generalizable:** the formulas generalize within their shapes; the *list* does not.
  A student with a list and no derivations cannot handle a composite solid, cannot tell
  whether a half-remembered formula is right, and cannot answer why a cone is one third
  of its cylinder — a fact the list asserts and nothing explains.
- **Longitudinal:** the derivations are cheap and mutually reinforcing (parallelogram
  from rectangle, triangle from parallelogram, trapezoid from triangles), and every one of
  them calls back `g3.area.area_as_multiplication`. Where the list is genuinely
  unavoidable — the sphere, before calculus — it is worth saying so, which itself teaches
  something about what a derivation is.
- **The tension:** this is the third appearance of the rule-versus-reason question, after
  "count the decimal places" and the exponent and log rules. It is the same question in a
  third strand, which is itself the finding: if the filter reaches manner-of-teaching, it
  reaches a large body of standard practice across the whole curriculum. Doc's call, and
  probably one ruling covering all three.
- **Alternative:** derive from area-as-multiplication where the derivation is within
  reach; state plainly where it is not.
- **Graph:** `g10.area.polygon_area`, `g10.area.volume_solids`,
  `g10.area.surface_area_solids`.

#### Perimeter and area taught together as contrasting quantities  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 3–4 — standard, and the confusion between the two is one of
  the best-documented persistent errors in elementary geometry.
- **Used for:** distinguishing the distance around from the space inside.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes.
- **Generalizable:** passes, and it earns its place by what it prevents. Holding the two
  side by side — same perimeter, different areas — makes them different *kinds* of
  quantity rather than two formulas to confuse, which is the distinction Grade 10 needs
  for scale factor, where lengths scale by k, areas by k², and volumes by k³.
- **Longitudinal:** `skills.csv` already records perimeter's genuine consumer —
  circumference *is* perimeter generalized to a curve — which is why the Grade 3 skill
  survived the orphan review of 2026-07-25.
- **Graph:** `g3.area.perimeter` → `g7.geo.circle_circumference`;
  `g10.geo.scale_factor_ratios`.

### The coordinate plane & coordinate geometry (Grade 5–10)

*Chain: plot a point (G5) → quadrants and negative coordinates (G6) → slope (G8) →
transformations (G8) → distance and midpoint (G10) → rule-generated points (G9, G11) →
polar coordinates (G12).*

#### Two crossed number lines, located by positional language  ·  **RESOLVED 2026-07-27, confirmed as-is.**

*Doc's ruling, 2026-07-27. Migrated into this file from the per-skill pass that preceded
it; the ruling and its reasoning are unchanged.*

- **Commonly taught:** Grade 5 — two number lines crossed at an origin, with points
  located "over and up."
- **Used for:** locating and naming a point by ordered pair.
- **Role:** both. The drawing is the concrete anchor and also what the student keeps
  using.
- **Simple:** passes. Two axes, one origin, and vocabulary the student already has.
- **Certain:** passes. Every point has exactly one address and every address one point.
- **Generalizable:** passes. It reuses Pre-K positional language (`over and up`) rather
  than introducing new vocabulary — a direct concrete-to-abstract call-back, not a new
  invention at Grade 5.
- **Longitudinal:** called back and re-expressed at each consumer. Located points become
  inputs to new operations (G6 negative numbers and quadrants, G8 slope, G8
  transformations and dilation, G10 distance and midpoint); rule-generated points are
  located the same way (G9 lines and parabolas, G11 exponentials and polynomials); and at
  G12 the *structure* generalizes — origin plus reference direction locates a point —
  reused as the frame for polar coordinates, with G11 standard position as the explicit
  bridge. Doc ruled the G12 case a valid call-back: it generalizes the underlying
  structure rather than the literal procedure, which is not a contradiction.
- **Graph:** `g5.coord.plot_point` (14 direct uses / 179 downstream).

### Transformations, congruence & similarity (Grade 8–10)

*Chain: rigid motions (G8) → congruence via transformations (G8) → dilation and
similarity (G8) → formal congruence and similarity criteria (G10) → CPCTC (G10).*

#### Congruence defined by rigid motions  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 8 — the transformation-first definition, standard since the
  Common Core; two figures are congruent when one maps onto the other by translation,
  reflection, and rotation.
- **Used for:** defining congruence and similarity.
- **Role:** terminal.
- **Simple:** passes. One definition covering every figure, rather than a criterion per
  shape.
- **Certain:** passes.
- **Generalizable:** passes. The same definition handles similarity by adding dilation,
  which makes similarity congruence-with-scaling rather than a separate topic — and
  scale factor then explains why area scales by k² and volume by k³, since a dilation
  scales each dimension.
- **Longitudinal:** the older alternative — congruence as "same shape, same size," with
  SSS/SAS/ASA arriving at Grade 10 as unexplained criteria — leaves the criteria
  unmotivated. Defined by rigid motions, the criteria become results: they are the
  minimum information determining a unique triangle up to rigid motion.
- **Graph:** `g8.geo.transformations` → `g8.geo.congruence` → `g8.geo.similarity` and
  `g8.geo.dilation` → `g10.geo.congruence_criteria`, `g10.geo.similarity_aa`.

#### "Same shape, same size" as the definition of congruence  ·  **FAILS — certain (provisional)**

- **Commonly taught:** Grade 4–8 — the traditional informal definition, still widespread.
- **Used for:** introducing congruence.
- **Role:** terminal, in courses that never replace it.
- **Simple:** passes.
- **Certain:** **fails.** "Same shape" is undefined — it is exactly the word *similar*
  means, so the phrase conflates the two ideas it is meant to separate, and students
  routinely call similar figures congruent as a result.
- **Generalizable:** fails. It supports no proof and no criterion. A student cannot use
  it to establish congruence in any particular case, which is what Grade 10 asks of them.
- **Longitudinal:** must be replaced rather than extended, so it fails retroactively.
- **Alternative:** congruence by rigid motions, above, which is available at Grade 8 and
  informally reachable earlier through physically sliding, flipping, and turning cut-out
  shapes — well within the concrete-to-abstract pipeline.
- **Graph:** no node; it competes with `g8.geo.congruence`.

#### Mnemonic-only congruence criteria (SSS, SAS, ASA, AAS, HL)  ·  **AMBIGUOUS (provisional)**

- **Commonly taught:** Grade 10 — universal as abbreviations; the question is whether the
  student knows why the list is what it is, and why SSA is not on it.
- **Used for:** establishing triangle congruence in proofs.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes as a list — but the notorious failure is students inventing SSA,
  which the list format invites, since nothing in it explains what makes a combination
  sufficient.
- **Generalizable:** the criteria generalize; the list does not explain itself. The
  underlying idea — which combinations of three measurements determine a triangle
  uniquely — is one idea, and it also explains the ambiguous case in the Law of Sines at
  Grade 11, which is SSA reappearing under another name.
- **Longitudinal:** the payoff is specific and late: a student who understood *why* SSA
  fails at Grade 10 meets the ambiguous case at Grade 11 as the same fact, not a new one.
- **The tension:** the same rule-versus-reason question again, in a fourth strand. Noted
  here rather than argued, since Doc will likely rule on the class rather than the
  instances.
- **Alternative:** derive the list by asking which three measurements pin a triangle down,
  with SSA as the worked counterexample.
- **Graph:** `g10.geo.congruence_criteria` → `g10.geo.cpctc`.

### Logic & proof (Grade 10)

*Chain: conditionals (G10) → converse/inverse/contrapositive (G10) → detachment and
syllogism (G10) → counterexamples (G10) → justifying a step (G10) → two-column proof
(G10) → paragraph and flow proof (G10) → hypothesis testing (G12 Statistics).*

Per `prerequisite-map.md` §5, this block is not merely a Grade 10 geometry topic:
`state a conditional` ranks tenth in traffic with 59 downstream skills, and Grade 12
hypothesis testing resolves back to it. It is the curriculum's clearest marker of formal
operational reasoning and, per the Vision, the point where reasoning the student has been
doing instinctively is brought to conscious awareness. Method choice here bears directly
on the framework's stated purpose rather than only on geometry.

#### Two-column proof  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 10 — the dominant US format; statements in the left column,
  reasons in the right.
- **Used for:** writing formal geometric proofs.
- **Role:** bridge, with an explicit hand-off named below.
- **Simple:** passes. Two columns and one rule: every statement gets a reason.
- **Certain:** passes. The format itself enforces the discipline — a statement with an
  empty reason cell is visibly incomplete, which is exactly the error beginners make.
- **Generalizable:** passes, on the reading that matters. What generalizes is not the
  table but the invariant it enforces: *every claim carries a justification*. That is what
  proof is, in any format and any field, and the two-column layout is the same structure
  with the justification made positionally unavoidable.
- **Longitudinal:** this is a genuine bridge with a real hand-off — the graph already
  names it, since `g10.logic.paragraph_flow_proof` follows two-column proof rather than
  competing with it. Mathematics past Grade 10 is written in paragraphs, so a student who
  never makes that transition has learned a format rather than an argument. But the
  transition is a change of presentation, not of structure, so nothing is unlearned.
- **Graph:** `g10.logic.two_column_proof` → `g10.logic.paragraph_flow_proof`; rests on
  `g10.logic.justify_step` and `g10.logic.conditional_statements` (59 downstream).

#### Two-column proof taught as the terminal form  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 10 — the common failure mode of the method above: the course
  ends without the hand-off, and two-column is the only proof the student has ever
  written.
- **Used for:** the same task, stopped one step early.
- **Role:** terminal — which is the defect.
- **Simple:** passes.
- **Certain:** passes.
- **Generalizable:** **fails.** No mathematics after Grade 10 is written in two columns.
  A student whose only proof form is the table has a format tied to one course, and reads
  the paragraph proofs in every later text as something other than what they have done.
  The rigid format also makes proofs that are genuinely non-linear — proof by cases, proof
  by contradiction — awkward or impossible to express.
- **Longitudinal:** this is a clean illustration of Longitudinal Alignment's structure:
  the same method passes as a bridge and fails as a terminal form, and the difference is
  entirely whether the hand-off happens. It is the strongest argument in the catalog for
  the "require an explicit hand-off" option in `DECISIONS.md` #15 — here the hand-off is
  not a nicety, it is what separates a pass from a fail.
- **Alternative:** two-column as the introduction, with paragraph proof as the named
  destination — which is how the graph is already authored.
- **Graph:** `g10.logic.two_column_proof`, when `g10.logic.paragraph_flow_proof` never
  follows.

#### The contrapositive taught alongside converse and inverse  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 10 — standard; all three variants introduced together.
- **Used for:** understanding what does and does not follow from a conditional.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes.
- **Generalizable:** passes, and it is the highest-value hour in the geometry course.
  That the contrapositive is equivalent and the converse is not is the single most
  transferable fact in secondary mathematics — it is why proof by contradiction works, why
  "necessary" and "sufficient" differ, and why Grade 12 hypothesis testing can reject a
  null hypothesis but never accept one.
- **Longitudinal:** `prerequisite-map.md` §5 already flags this block as possibly
  misplaced by curricular convention rather than by developmental necessity — if formal
  proof is the framework's conscious-awareness milestone from the Vision rather than a
  geometry topic, this is the content that makes it so. That question is Doc's; the method
  itself is not in doubt.
- **Graph:** `g10.logic.converse_inverse_contrapositive`,
  `g10.logic.inductive_vs_deductive`, `g10.logic.counterexample`.

---

## Part 3: Trigonometry → Precalculus → Calculus

### Right-triangle trigonometry (Grade 10)

*Chain: similar triangles (G8–G10) → trig ratios as side ratios (G10) → solving for a
side and an angle (G10) → the unit circle (G11).*

#### Trig ratios as constants determined by the angle  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 10 — the similarity-based derivation is standard in better
  treatments; in practice the ratios are often presented as definitions to accept.
- **Used for:** defining sine, cosine, and tangent.
- **Role:** terminal.
- **Simple:** passes. Three ratios of two sides each.
- **Certain:** passes.
- **Generalizable:** passes, and the derivation is what makes it so. All right triangles
  with a given acute angle are similar, so the ratio of any two sides depends on the angle
  alone — which is why the ratio is a *function* of the angle, and why a table or a
  calculator can hold it. That is the whole conceptual content of the topic, and it is one
  sentence built entirely on `g10.geo.similarity_aa`, which the student already has.
- **Longitudinal:** stated this way, the unit circle at Grade 11 is a re-expression rather
  than a redefinition — set the hypotenuse to 1 and the ratios *become* the coordinates.
  Stated as three definitions to memorize, the unit circle looks like a second, unrelated
  definition of the same words, and students routinely treat it as one.
- **Graph:** `g10.trig.define_ratios` → `g10.trig.side_from_ratio`,
  `g10.trig.angle_from_inverse` → `g11.trig.unit_circle_definition`.

#### SOHCAHTOA  ·  **AMBIGUOUS (provisional)**

- **Commonly taught:** Grade 10 — universal mnemonic for the three ratios.
- **Used for:** recalling which ratio is which.
- **Role:** terminal in practice.
- **Simple:** passes.
- **Certain:** passes — it encodes the definitions correctly, which distinguishes it from
  most mnemonics in this catalog. It is not false and it does not collide with a
  neighbouring rule.
- **Generalizable:** it names the three ratios and nothing else. It says nothing about why
  the ratio depends only on the angle, and it stops at the right triangle — there is no
  SOHCAHTOA for an obtuse angle, which is exactly where Grade 11 goes.
- **Longitudinal:** the honest reading is that this is a *labelling* aid for a method that
  passes on its own, not a substitute method — closer to "Does McDonald's Sell
  Cheeseburgers" for long division than to FOIL. A student who understands the similarity
  argument and also remembers the acronym has lost nothing. A student who has only the
  acronym has the same problem as a student with only the log rules.
- **The tension:** whether a mnemonic attached to a passing method is in scope for the
  filter at all. If it is, the rule-versus-reason class covers it; if the filter evaluates
  methods rather than aids, SOHCAHTOA is simply not the kind of thing it judges. This is
  the cleanest instance of that boundary question in the catalog, which is why it is
  flagged here rather than folded into the class.
- **Alternative:** none as such; the similarity derivation is the method, with or without
  the acronym.
- **Graph:** no node; it attaches to `g10.trig.define_ratios`.

### The unit circle & identities (Grade 11)

*Chain: radians and standard position (G11) → unit circle definition (G11) → special
angles and reference angles (G11) → graphs (G11) → identities (G11) → general solutions
and inverse functions (G12).*

#### The unit circle derived from special right triangles  ·  **PASSES (provisional)**

*Rests on Doc's ruling at `DECISIONS.md` #2, which kept special right triangles precisely
for this downstream payoff.*

- **Commonly taught:** Grade 11 — the derivation is standard in better courses; the
  memorized chart is more common.
- **Used for:** exact values at the special angles, and the definition of the trig
  functions beyond acute angles.
- **Role:** terminal.
- **Simple:** passes. One circle, one radius, coordinates read off.
- **Certain:** passes.
- **Generalizable:** passes. Setting the hypotenuse to 1 turns the Grade 10 ratios into
  coordinates, which extends the definitions to any angle — obtuse, reflex, negative, or
  beyond one revolution — without changing them. That is what right-triangle trigonometry
  cannot do and what everything after Grade 11 requires.
- **Longitudinal:** Doc's ruling on special right triangles named exactly this: grounding
  the unit circle in a familiar concrete case is a real instructional advantage, and the
  45-45-90 and 30-60-90 triangles are the Pythagorean theorem specialized rather than an
  unrelated memorized fact. The chain is Pythagorean theorem → special right triangles →
  unit circle exact values, with nothing unlearned at any step.
- **Graph:** `g11.trig.unit_circle_definition` → `g11.trig.evaluate_special_angles`,
  `g11.trig.reference_angles`.

#### The memorized unit-circle chart  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 11 — sixteen angles and their coordinates, memorized as a
  table; near-universal as a test-preparation practice.
- **Used for:** producing exact values quickly.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes while remembered, and it is a large amount to remember with no
  internal structure to recover it from.
- **Generalizable:** **fails.** Sixteen memorized pairs cover sixteen angles. The chart
  says nothing about any other angle, nothing about why the values are what they are, and
  nothing that transfers — whereas the two special triangles plus reference angles produce
  every one of the sixteen and extend to angles the chart does not list.
- **Longitudinal:** a dead end that displaces a live chain. It also breaks the specific
  payoff Doc's `DECISIONS.md` #2 ruling was made to secure: special right triangles were
  kept *because* the unit circle would ground itself in them, and a memorized chart
  discards that link at the moment it was supposed to pay off.
- **Alternative:** the two special triangles plus reference angles and quadrant signs,
  which reconstruct the whole circle from two facts the student already has.
- **Graph:** no node; it competes with `g11.trig.evaluate_special_angles` and
  `g11.trig.reference_angles`.

#### "All Students Take Calculus" (ASTC)  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 11 — universal mnemonic for which functions are positive in
  which quadrant.
- **Used for:** determining the sign of a trig value by quadrant.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes as stated, but it is one more unmotivated four-item sequence in a
  year already dense with them, and it is regularly misremembered by rotation.
- **Generalizable:** **fails.** It covers sign only, and only for the three primary
  functions. It gives nothing for the reciprocal functions, nothing for the graphs,
  nothing for the identities, and nothing beyond Grade 11.
- **Longitudinal:** the fact it encodes is immediate from the definition the student has
  just been given: on the unit circle, cosine *is* the x-coordinate and sine *is* the
  y-coordinate, so the signs are the signs of the coordinates in that quadrant — which the
  student has known since Grade 6. The mnemonic replaces a one-step deduction from the
  current definition with a memorized list, at the exact moment the definition is being
  established.
- **Alternative:** read the signs off the coordinates, from
  `g11.trig.unit_circle_definition` and `g6.ns.negative_numbers` (10 / 155).
- **Graph:** no node; it competes with `g11.trig.reference_angles`.

#### Pythagorean identities derived from the unit circle  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 11 — standard, though frequently presented as three
  identities to memorize.
- **Used for:** simplifying and verifying trigonometric expressions.
- **Simple:** passes. One identity, with two corollaries obtained by dividing through.
- **Certain:** passes.
- **Generalizable:** passes. sin²θ + cos²θ = 1 *is* x² + y² = 1 for a point on the unit
  circle — the Pythagorean theorem, unchanged, in new notation. Dividing through by cos²θ
  or sin²θ gives the other two, so there is one fact and two derivations rather than three
  facts.
- **Role:** terminal.
- **Longitudinal:** this is the Grade 8 Pythagorean theorem doing work three grades later
  without modification, which is the pattern Longitudinal Alignment is built to reward.
  Memorized as three separate identities it is three more items in the Grade 11 pile;
  derived, it is one item the student already had.
- **Graph:** `g11.trig.pythag_identities`; rests on `g8.geo.pythagorean_theorem`
  (6 / 26) and `g11.trig.unit_circle_definition`.

### Limits & derivatives (Grade 12)

*Chain: slope and rate of change (G8) → average versus instantaneous rate (G12) → the
limit definition of the derivative (G12) → the differentiation rules (G12).*

#### The derivative introduced as the limit of a difference quotient  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 12 — standard in AP Calculus and every serious treatment.
- **Used for:** defining the derivative.
- **Role:** both — the definition, and the tool for the handful of derivatives computed
  from it directly.
- **Simple:** passes as a definition. It is one quotient and one limit.
- **Certain:** passes.
- **Generalizable:** passes. Every differentiation rule is a theorem about this one
  definition, so the rules are consequences rather than a second list to learn — and the
  definition is what makes the derivative mean something when the function is given by a
  table or a graph rather than a formula.
- **Longitudinal:** `non-negotiable-skills.md` Track 3 identifies
  `derivative_definition` as the single node every downstream calculus skill passes
  through, and `prerequisite-map.md` traces it back to Grade 8 slope. The whole of
  calculus is Grade 8 rate of change with the interval taken to zero — which is why the
  Grade 8 method choice matters at Grade 12, and why "rise over run" taught as a rate
  rather than a mnemonic pays here.
- **Graph:** `g12p.lim.avg_vs_inst_rate` → `g12p.lim.derivative_definition` →
  `g12c.der.from_definition`; rests on `g8.lin.slope_from_two_points` (7 / 45).

#### The differentiation rules taught before the definition  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 12 — common in courses under time pressure and in
  non-AP treatments: the power, product, quotient, and chain rules presented as
  procedures, with the limit definition mentioned and moved past.
- **Used for:** computing derivatives quickly.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes.
- **Generalizable:** **fails** in the same shape as the exponent-rule and log-rule cases,
  but with a sharper consequence. A student who has the rules without the definition can
  differentiate a formula and cannot say what a derivative *is* — so they cannot
  differentiate a function given as a table, cannot interpret the result in context, and
  cannot set up a related-rates or optimization problem, which is where the rules are
  supposed to be going.
- **Longitudinal:** fails retroactively at Grade 12, which is late enough that there is no
  later grade to repair it. It is also the exact inversion Doc already ruled against at
  `DECISIONS.md` #3 for the quadratic formula: the general result taught before the method
  it is the general result *of*, turning a derived fact into an artifact to memorize.
- **Alternative:** the limit definition first, with the power rule derived from it and the
  remaining rules stated as theorems about it — the same ordering Doc enforced for
  completing the square and the quadratic formula.
- **Graph:** the ordering is already correct in the graph —
  `g12c.der.from_definition` precedes `g12c.der.power_rule`,
  `g12c.der.product_quotient`, and `g12c.der.chain_rule`.

#### Related rates and optimization taught as problem templates  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 12 — the ladder problem, the cone problem, the fence problem,
  each with a memorized setup.
- **Used for:** applied derivative problems.
- **Role:** terminal.
- **Simple:** passes per template — and the template count is the problem, since there is
  one per problem type.
- **Certain:** passes on problems matching a template, fails on any that does not, with no
  way for the student to tell which they are looking at.
- **Generalizable:** **fails.** It is the key-word strategy from Grade 2, wearing a cap
  and gown: pattern-match the surface features of a word problem to a remembered procedure
  rather than model the situation. It degrades exactly as problems get less standard,
  which is the same failure curve.
- **Longitudinal:** these problems are where the framework's stated purpose actually
  lands — *math for strongly supported reasoning*, scrutinizing a situation and making a
  quantitative decision. Taught as templates they are the opposite: reasoning replaced by
  recognition, at the last point in K–12 where it could have been exercised.
- **Alternative:** model the situation — name the quantities, write the relationship
  between them, differentiate the relationship — which is one method for every problem and
  is the same modelling move the tape diagram introduced at Grade 6.
- **Graph:** `g12c.der.related_rates`, `g12c.der.optimization`.

### Integrals (Grade 12)

*Chain: area as multiplication (G3) → finite series (G11) → Riemann sums (G12) →
the definite integral (G12); and division as inverse (G3) → antiderivatives (G12). The
two meet at the Fundamental Theorem.*

#### The integral introduced as a limit of Riemann sums  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 12 — standard.
- **Used for:** defining the definite integral.
- **Role:** both.
- **Simple:** passes as a definition.
- **Certain:** passes.
- **Generalizable:** passes. Defined as a limit of sums, the integral means the same thing
  for area, distance, volume, work, and probability density — the applications are one
  idea, not a list. Defined as "the opposite of a derivative," it means nothing until the
  Fundamental Theorem arrives and cannot be applied to anything that is not a formula.
- **Longitudinal:** this is the Grade 3 area-as-multiplication chain arriving at its
  destination — a Riemann sum is rectangles of width × height, summed, which is what area
  has meant since Grade 3, and `non-negotiable-skills.md` Track 3 traces exactly that
  path. Nine grades of the same idea, unmodified.
- **Graph:** `g12c.int.riemann_sum` → `g12c.int.ftc`; rests on
  `g3.area.area_as_multiplication` (6 / 128) and `g11.seq.infinite_geometric`.

#### The antiderivative as the undo of the derivative  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 12 — universal.
- **Used for:** finding antiderivatives.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes.
- **Generalizable:** passes. It is the final stage of the division-as-inverse chain —
  `skills.csv` records it as "undo generalized to operators," the last call-back in the
  widest chain in the graph, running from Grade 3 arrays to Grade 12 without a break.
- **Longitudinal:** the constant of integration is the one place this needs care: it is
  not a decoration but the consequence of undoing an operation that lost information,
  which is the same reason squaring both sides can introduce extraneous solutions at
  Grade 11. Taught that way it is one more instance of a structure the student has;
  taught as "+ C, don't forget," it is a mark-scheme rule.
- **Graph:** `g12c.int.antiderivative` → `g12c.int.ftc`; rests on
  `g3.mult.division_as_inverse` (14 / 230).

#### u-substitution taught as pattern recognition  ·  **AMBIGUOUS (provisional)**

- **Commonly taught:** Grade 12 — "look for a function and its derivative," with a
  catalogue of recognizable forms.
- **Used for:** integrating composite functions.
- **Role:** terminal.
- **Simple:** passes once the pattern is seen; the seeing is the hard part and is not
  itself a procedure.
- **Certain:** **fails as a general method** — there is no algorithm that decides what to
  substitute, and a student can spend a long time on a substitution that leads nowhere.
  Integration is genuinely not algorithmic in the way differentiation is.
- **Generalizable:** passes as far as it goes. It is the chain rule reversed, and stating
  it that way is what lets the student *predict* which substitutions might work rather
  than recognize which ones have worked before.
- **The tension:** this is the catalog's one case where the certainty criterion may be
  asking for something the mathematics does not have. No method for integration is certain
  in the sense long division is; the search is irreducible. So either the criterion has a
  scope limit at genuinely non-algorithmic content, or a large and legitimate part of
  Grade 12 fails it. Doc's call — and unlike the rule-versus-reason class, this one is not
  about how a method is taught but about what the criterion can demand.
- **Alternative:** state it as the chain rule reversed rather than as a pattern
  catalogue — which does not make it certain, but makes the search informed.
- **Graph:** `g12c.int.antiderivative`; rests on `g12c.der.chain_rule`.

---

## Part 4: Statistics & Probability

*Per `non-negotiable-skills.md` Track 4, this track has a shape the others do not:
thin-rooted and late-blooming, almost entirely Grade 12 content resting on a handful of
Grade 2, 6, and 7 seeds — a **delayed failure** pattern, where a weak link produces no
visible symptom for years and then collapses all at once. That raises the stakes on the
early method choices below out of proportion to their grade level.*

### Data display & measures of center (Grade 2–6)

*Chain: picture and bar graphs (G2) → statistical variability and distributions (G6) →
mean (G6) → shape, center, and spread (G12) → the normal model (G12).*

#### The mean computed as fair-sharing, then as a balance point  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 6 — the levelling or fair-share model is standard in Eureka
  and the *Progressions*; the balance-point reading is less common and arrives later.
- **Used for:** defining and computing the mean.
- **Role:** both.
- **Simple:** passes. Total shared equally.
- **Certain:** passes.
- **Generalizable:** passes. Fair-sharing *is* division, so the mean is a call-back to
  `g3.mult.division_as_inverse` rather than a new formula — `non-negotiable-skills.md`
  confirms it as the third instance of that call-back, after Tracks 1 and 3. The
  balance-point reading is what makes standard deviation and the sampling distribution
  legible at Grade 12: deviations from the mean sum to zero because the mean is where the
  distribution balances.
- **Longitudinal:** taught as "add them up and divide," the mean is a recipe, and Grade 12
  standard deviation arrives as an unrelated and much worse recipe. Taught as a balance
  point, standard deviation is the natural next question — how far from the balance point,
  typically? — and the Grade 12 formula answers a question the student already has.
- **Graph:** `g6.stat.mean` → `g12s.desc.mean_sd` → `g12s.norm.z_scores`.

#### Mean, median, and mode taught as a set of three to compute  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 6–8 — near-universal; the three are introduced together as
  "measures of center," each with its procedure, and exercises ask for all three.
- **Used for:** summarizing a data set.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes as computation.
- **Generalizable:** **fails**, because computing all three answers no question. The only
  reason to have three measures is that they respond differently to skew and outliers —
  which is *why* median income is reported and mean income is not, and which is the entire
  point. A student who can compute all three and cannot say which to use has the
  procedures and none of the judgment.
- **Longitudinal:** this is where the framework's stated purpose bears most directly.
  *Math for strongly supported reasoning* means "a general skill set for scrutinizing
  situations and making quantitative decisions," and choosing a summary statistic
  appropriate to a distribution's shape is one of the few places K–12 asks exactly that.
  Grade 12 shape-center-spread assumes the judgment was built; delivered as three
  procedures, it was not.
- **Alternative:** introduce the three against distributions where they disagree, so the
  question is always *which one and why* rather than *compute all three*.
- **Graph:** `g6.stat.mean`; `g12s.desc.shape_center_spread`.

### Probability models & sampling (Grade 7–12)

*Chain: probability models (G7) → sampling and inference from samples (G7) → sampling
methods and bias (G12) → the sampling distribution and the Central Limit Theorem (G12).*

#### Probability from experiments before formulas  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 7 — standard in the *Progressions* and in Eureka: estimate a
  probability from repeated trials, then compare with the theoretical model.
- **Used for:** introducing probability.
- **Role:** bridge.
- **Simple:** passes.
- **Certain:** passes as a method, while producing estimates that vary — which is the
  content, not a defect.
- **Generalizable:** passes, and it is the only route that reaches Grade 12. Watching
  experimental proportions converge on the theoretical value as trials increase *is* the
  Law of Large Numbers, and it is the intuition the sampling distribution and the Central
  Limit Theorem rest on entirely.
- **Longitudinal:** the delayed-failure shape makes this the highest-leverage choice in
  Track 4. A student who met probability only as counting favourable outcomes over total
  outcomes arrives at Grade 12 with no reason to expect a sample statistic to behave
  predictably, and inference becomes formula-following at the exact moment it should
  become reasoning.
- **Graph:** `g7.prob.probability_models` → `g12s.samp.sampling_distribution`.

#### Sampling taught without bias as the organizing idea  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 7–12 — sampling methods presented as a vocabulary list to
  identify (simple random, stratified, cluster, convenience, systematic).
- **Used for:** naming sampling designs.
- **Role:** terminal.
- **Simple:** passes as vocabulary.
- **Certain:** passes as identification.
- **Generalizable:** **fails.** Naming a design is not the skill; recognizing what a
  design does to the conclusion is. A student who can label a sample "convenience" and
  cannot say which way its bias points, or that a biased sample cannot be rescued by
  making it larger, has learned terminology instead of the reasoning it was meant to
  carry.
- **Longitudinal:** this is the single most transferable content in the statistics track
  and the most likely to be used in adult life — every poll, study, and claim from data
  the student meets afterward turns on it. Delivered as vocabulary it transfers nowhere.
- **Alternative:** organize the whole topic around what could make this sample
  unrepresentative and which way that would push the answer, with the design names
  attached to worked cases rather than defined in advance.
- **Graph:** `g12s.samp.methods_bias` → `g12s.samp.sampling_distribution`.

### Inference & regression (Grade 12)

*Chain: conditionals and logic (G10) → hypothesis test logic (G12); linear equations
(G8–G9) → least-squares regression (G12).*

#### Hypothesis testing rooted in the contrapositive  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 12 — the logical structure is standard in good AP Statistics
  teaching; the calculator procedure below is what happens more often.
- **Used for:** stating hypotheses and interpreting a p-value.
- **Role:** terminal.
- **Simple:** passes. Assume the null, ask how surprising the data would be, reject if
  surprising enough.
- **Certain:** passes as a procedure.
- **Generalizable:** passes. It is proof by contradiction with a probability attached, and
  the asymmetry students find hardest — why one can reject a null hypothesis but never
  accept it — is exactly the converse-versus-contrapositive distinction from Grade 10.
- **Longitudinal:** `prerequisite-map.md` §5 already traced this edge:
  `hypothesis_test_logic` resolves back to `g10.logic.conditional_statements`, which is
  why §5 raised the question of whether the Grade 10 logic block is a geometry topic at
  all. Taught as the same reasoning in a new setting, Grade 12 inference is a re-expression
  of Grade 10. Taught as its own machinery, it is the hardest topic in the course.
- **Graph:** `g12s.inf.hypothesis_test_logic` → `g12s.inf.t_test`,
  `g12s.inf.confidence_interval`; rests on `g10.logic.conditional_statements`
  (59 downstream).

#### Inference as a calculator procedure  ·  **FAILS — generalizable (provisional)**

- **Commonly taught:** Grade 12 — enter the data, choose the test from a menu, read the
  p-value, compare with 0.05, write the canned conclusion sentence.
- **Used for:** producing test results.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes at producing a number, and produces one just as readily when the
  test's conditions are violated and the number is meaningless.
- **Generalizable:** **fails.** It transfers to a different calculator and nowhere else.
  The student cannot say what the p-value is the probability *of* — the standard
  misreading, that it is the probability the null hypothesis is true, survives this
  treatment intact — cannot check whether the test applies, and cannot interpret a result
  outside the template sentence.
- **Longitudinal:** the terminal failure of the whole track. Track 4's delayed-failure
  shape means everything upstream was building toward this, and a procedure here converts
  six years of groundwork into button-pressing. It is also the sharpest violation of the
  framework's stance in the entire catalog: *reason-based concluding* is the stated
  standard, and this is conclusion-generation with the reasoning removed.
- **Alternative:** the logical structure above, with the calculator used for arithmetic
  after the reasoning is stated — the same relationship the curriculum already assumes
  between long division and a calculator.
- **Graph:** no node; it competes with `g12s.inf.hypothesis_test_logic`.

#### Correlation taught alongside residuals and the limits of extrapolation  ·  **PASSES (provisional)**

- **Commonly taught:** Grade 12 — r and r² are universal; residual plots and extrapolation
  limits are frequently compressed or skipped.
- **Used for:** fitting and evaluating a linear model.
- **Role:** terminal.
- **Simple:** passes.
- **Certain:** passes.
- **Generalizable:** passes, and the three belong together because r alone is misleading
  without them — a high r² on a curved relationship is exactly the case a residual plot
  catches and the correlation coefficient does not.
- **Longitudinal:** the graph already carries all four nodes, which is the curriculum
  taking the position that evaluating a model is part of fitting one. That is the same
  reason-based-concluding stance as the hypothesis-testing entry: the skill worth having
  is knowing when the line does not describe the data.
- **Graph:** `g12s.reg.least_squares_line` → `g12s.reg.correlation`,
  `g12s.reg.residuals`, `g12s.reg.extrapolation`; rests on the Grade 8–9 linear spine.

---

## Sources

What counts as "commonly used" is grounded rather than recalled. No source's verdict is
imported — only its account of what is actually taught. Each method is run through this
framework's filter independently.

- **Common Core *Progressions* documents** (Institute for Mathematics & Education) — the
  authoritative statement of which methods the standards name, and at which grade.
- **Named programs**, for what is actually in classrooms: Eureka Math / EngageNY,
  Everyday Mathematics, Singapore (Math in Focus, bar model), Saxon, CPM, Math
  Expressions, Bridges, Illustrative Mathematics, Big Ideas.
- ***Nix the Tricks*** (Tina Cardone, freely distributed) — a published catalog of the
  same genre: named tricks, why they fail, what replaces them. The highest-yield single
  source for candidates on the FAILS side. **Its stance is not this framework's.** It is
  reform-leaning and more suspicious of standard algorithms than `framework.md` is —
  `framework.md` names long division as its positive example, which that literature
  often does not. Treated as a source of *candidates*, never of verdicts.

---

## Changelog

- **2026-07-27** — Created. Scaffold, verdict vocabulary, entry format, and the four-part
  structure, per Doc's request to survey the methods commonly used to teach each Pre-K–12
  topic and select from that list rather than bringing methods one at a time. Vocabulary
  inherited from `prerequisite-map.md` §5 rather than invented. The two methods already
  ruled under the per-skill pass — division as the inverse of multiplication (Grade 3)
  and plotting a point on the coordinate plane (Grade 5) — migrated in as RESOLVED
  entries, giving the file worked precedent for the ruled form rather than opening with
  nothing but unratified assessments.
- **2026-07-27** — Survey complete. 87 methods across all four tracks: 39 PASSES,
  30 FAILS, 13 AMBIGUOUS, 5 already RESOLVED. Added **The list** — the scannable
  selection index Doc picks from, with full reasoning held in the body below it. All four
  of Doc's worked examples are written up (FOIL and synthetic division failing
  generalizability, partial quotients failing simplicity and certainty, the box method
  flagged, long multiplication and long division passing together on the
  inverse-reinforcement argument). Every cited skill ID verified against `skills.csv`;
  the single unresolved reference is the deliberately cut synthetic-division node.
- **2026-07-27** — Three questions surfaced that the filter had not previously had to
  answer, all left open rather than settled here. **(1) Bridges versus terminal
  algorithms** — raised as `DECISIONS.md` #15, gating twelve AMBIGUOUS entries; two-column
  proof is its sharpest case, passing as a bridge and failing as a terminal form with the
  hand-off as the only difference. **(2) Rule versus reason** — whether a correct,
  certain, generalizable procedure still fails when routinely taught without its
  derivation. It appeared independently in four strands (decimal-place counting, exponent
  and log rules, area and volume formulas, congruence criteria), which suggests one ruling
  covering the class rather than four. **(3) The limits of the certainty criterion** —
  u-substitution is genuinely non-algorithmic, so either certainty has a scope limit at
  such content or a legitimate part of Grade 12 fails it.
