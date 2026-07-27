# Essential Mathematical Skills: A Streamlined Curriculum

## Development layer — specific to mathematics

> **Scope.** This document holds the mathematics-specific curriculum: the linear
> progression from Pre-K through Grade 12, and the scope-and-sequence decisions that
> govern it. The general developmental logic and design philosophy that justify these
> decisions live in `framework.md` and are not repeated here.
>
> **Companion documents:**
> - `framework.md` — premise layer; developmental logic and design philosophy, general to any subject
> - `prerequisite-map.md` — generated atomic skill dependency graph, chains, and traffic analysis
> - `skills.csv` — source of truth for the dependency graph; edit this, then re-run `build.py`
> - `teaching-methods.md` — the surveyed inventory of teaching methods, assessed against
>   the filter as refined by § Method Selection below
> - `ROADMAP.md` — settled vs. open, changelog, decision log
>
> **Revision rate:** High. This is the development layer and is expected to grow and be
> revised often.
>
> **Provenance of this file:** the Linear Progression below is moved verbatim from the
> original `math-curriculum-framework.md`. Nothing has been reworded, resequenced, or
> filtered.

---

## Purpose, as it applies to mathematics

Mathematics is the subject in focus and the curriculum being developed. Per the Vision
in `framework.md`, the underlying developmental logic applies broadly, but everything in
this document is a decision about mathematics specifically.

**Purpose:** To provide a clean, simple, reasonable, and effective approach to math
education that just keeps working and producing — mapping the developmental progression
of mathematical reasoning from birth through K-12 (with acknowledgment that frontal lobe
development continues to age 25) in order to identify what is *essential* to teach, in
what order, and why — stripping away the proprietary bloat, spin, and inefficiency of
commercial curriculum programs.

*(Purpose statement moved verbatim from the original document, where it sat under the
Vision section. It is math-specific and therefore belongs here rather than in the
framework.)*

---

## Method Selection: Longitudinal Alignment

*Doc's ruling, 2026-07-27. Refines how the simple/certain/generalizable filter
(`framework.md` § Design Philosophy) applies specifically to teaching methods across this
curriculum's grade span. Math-specific, so recorded here rather than in `framework.md`.*

The filter is applied to a skill's full teaching *sequence*, not to a single grade's
method in isolation. A concept that recurs across grades — division as the inverse of
multiplication, for instance, recurring through square roots, exponent rules, logarithms,
inverse trig functions, and antiderivatives — is evaluated as a chain: does the method
taught at first introduction remain valid, never requiring the student to unlearn it, as
the same concept is called back and re-expressed at each later, more cognitively
demanding stage?

**Two constraints hold at once, and neither may be traded against the other:**

- **Developmentally appropriate at first introduction.** The initial method must be
  reachable at the learner's current stage — concrete before abstract, per the Pre-K-12
  pipeline in `framework.md`. Choosing the most general form before the cognitive
  machinery exists to support it is not a shortcut, it is premature.
- **Never at the expense of later generalizability.** The concrete method taught first
  must be a genuine instance of the same general structure that governs the concept at
  its most abstract form — not an unrelated trick that happens to produce the right
  answer. If the early method has to be discarded rather than built on once formal
  reasoning comes online, it fails the filter retroactively, at whichever grade it was
  introduced.

**The call-back.** As a learner's cognitive development supports a more robust method,
teaching returns to the concept and re-expresses it in that more general form — the same
idea, not a new one. This is what makes concrete-to-abstract a *pipeline* rather than a
sequence of disconnected topics.

**Superior methods are welcome, on the same terms.** When a "better" method emerges —
more efficient, more elegant, newly possible pedagogy — it must still clear both bars: it
passes simple/certain/generalizable on its own merits, *and* it holds up in practice at
the developmental stage where it would be introduced, not just in theory. A method that
is formally superior but developmentally premature is not yet the right method for that
grade.

