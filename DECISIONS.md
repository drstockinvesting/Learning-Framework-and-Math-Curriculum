# Decisions Needed
### Companion file to `ROADMAP.md`, `prerequisite-map.md` §4b/§5, `framework.md`, and `math-curriculum.md`

This file holds **pending decisions only** — the subset of `ROADMAP.md`'s Backlog that are genuine judgment calls, expanded with the question, why it matters, the relevant facts, and the actual options and tradeoffs. `ROADMAP.md` tracks status; this file is where you decide.

**The rule:** once an item below is decided, (1) fill in its Decision/Date, (2) add a one-line entry to `ROADMAP.md`'s Decision Log, and (3) flip the matching `ROADMAP.md` Backlog row to Done. Leave the entry here rather than deleting it — decided items stay, marked **Decided**, so this file also works as an audit trail of *why*.

Not every open backlog row has an entry here. Rows that are pure authoring work with no judgment call (e.g., "assign onset points as further conventions are named") aren't decisions — there's nothing to weigh, just work to do when it comes up. What's below is everything that *is* a call.

---

## How to use this document

The standing instruction from `framework.md`/`ROADMAP.md` is that Claude does not apply the simple/certain/generalizable filter unilaterally — methods are brought one at a time, your call. The four entries in the next section are the methods already flagged by that pass through `prerequisite-map.md` §5. As the filter continues through the rest of the Linear Progression, new flagged methods get added here the same way — question, context, options — rather than left as a one-line flag buried in the generated map.

**Amended 2026-07-27.** The one-at-a-time intake changed at Doc's request: Claude now surveys the methods commonly used to teach each Pre-K–12 topic into `teaching-methods.md`, assembles the evidence, and Doc selects from that list. What changed is *who assembles the candidate list* — not who rules. Claude still does not apply the filter unilaterally, and every verdict in that file is marked `(provisional)` until Doc rules. Entries reach *this* file only by escalation: every AMBIGUOUS verdict, plus any FAILS whose removal carries a real cost worth weighing. A PASSES verdict does not get its own entry here — it is ratified in batch, one Decision Log line per strand, or this file would swamp its own stated purpose with sixty entries that have nothing to weigh.

---

## Method filter (simple / certain / generalizable)
*From `prerequisite-map.md` §5. These four already have the most fleshed-out tradeoffs of anything in this file.*

### 1. Synthetic division (Grade 11)

**Question:** Keep synthetic division in the progression, cut it, or demote it to optional?

**Why it matters:** It's currently an authored node with its own prerequisites and downstream edges (remainder/factor theorems).

**Context:** Flagged **FAILS generalizable**. It only works when the divisor is linear — the moment the divisor is quadratic, a separate procedure is needed. Polynomial long division covers every case, including this one, and is a direct structural extension of the Grade 4 numeric long division the framework already endorses. Same failure shape as the FOIL rejection already on record.

**Options:**
- **Cut it** — long division carries the full load already; removes a non-generalizable method entirely.
- **Keep it as optional/supplementary** — acknowledge it's a common shortcut students will encounter, but don't make it load-bearing.
- **Keep it as taught content** — against the filter's recommendation, if there's a reason (e.g., prevalence in standardized tests) that outweighs the generalizability failure.

**Decided: Cut.** Doc's ruling: simple and consistent, but the generalizability failure needed a check before ruling — specifically, whether it's a genuine dead end or has downstream uses the filter pass missed. Checked `skills.csv`: `g11.poly.synthetic_division` appears exactly once, as its own row, and no other row lists it in `prereqs`. Zero downstream connections, confirming the terminal-skill listing in `prerequisite-map.md` §4. Per Doc's own rule ("if no connections exist, cut it"), the node is removed. Long division carries the full load, unchanged.

**Decision:** Cut — removed from `skills.csv`; `prerequisite-map.md` regenerated (280→279 nodes, 596→595 edges, clean rebuild).
**Date:** 2026-07-26

---

### 2. Special right triangles (Grade 10)

