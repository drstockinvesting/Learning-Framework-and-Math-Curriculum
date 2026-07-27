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

## Part 1: Arithmetic → Algebra

*The trunk. Nearly every other track roots back into it, so a method choice here
propagates further than anywhere else in the curriculum.*

### Counting & number sense (Pre-K–Grade 2)

_(not yet surveyed)_

### Addition & subtraction (Kindergarten–Grade 4)

_(not yet surveyed)_

### Multiplication (Grade 2–4)

_(not yet surveyed)_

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

### Fractions (Grade 3–6)

_(not yet surveyed)_

### Decimals & percent (Grade 4–7)

_(not yet surveyed)_

### Ratio & proportion (Grade 6–7)

_(not yet surveyed)_

### Negative numbers & the number system (Grade 6–7)

_(not yet surveyed)_

### Expressions, equations & functions (Grade 6–9)

_(not yet surveyed)_

### Exponents, radicals & logarithms (Grade 8–11)

_(not yet surveyed)_

### Polynomials, factoring & quadratics (Grade 9–11)

_(not yet surveyed)_

---

## Part 2: Geometry

### Shape, spatial sense & measurement (Pre-K–Grade 4)

_(not yet surveyed)_

### Area, perimeter & volume (Grade 3–10)

_(not yet surveyed)_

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

_(not yet surveyed)_

### Logic & proof (Grade 10)

_(not yet surveyed)_

---

## Part 3: Trigonometry → Precalculus → Calculus

### Right-triangle trigonometry (Grade 10)

_(not yet surveyed)_

### The unit circle & identities (Grade 11)

_(not yet surveyed)_

### Limits & derivatives (Grade 12)

_(not yet surveyed)_

### Integrals (Grade 12)

_(not yet surveyed)_

---

## Part 4: Statistics & Probability

### Data display & measures of center (Grade 2–6)

_(not yet surveyed)_

### Probability models & sampling (Grade 7–12)

_(not yet surveyed)_

### Inference & regression (Grade 12)

_(not yet surveyed)_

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