**Teaching methods otherwise welcome innovation.** Nothing here mandates one fixed method
per concept for all time. What is fixed is the filter and developmental fit; how a given
grade's method satisfies both is open to revision as better approaches are found,
provided the change violates neither the filter nor the individual learner's development.

**Why this is worth stating explicitly:** the point is not any single grade's method — it
is that **longitudinal alignment of methods, across the full span a concept recurs in, is
what maximizes learning efficiency.** A concept taught right once and re-expressed rather
than re-taught from scratch at each later grade is the efficiency this curriculum exists
to capture.

**Where this gets applied.** This section holds the standard; `teaching-methods.md` holds
its application — the surveyed inventory of methods commonly used to teach each topic,
each assessed against the filter and against the two constraints above.

---

## Linear Progression: Pre-K Through 12th Grade

**Key:** cognitive stage shown parenthetically \= *minimum developmental requirement*, not guaranteed mastery age. S \= Sensorimotor, PO \= Preoperational, CO \= Concrete Operational, FO \= Formal Operational, PF \= Post-Formal (extension toward age 25). "→" within a line means concrete-to-abstract movement within the same skill.

### Pre-K

- **Number sense:** one-to-one correspondence (PO); rote counting 1–10 (PO); subitizing 1–4 objects without counting (PO); recognizing numerals 0–10 (PO)  
- **Comparison & classification:** more/less/same (PO); sorting by one attribute — color, shape, size (PO)  
- **Patterns:** recognizing and extending simple repeating patterns, e.g. AB, AAB (PO)  
- **Geometry & spatial sense:** naming basic shapes — circle, square, triangle (PO); positional language — up/down, in/out, over/under (PO)  
- **Measurement:** direct comparison — bigger/smaller, longer/shorter (PO)

### Kindergarten

- **Number sense:** counting to 20+ with 1:1 correspondence (PO); cardinality — stating total after counting a set (PO); writing numerals 0–20 (PO); comparing numbers — greater/less/equal (PO)  
- **Composing/decomposing numbers:** composing and decomposing numbers to 10 using objects, e.g. 5 \= 2 \+ 3 (PO)  
- **Early operations:** addition/subtraction within 10 using objects or fingers (PO)  
- **Geometry:** naming and describing 2D shapes; introducing 3D shapes — cube, sphere, cone (PO)  
- **Measurement:** comparing weight and length using nonstandard units (PO)

### Grade 1

- **Place value:** understanding tens and ones (CO)  
- **Addition & subtraction:** within 20, moving concrete objects → number line → mental strategies (CO)  
- **Measurement & data:** measuring length with nonstandard/standard units (CO); telling time to hour/half-hour (CO)  
- **Geometry:** composing 2D/3D shapes from smaller shapes (CO); partitioning shapes into halves/fourths (CO)

### Grade 2

- **Place value:** to 1000 (CO)  
- **Addition & subtraction:** within 100 with regrouping (CO); within 1000 (CO)  
- **Early multiplication foundations:** equal groups / repeated addition (CO); arrays (CO)  
- **Measurement:** standard units of length; money (CO)  
- **Data:** reading picture graphs and bar graphs (CO)

### Grade 3

- **Multiplication & division:** multiplication facts (CO); division as the inverse of multiplication (CO); understanding the multiplication–division relationship (CO)  
- **Fractions (introduction):** fractions as parts of a whole (CO); fractions located on a number line (CO)  
- **Area & perimeter:** area understood as an extension of multiplication (CO)  
- **Geometry:** categorizing shapes by shared attributes (CO)

### Grade 4

- **Multi-digit operations:** multi-digit multiplication (CO); multi-digit division (CO)  
- **Fractions:** equivalent fractions (CO); comparing fractions (CO); adding/subtracting fractions with like denominators (CO)  
- **Decimals (introduction):** decimal notation as an extension of fraction notation (CO)  
- **Geometry:** angle types and shape classification by angle/side properties (CO)  
- **Measurement:** unit conversion within a single system (CO)

### Grade 5