**Question:** Keep special right triangles (45-45-90, 30-60-90) as a taught skill, or cut it in favor of general trig ratios?

**Why it matters:** Exact-value fluency on the unit circle (Grade 11) leans on it downstream.

**Context:** Flagged **AMBIGUOUS**. It's certain and simple, but it's a memorized special case — trig ratios generalize to all triangles and subsume it. Its real value is downstream, not in itself.

**Options:**
- **Keep it** — the downstream payoff (unit-circle exact values) is worth the one non-generalizable detour.
- **Cut it** — let trig ratios cover the case directly; re-derive exact values from trig ratios when Grade 11 needs them, no dedicated memorized-case node.

**Decided: Keep.** Doc's ruling: special right triangles are the Pythagorean theorem specialized — what makes them "special" is that PT's three-variable relationship collapses to two variables (or is bypassed entirely), not a separate unrelated method. Grounding trig ratios and the unit circle in something concrete and familiar (right triangles already known from PT) is a real instructional advantage, not just a memorized shortcut. Kept.

**Decision:** Keep.
**Date:** 2026-07-26

---

### 3. Quadratic formula ordering (Grade 9)

**Question:** Should the quadratic formula be taught only after completing the square, or can it stand independently?

**Why it matters:** This is a sequencing call, not an inclusion call — the method passes the filter outright.

**Context:** Flagged **PASSES**, with a note. The map shows the quadratic formula *depends on* completing the square, since the formula is that method's general result. Teaching the formula first inverts the actual dependency and turns it into an arbitrary artifact to memorize rather than a derived result.

**Options:**
- **Enforce the order** — completing the square first, formula presented as its generalization. Matches the graph's actual dependency.
- **No enforced order** — treat them as parallel/interchangeable tools, accept the formula being memorized rather than derived for students who reach it first.

**Decided: Enforce the order.** Doc's ruling, with a full pedagogical progression: quadratics have two seeds. Seed one — students first try to solve a quadratic (e.g. `x²+5x+6=0`) using only what they know from linear equations, and discover integer roots are findable by persistence but irrational/complex roots aren't — opening their minds to needing a new method. Seed two — factoring by GCF alone is limited (`2x²+10x+12` only reduces to `2(x²+5x+6)`); factoring by grouping is needed to reach `2(x+2)(x+3)`. With both seeds planted, the zero-product property turns factoring into a solving method that succeeds where guess-and-check failed. Non-factorable quadratics then motivate completing the square — slow and clunky, but general. Finally, having students complete the square on the *general* quadratic `ax²+bx+c=0` produces the quadratic formula themselves, as the payoff of the repetitive method rather than a memorized artifact. Confirms the graph is already correct: `g9.quad.quadratic_formula` depends on `g9.quad.complete_square` in `skills.csv` (row 171, noted "Derived FROM completing the square"). No change needed to the graph — the ordering was already encoded correctly; this decision documents *why*.

**Decision:** Enforce the order — completing the square before the quadratic formula, per the existing edge.
**Date:** 2026-07-26

---

### 4. Long division as a load-bearing node (Grade 4)

**Question:** Does the numeric long-division procedure actually transfer into polynomial long division, or is the edge between them an inference worth testing?

**Why it matters:** Long division is the framework's positive worked example (the anti-FOIL case). The map shows it as a prerequisite for polynomial long division (G11), which itself gates the remainder/factor theorems — so if the transfer claim is wrong, that's a real structural gap, not a cosmetic one.

**Context:** Flagged **AMBIGUOUS**. The dependency strengthens the framework's existing claim about long division *if* the transfer is real, but the map's author notes this specific inference — that students transfer the numeric procedure to the polynomial one rather than re-learning it fresh — hasn't been tested against classroom experience.

**Options:**
- **Confirm the edge as-is** — accept the transfer claim, no change to the graph.
- **Weaken/annotate the edge** — keep long division taught but mark the polynomial connection as an assumption pending evidence, not a settled dependency.
- **Investigate further** — before ruling, look for evidence (classroom experience, pedagogy literature) on whether the numeric-to-polynomial transfer actually happens.

**Decided: Confirm the edge as-is.** Doc's ruling: numeric long division and polynomial long division are the same algorithm applied to a different kind of dividend — not an analogy but an exact structural match — and the polynomial version is taught by direct reference back to the numeric procedure. The transfer isn't inferred, it's how the lesson is actually given. No change to the graph; the edge from `g4.div.multi_digit_division` into `g11.poly.long_division` stands as authored.

**Decision:** Confirm the edge as-is — no change.
**Date:** 2026-07-26

---

## Curriculum & dependency graph

### 5. Telling time (Grade 1)

**Question:** Does telling time to the hour and half-hour earn its place in the graph?

**Why it matters:** It's the last orphaned skill below Grade 6 — nothing downstream depends on it — and the honest test case for the necessity question, since every other orphaned elementary skill (unit conversion, perimeter, money) was found a genuine consumer in the 2026-07-25 pass and this one wasn't.

**Context:** The candidates considered for a downstream link (rates, unit rate) were ruled rationalizations rather than real dependencies. It stays terminal.

**Options:**
- **Keep it** — treat it as a legitimate life-skill inclusion the mathematical-reasoning graph can't see a dependency for, but that belongs anyway.
- **Cut it** — apply the necessity standard strictly: no downstream consumer means it doesn't belong in a graph whose stated purpose is stripping non-essential content.

**Decided: Keep.** Doc's ruling: telling time gives students context for the passage of time and for comparing durations — any word problem scenario involving time roots back to being able to tell time in the first place. That's a real necessity claim, just one the current dependency graph doesn't have a node to express: the progression has no authored "elapsed time" or time-based rate/word-problem skill for `tell_time` to gate. Kept as-is, still terminal in the graph for now — same status as the practical-life-skill option, not a rationalized edge. If a downstream time-based skill (e.g. elapsed time, or rate problems phrased in clock time) is authored later, it should take `g1.meas.tell_time` as a prerequisite; that's a future authoring item, not part of this ruling.

**Decision:** Keep — no graph change; remains terminal until a downstream time-based skill is authored.
**Date:** 2026-07-26

---

### 6. Scientific notation (Grade 8)

**Question:** Does scientific notation earn its place, given nothing in Grades 9-12 uses it?

**Why it matters:** It's authored because the progression names it, but the graph shows it as terminal.

**Context:** No entry in `prerequisite-map.md` links it forward into any Grade 9-12 skill.

**Options:**
- **Keep it** — standard scope-and-sequence content with real-world utility (measurement, science contexts) the math graph doesn't capture.
- **Cut it** — same necessity standard as telling time: no downstream consumer, doesn't belong.

**Decided: Keep.** Doc's ruling: scientific notation bridges properties of exponents to practical uses — reading calculator/science output — and connects to logarithms taught later in the 9-12 band. Checked the graph for that logarithm tie: `skills.csv` shows `g8.exp.scientific_notation` and the logarithm skills (`g11.explog.evaluate_log`, `log_properties`, etc.) share a common ancestor, `g8.exp.integer_exponent_rules`, but scientific notation is not itself in the logarithm chain — evaluating or solving logs doesn't require reading/writing a x 10^n notation first. The connection is real but conceptual (both are about orders of magnitude in the exponent), not a solving prerequisite, which is the same distinction the graph already draws elsewhere with `related_to` (e.g. midpoint/mean). Kept; no prerequisite edge added, since none would be honest. If the conceptual tie to logarithms is worth making visible in the map, that's a `related_to` entry to add as a follow-up, not part of this ruling.

**Decision:** Keep — no graph change; remains terminal, logarithm connection is conceptual rather than a prerequisite.
**Date:** 2026-07-26

---

### 7. "Letter as unknown" node below Grade 6

**Question:** Should a new node be authored for the concept of using a letter to represent an unknown, at some grade below 6?