- **Fractions:** adding/subtracting with unlike denominators (CO); multiplying fractions (CO); dividing fractions by whole numbers and whole numbers by fractions (CO, approaching FO)  
- **Decimals:** all four operations with decimals (CO)  
- **Volume:** volume as multiplication across three dimensions (CO)  
- **Coordinate plane:** introduction to plotting points (CO)  
- **Order of operations:** introduced as a convention, not yet as abstract structure (CO)

### Grade 6

- **Ratios & proportional reasoning:** ratio concepts and unit rates (CO transitioning to FO)  
- **Number system:** dividing fractions by fractions (CO); negative numbers and integers (CO-to-FO transition)  
- **Expressions & equations (algebra introduced):** writing and evaluating expressions (FO, emerging); solving one-step equations (FO, emerging)  
- **Geometry & statistics:** area, surface area, volume of composite figures (CO); statistical variability — introducing distributions (CO-to-FO transition)

### Grade 7

- **Ratios & proportions:** proportional relationships and constant of proportionality (FO)  
- **Rational numbers:** all four operations with rational numbers, including negatives (FO)  
- **Expressions & equations:** multi-step equations (FO); inequalities (FO)  
- **Geometry:** scale drawings; angle relationships; circumference/area of circles (FO)  
- **Probability & statistics:** probability models; sampling and inference from samples (FO)

### Grade 8

- **Linear equations & functions:** solving linear equations (FO); function concept formalized (FO); slope and rate of change (FO)  
- **Systems of equations:** introduced, two-variable (FO)  
- **Geometry:** Pythagorean theorem (FO); transformations, congruence, similarity (FO)  
- **Number system:** irrational numbers (FO); exponents and scientific notation (FO)

### Grade 9 — Algebra I

- **Linear functions & equations:** full formalization, including graphing (FO)  
- **Systems of equations & inequalities:** algebraic and graphical solving (FO)  
- **Exponents & polynomials:** polynomial operations (FO); factoring (FO)  
- **Quadratic functions:** solving by factoring, quadratic formula, completing the square (FO)  
- **Function notation:** introduced formally (FO)

### Grade 10 — Geometry

- **Logic & proof:** deductive reasoning and formal geometric proof (FO — this is the clearest curricular marker of formal operational reasoning)  
- **Congruence & similarity:** formal treatment (FO)  
- **Triangles, polygons, circles:** properties and theorems (FO)  
- **Right triangle trigonometry:** introduced (FO)  
- **Coordinate geometry:** distance, midpoint, equations of shapes (FO)  
- **Area, volume, surface area:** of complex/composite solids (FO)

### Grade 11 — Algebra II

- **Polynomial functions:** higher-degree behavior and graphing (FO)  
- **Rational & radical functions:** operations and equations (FO)  
- **Exponential & logarithmic functions:** introduced as inverse operations (FO, high abstraction)  
- **Sequences & series:** arithmetic and geometric (FO)  
- **Trigonometric functions:** unit circle, graphing, identities (FO extending toward PF)

### Grade 12 — Branches by track (Precalculus / Calculus / Statistics)

- **Precalculus track:** advanced trigonometry, polar coordinates, conic sections (FO/PF); introduction to limits (PF)  
- **Calculus track (if applicable):** derivatives and integrals, rate-of-change reasoning at full abstraction (PF)  
- **Statistics track (if applicable):** inferential statistics, regression, distributions applied to real data (PF)

---

---

## Open Items

Open work for this layer is tracked in `ROADMAP.md` under
**Backlog → Curriculum & dependency graph**. It used to be duplicated here; the two lists
drifted apart, so this document now holds content only, per the roadmap's own stated rule.

As of 2026-07-25 the dependency graph in `skills.csv` is **complete**: every band from
Pre-K through Grade 12 is decomposed to atomic grain — 279 skills, 595 edges — with no
stubs remaining. Kindergarten, which the progression names below but which had no slot in
the graph's grade encoding until that pass, is now represented.