**Why it matters:** *Write an algebraic expression* (Grade 6) currently has no earlier anchor for its actual conceptual move — using a symbol to stand in for an unknown quantity. This surfaced during the Grade 6 authoring pass and wasn't resolved even after Pre-K-5 was subsequently authored.

**Context:** No existing skill in Pre-K-5 captures this move; it appears to be introduced cold at Grade 6.

**Options:**
- **Author a new node** — name and place an earlier skill (e.g., using a blank/box/question-mark placeholder for an unknown, which some elementary progressions include before letters) and wire it as a prerequisite to *write an algebraic expression*.
- **Leave it as-is** — treat Grade 6 as the genuine, deliberate introduction point; no earlier anchor needed.

**Decided: Leave as-is.** Doc's ruling: Grade 6 is likely the genuine inception point for "letter as unknown" — no earlier anchor needed. `write an algebraic expression` stays as authored, without a new Pre-K-5 node.

**Decision:** Leave as-is — no new node.
**Date:** 2026-07-26

---

### 8. Piagetian stage-tag granularity

**Question:** Should stage tags be finer-grained than per-band (grade-level)?

**Why it matters:** Every skill currently inherits its band's stage tag from the progression. The readiness check (no skill may require a later stage than what it feeds) is only as sharp as those tags — a coarse tag could mask a real readiness violation or flag a false one.

**Context:** No specific violation is currently known; this is a question about whether the current resolution is adequate, not a response to a found problem.

**Options:**
- **Keep per-band** — matches how the source progression itself is organized; simpler to maintain, consistent with "boundaries are fuzzy by design" from the Premise layer.
- **Go finer (per-skill)** — more precise readiness checking, at the cost of tagging all 280 skills individually and re-running the backward-developmental-edge audit.

**Decided: Keep per-band.** Doc's ruling: no change to the tagging mechanism.

**Decision:** Keep per-band.
**Date:** 2026-07-26

---

### 9. Grade 10 logic block placement

**Question:** Should formal proof's placement in the progression (currently Grade 10, under Geometry) be revisited?

**Why it matters:** `State a conditional` ranks near the top of the direct-uses traffic table (10th, 59 downstream skills), and `hypothesis testing` (Grade 12 Statistics) resolves back to it. If that holds up, formal proof isn't a geometry topic that happens to sit in Grade 10 by curricular convention — it's structurally the framework's "conscious-awareness milestone" named in the Vision section (bringing innate reasoning to conscious awareness).

**Context:** This is a structural observation from `prerequisite-map.md` §5, not a flagged method failure — nothing here fails the simple/certain/generalizable filter. It's a question of whether the *placement* reflects what the graph shows about the skill's actual role.

**Options:**
- **Leave placement as-is** — Grade 10 Geometry is a reasonable home regardless of the graph's traffic numbers; no change needed.
- **Revisit placement/framing** — treat formal logic's introduction as a deliberate developmental milestone rather than an incidental geometry unit, which could mean re-sequencing or at minimum re-framing it in `math-curriculum.md`.

**Decided: Leave placement as-is**, with a substantive distinction Doc drew that's worth recording rather than just the verdict. There is room for proof prior to Grade 10 geometry, but "formal" is the key word: before this point, an informal statement-reason model of proof is taught; the given-prove model of *formal* proof is reserved for Grade 10 specifically because geometry at that level has a tangible, conceptual nature that algebra doesn't yet have — not because the rest of math is somehow less definition-heavy. The high traffic/role this node has doesn't argue for moving it; it argues that Grade 10 geometry is genuinely the right home for the formal-proof milestone.

**Decision:** Leave placement as-is — Grade 10 geometry is the deliberate home for *formal* (given-prove) proof, distinct from informal statement-reason proof taught earlier.
**Date:** 2026-07-26

---

## Framework layer
*No fleshed-out options exist yet in any source document for these five — they haven't been worked through the way the curriculum-layer items above have. Context states what's known; Options is a prompt to articulate the actual choice, not a pre-written set of tradeoffs.*

### 10. Pattern recognition & spatial reasoning placement

**Question:** Where does pattern recognition and spatial reasoning sit relative to number sense in the developmental sequence?

**Context:** Named as an open item in `framework.md`/`ROADMAP.md` with no further elaboration yet. Asked Doc to clarify what "spatial reasoning" meant here; answer: positional/spatial vocabulary (over/under, in/out, near/far, up/down) — the already-authored Pre-K node `pk.geo.positional_language`.

**Options:** _(resolved below rather than needed — see Decision)_

**Decided: Runs parallel to number sense; leave as-is.** Doc's ruling: at Pre-K and other early levels, pattern recognition (shape or word patterns) and spatial reasoning run parallel to number sense — they are not built on top of it. The exception is pattern recognition that specifically involves numbers, which does have number sense as a genuine prerequisite. Checked `skills.csv` against this: `pk.pattern.extend_repeating` (pattern recognition) has no prerequisites, resting on sorting (`pk.sort.one_attribute`), not on number sense; `pk.geo.positional_language` (spatial/positional vocabulary) is also a ROOT node with no prerequisites. Both are already modeled exactly as parallel, independent roots — no numeric-pattern node exists that's currently misattached to number sense either. The graph already reflects the ruling; no change needed.

**Decision:** Leave as-is — pattern recognition and positional/spatial vocabulary are correctly modeled as parallel to number sense, not dependent on it.
**Date:** 2026-07-26

---

### 11. Symbolic vs. conceptual language timeline

**Question:** What's the timeline distinction between symbolic language (numerals, operators) and conceptual language (more/less/same)?

**Context:** Named as an open item with no further elaboration yet.

**Options:** _(resolved below — see Decision)_

**Decided.** Doc's ruling: conceptual language (more/less/same) develops before symbolic language (numerals, operators) in terms of human development. Numerals and operators are the first point, from a curricular standpoint, where formality is brought to arithmetic structure. Comparison notation (>, <, =, ≠) for comparing quantities comes later still, curricularly — after both conceptual language and basic symbolic language (numerals/operators) are established. This gives a three-stage curricular timeline: conceptual language → symbolic language (numerals/operators) → comparison symbols.

**Decision:** Conceptual language precedes symbolic language (numerals/operators) developmentally; comparison symbols (>, <, =, ≠) come later still, curricularly.
**Date:** 2026-07-26

---

### 12. Readiness markers

**Question:** How do you know a concept can be introduced with reasonable expectation of learning?

**Context:** Named as an open item. This is closely related to the stage-tag granularity question (#8) but is about observable readiness signals, not the tagging mechanism.

**Options:** _(resolved below — see Decision)_

**Decided.** Doc's ruling: readiness is determined via assessment, at three distinct tiers, each answering a different question —

1. **General expectation** — what students of a given age/grade *should* be able to do, per literature and curricular materials.
2. **Anecdotal expectation** — what students *typically* are able to do at that point, per teachers' classroom experience.
3. **Individual reality** — where *this* student actually is in their progression, which can only come from directly assessing them (formal or informal, formative or summative).

Only the third tier tells you about the individual in front of you; the first two set the general expectation against which that assessment is interpreted. This is durable guiding content, not just a process ruling — promoted to `framework.md`'s Derived Principles as "Readiness is determined by assessment, not assumption."

**Decision:** The three-tier assessment model above. See `framework.md` § Derived Principles for the full write-up.
**Date:** 2026-07-26

---

### 13. Extension into post-12 reasoning

**Question:** How does the framework extend into post-Grade-12 reasoning, given frontal lobe development continues to roughly age 25?

**Context:** Named in the Vision as part of the four-part arc (post-K-12 self-sufficiency) but not yet developed.

**Options:** _(first pass below — Doc flagged this as still being workshopped, not a final ruling)_

**Status: open, in progress — not yet Decided.** Doc's first-pass framing, 2026-07-26: the K-12 aim is for students to leave with a general skill set for scrutinizing situations and making quantitative decisions, so they can pursue a life of their choosing with purpose and direction. That general aim doesn't fit every student the same way — for some, the standard math curriculum is *over-training* relative to what they'll actually use; for others headed toward mathematically technical pursuits (engineering, mathematics, science), it's *under-training*. How the framework should actually extend past Grade 12 to address that spread is the part still to be worked out — this entry stays open rather than being marked Decided or promoted into `framework.md` until that's settled.

**Decision:** _(pending — first-pass framing recorded above, further workshop needed)_
**Date:** _(pending)_

---

### 14. Does the framework warrant its own project?

**Question:** Should the general framework (applicable to life broadly, per the Vision) be split into its own project, separate from the math curriculum?

**Context:** The project is currently scoped to foundational documentation for the math curriculum specifically (per the 2026-07-25 scoping decision), with the framework layer as a premise underneath it. This item asks whether that containment still makes sense as the framework layer grows.

**Options:** _(resolved below — see Decision)_

**Decided: eventually, yes — not now.** Doc's ruling: the framework can eventually be its own project, but for now it stays part of the math curriculum project because it's what situates the curriculum with a foundation and guiding principles. Alongside that, Doc articulated the guiding stance itself, which is durable content rather than a scoping call: reject "math for math's sake" in favor of **"math for strongly supported reasoning"** — focusing on applications of inductive and deductive reasoning, and on how mathematical tools (algebra, statistics, geometry, etc.) leverage and amplify that reasoning for reason-based conclusions, in contrast to feelings- or instinct-based conclusions. Promoted to `framework.md`'s Derived Principles as "Math for strongly supported reasoning, not math for math's sake."

**Decision:** Stays part of this project for now; may split out later. The reasoning-based stance itself is recorded in `framework.md` § Derived Principles.
**Date:** 2026-07-26

---

### 15. Does the filter apply to concrete bridges the same way it applies to terminal algorithms? (Grades 3–11)  ·  **DECIDED**

**Question:** When a method is taught as a temporary concrete representation — used to establish *why* something works, then set down — rather than as the procedure the student will compute with from then on, is it evaluated against all three criteria equally, or primarily against generalizability and Longitudinal Alignment?

**Why it matters:** This gates roughly a dozen entries in `teaching-methods.md` and cannot be settled silently by Claude, because it is doctrine rather than a single method call. The class includes arrays for multiplication, number lines for integer arithmetic, fraction bars, base-ten blocks for regrouping, algebra tiles for factoring, bar models, and the drawn unit circle — every one of them a genuine concrete instance of the general structure, and every one of them a poor thing to compute with forever. Until it is ruled, all of them are marked AMBIGUOUS with the tension stated, which is safe but leaves the catalog less decisive than it could be. *[Corrected 2026-07-27, after the survey completed: the completed survey marked six entries AMBIGUOUS on this question, not a dozen. Most of the bridges listed in this paragraph — arrays, number lines, fraction bars, base-ten blocks, algebra tiles, bar models, the drawn unit circle — surveyed as PASSES without hitting the tension, because their concrete form and their abstract form are the same structure rather than two competing procedures. The ruling below still reaches them, by requiring the hand-off to be named.]*

**Context:** The box/area model is the sharp case, and it is sharp because the two readings give *opposite* verdicts. Doc's stated position is that box-method multiplication breaks simplicity — and as a terminal algorithm it plainly does: a 3-digit by 2-digit product means drawing and tracking six cells before any adding starts, and the moving parts grow as the *product* of the digit counts rather than their sum. But the box is the distributive property drawn as a rectangle partition, and `framework.md` § Design Philosophy *adopts* the distributive property as the generalizable root that replaces FOIL. The curriculum is already built on the same structure elsewhere: `g3.area.area_as_multiplication` (6 direct uses / 128 downstream) is authored as the Grade 3 concrete anchor, and volume-as-multiplication at Grade 5 is noted in `skills.csv` as "the same move again." Rejecting the area model wholesale would reject a bridge the graph already rests on. Meanwhile `framework.md`'s concrete-to-abstract pipeline *requires* concrete bridges, and Longitudinal Alignment's first constraint requires the first method taught to be developmentally reachable — which at Grade 3 usually means concrete, and concrete usually means more moving parts, not fewer.

**Options:**

- **Evaluate bridges against all three criteria, same as terminal algorithms** — one standard, no category to argue about, and it keeps the filter simple. But it puts the simplicity criterion in direct tension with the concrete-to-abstract pipeline: nearly every concrete representation has more moving parts than the abstract procedure it introduces, so this reading would fail most bridges on a criterion they were never meant to satisfy.
- **Evaluate bridges against generalizability and Longitudinal Alignment; apply simplicity to the terminal algorithm** — matches how the pipeline actually works, and preserves the bridges the graph already depends on. Requires the catalog to carry a `Role` field and requires Doc to accept that "simple" means something different at the two ends of a chain. Risk: "it's just a bridge" becomes an excuse that lets a weak method through.
- **Do not distinguish; a method taught is a method taught** — strictest reading, and defensible on the grounds that students do not reliably set a bridge down when the teacher intends them to. The area model taught in Grade 4 often *is* what the student still uses in Grade 7. If a bridge in practice becomes a terminal algorithm, evaluating it as one is the honest call.
- **Distinguish, but require an explicit hand-off** — a bridge is evaluated leniently on simplicity *only if* the catalog names the grade at which it hands off and the terminal method it hands off to. An unnamed hand-off means it is being taught as a terminal algorithm, whatever the intent, and it gets evaluated as one.

**Decision:** **Distinguish, but require an explicit hand-off** — the fourth option.

A method taught as a concrete bridge is assessed on generalizability and Longitudinal
Alignment, and leniently on simplicity — **but only if its entry names the grade at which
it hands off and the terminal method it hands off to.** An unnamed hand-off means the
method is functioning as a terminal algorithm whatever the intent, and it is assessed as
one.

**Doc's reasoning, in his words:** the box method "is more developmentally appropriate and
builds a sense for place value in multiplication and higher rates of accuracy among
students, but it is not a terminal method. There is a transition to the standard algorithm
(long multiplication) that is to be phased in before or during early middle school." He
extended the same argument to partial quotients division.

This reconciles the two positions that looked opposed in the Context above. Box breaks
simplicity *as a terminal algorithm* — that reading stands. Box is developmentally right
*as a bridge* — that reading also stands. The `Role` field was the missing distinction,
and the hand-off requirement is what stops "it's just a bridge" from becoming the excuse
the second option risked. The catalog's own evidence pointed here before the ruling did:
two-column proof was surveyed twice, passing as a bridge and failing as a terminal form,
and the only difference between the two entries is whether the hand-off happens.

**Hand-off grades are set to the CCSS grades**, which is what "before or during early
middle school" means concretely and is externally grounded rather than invented:
5.NBT.B.5 requires fluency with the standard multiplication algorithm by end of Grade 5;
6.NS.B.2 requires the standard division algorithm by end of Grade 6. Per `framework.md`
§ Derived Principles, a named grade is a general expectation and readiness remains a
property of the individual established by assessment — the entries name a target, not a
mandate.

**One place this ruling was not applied:** lattice multiplication. Doc's message grouped
"box or lattice" together, but the argument he cites is that the method *builds a sense
for place value*, and lattice does the opposite — its diagonals encode place value
positionally, so the student reads off a correct answer without handling tens and hundreds
as quantities. It has no structure to hand off and no polynomial analogue, where box has
both. Lattice therefore stays FAILS. Flagged here rather than applied silently; if Doc
wants lattice treated as a bridge too, this is the line to overturn.

**Scope:** governs six AMBIGUOUS entries in `teaching-methods.md` (ten frames and
rekenreks, partial sums, box/area model, partial products, two-color counters, solving a
system by graphing), and on review also reclassifies partial quotients and repeated
subtraction from FAILS, and adds the explicit hand-off to the two-column proof bridge
entry. The remaining seven AMBIGUOUS entries are a different question — rule versus
reason — and stay open.

**Date:** 2026-07-27
