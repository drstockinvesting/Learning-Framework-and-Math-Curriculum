#!/usr/bin/env python3
"""Generate prerequisite-map.md from skills.csv (the single source of truth)."""
import csv, sys
from collections import defaultdict, OrderedDict

GRADE_LABEL = {-1: "Pre-K", 0: "Kindergarten", 1: "Grade 1", 2: "Grade 2", 3: "Grade 3",
               4: "Grade 4", 5: "Grade 5", 6: "Grade 6", 7: "Grade 7", 8: "Grade 8",
               9: "Grade 9", 10: "Grade 10", 11: "Grade 11", 12: "Grade 12"}

# Piagetian stages, in developmental order. Used as a MINIMUM requirement per the Key in
# math-curriculum.md, not as an age. A prerequisite may never require a later stage than
# the skill that depends on it.
STAGE_ORDER = {"S": 0, "PO": 1, "CO": 2, "FO": 3, "PF": 4}
STAGE_NAME = {"S": "Sensorimotor", "PO": "Preoperational", "CO": "Concrete Operational",
              "FO": "Formal Operational", "PF": "Post-Formal"}

nodes = OrderedDict()
with open("skills.csv", newline="") as f:
    for row in csv.DictReader(f, delimiter="|"):
        row["grade"] = int(row["grade"])
        row["prereqs"] = [p for p in row["prereqs"].split(";") if p]
        # related_to is a conceptual resemblance, NOT a dependency. It is kept out of
        # prereqs deliberately so it never enters the closure, the traffic counts, or
        # the backward-in-time check. See the output-form principle in framework.md.
        row["related_to"] = [r for r in row.get("related_to", "").split(";") if r]
        # onset = the grade from which this skill also becomes a standing expectation.
        # Doc's ruling 2026-07-25: a convention is CONTENT at its introduction and a
        # CONVENTION once taught. kind stays "content" for every node; onset carries the
        # second phase, and is what forbids consumer edges after that grade.
        row["onset"] = int(row["onset"]) if row.get("onset", "").strip() else None
        nodes[row["id"]] = row

# ---- integrity checks -------------------------------------------------
missing = sorted({p for n in nodes.values() for p in n["prereqs"] if p not in nodes}
                 | {r for n in nodes.values() for r in n["related_to"] if r not in nodes})

forward_edges = [(i, p) for i, n in nodes.items() for p in n["prereqs"]
                 if p in nodes and nodes[p]["grade"] > n["grade"]]

# A prerequisite that requires a LATER developmental stage than the skill needing it is a
# readiness contradiction: it would have to be learnable before the stage it presupposes.
stage_violations = [(i, p) for i, n in nodes.items() for p in n["prereqs"]
                    if p in nodes and n["stage"] in STAGE_ORDER
                    and nodes[p]["stage"] in STAGE_ORDER
                    and STAGE_ORDER[nodes[p]["stage"]] > STAGE_ORDER[n["stage"]]]

def find_cycles():
    WHITE, GREY, BLACK = 0, 1, 2
    color = defaultdict(int); found = []
    def dfs(u, stack):
        color[u] = GREY; stack.append(u)
        for v in nodes[u]["prereqs"]:
            if v not in nodes: continue
            if color[v] == GREY:
                found.append(stack[stack.index(v):] + [v])
            elif color[v] == WHITE:
                dfs(v, stack)
        stack.pop(); color[u] = BLACK
    for u in nodes:
        if color[u] == WHITE: dfs(u, [])
    return found
cycles = find_cycles()

# ---- transitive closure (full chain) ---------------------------------
_cache = {}
def ancestors(sid):
    if sid in _cache: return _cache[sid]
    _cache[sid] = set()          # guards against cycles
    acc = set()
    for p in nodes[sid]["prereqs"]:
        if p in nodes:
            acc.add(p); acc |= ancestors(p)
    _cache[sid] = acc
    return acc

# longest path to a root, for a rough "depth" measure
_dcache = {}
def depth(sid):
    if sid in _dcache: return _dcache[sid]
    _dcache[sid] = 0
    ps = [p for p in nodes[sid]["prereqs"] if p in nodes]
    _dcache[sid] = 0 if not ps else 1 + max(depth(p) for p in ps)
    return _dcache[sid]

# ---- reverse index ---------------------------------------------------
direct_children = defaultdict(set)
for sid, n in nodes.items():
    for p in n["prereqs"]:
        if p in nodes: direct_children[p].add(sid)

all_descendants = defaultdict(set)
for sid in nodes:
    for a in ancestors(sid):
        all_descendants[a].add(sid)

def label(sid):
    n = nodes[sid]
    return f"{n['skill']} ({GRADE_LABEL[n['grade']]})"

# ---- authoring frontier, derived rather than hardcoded ----------------
authored_ids = [s for s in nodes if nodes[s]["status"] == "authored"]
stub_ids = [s for s in nodes if nodes[s]["status"] == "stub"]
lowest_authored = min((nodes[s]["grade"] for s in authored_ids), default=None)
highest_authored = max((nodes[s]["grade"] for s in authored_ids), default=None)
highest_stub = max((nodes[s]["grade"] for s in stub_ids), default=None)

def band(lo, hi):
    """'Grades 12-9' style label, high grade first, matching the top-down pass."""
    if lo is None or hi is None: return "none"
    return GRADE_LABEL[hi] if lo == hi else f"{GRADE_LABEL[hi]}–{GRADE_LABEL[lo].replace('Grade ', '')}"

def chain_string(sid):
    """Depth-first spine: skill <- deepest prereq path, all branches shown.

    Each prerequisite is emitted at most ONCE per chain, at the first depth it is
    reached. The pruning set is shared across the whole walk rather than per path:
    with a fully authored graph a skill is reachable by an enormous number of
    distinct root-to-node paths, and expanding each one produces a file measured in
    hundreds of megabytes while telling the reader nothing extra.
    """
    lines = []
    emitted = {sid}
    def walk(u, indent):
        for p in nodes[u]["prereqs"]:
            if p not in nodes or p in emitted: continue
            emitted.add(p)
            lines.append("  " * indent + f"- {nodes[p]['skill']} — *{GRADE_LABEL[nodes[p]['grade']]}*"
                         + ("  `[stub]`" if nodes[p]["status"] == "stub" else ""))
            walk(p, indent + 1)
    walk(sid, 0)
    return lines

# ---- write markdown --------------------------------------------------
out = []
w = out.append

w("# Prerequisite Map: Atomic Skills & Dependency Chains")
w("### Companion file to `framework.md`, `math-curriculum.md`, and `ROADMAP.md`")
w("")
w("**Layer:** Development. Expected to grow and be revised often.")
w("")
w("**Generated file — do not hand-edit.** Every section below is produced by `build.py` from "
  "`skills.csv`. Edits made here are lost on the next build.")
w("")
if stub_ids:
    w(f"**Status of this pass:** {band(lowest_authored, highest_authored)} authored at atomic "
      f"grain ({len(authored_ids)} skills). {band(min(nodes[s]['grade'] for s in stub_ids), highest_stub)} "
      f"exist as `[stub]` nodes ({len(stub_ids)} skills) — named and wired in, but not yet "
      "decomposed. Chains therefore terminate at the stub boundary and will resolve deeper "
      "automatically as lower bands are authored.")
else:
    w(f"**Status of this pass:** every grade authored at atomic grain "
      f"({len(authored_ids)} skills). No stubs remain.")
w("")
w("**Epistemic status:** Every dependency edge in this file is **Claude's inference**, derived "
  "from (a) the internal logic of the Linear Progression in the framework doc and (b) general "
  "knowledge of how U.S. math sequences are structured. None of it is citable as established "
  "fact. There is no authoritative prerequisite map for this sequence. Edges marked in the QA "
  "section below are the ones most in need of the user's classroom judgment.")
w("")
w("**Source of truth:** `skills.csv` holds each atomic skill with its *immediate* prerequisites "
  "only — one edge, authored once. Everything else in this file (full chains, reverse index, "
  "traffic counts) is generated by `build.py`. Edit the CSV, re-run the script; never hand-edit "
  "the generated sections.")
w("")
w("---")
w("")

# Section 1: high-traffic nodes (the actual analytical payoff)
w("## 1. Load-Bearing Skills (highest downstream traffic)")
w("")
w("*This section answers \"where and how are skills being used\" — a non-generalizable "
  "method taught at a high-traffic node damages everything below it, the FOIL problem "
  "quantified. Two rankings are given, because the two counts answer different questions "
  "and disagree sharply once the whole graph is authored.*")
w("")
w("### By direct uses — where a method choice propagates immediately")
w("")
w("*Number of skills that name this one as an immediate prerequisite. This is the "
  "actionable ranking: it measures branching, so it identifies the nodes where how "
  "something is taught reaches the most places at once, independent of how deep in the "
  "sequence they sit.*")
w("")
w("| Rank | Skill | Grade | Direct uses | Total downstream |")
w("|---|---|---|---|---|")
by_direct = sorted(nodes, key=lambda s: (-len(direct_children[s]), nodes[s]["grade"], s))
for i, sid in enumerate(by_direct[:25], 1):
    n = nodes[sid]
    w(f"| {i} | {n['skill']} | {GRADE_LABEL[n['grade']]} | {len(direct_children[sid])} | {len(all_descendants[sid])} |")
w("")
w("### By total downstream — reach through the whole graph")
w("")
w("*Number of distinct skills that depend on this one directly or transitively.*")
w("")
w("| Rank | Skill | Grade | Direct uses | Total downstream |")
w("|---|---|---|---|---|")
ranked = sorted(nodes, key=lambda s: (-len(all_descendants[s]), nodes[s]["grade"], s))
for i, sid in enumerate(ranked[:25], 1):
    n = nodes[sid]
    w(f"| {i} | {n['skill']} | {GRADE_LABEL[n['grade']]} | {len(direct_children[sid])} | {len(all_descendants[sid])} |")
w("")
if stub_ids:
    w(f"**Caveat on reading this table:** counts are biased by which band is authored. "
      f"{GRADE_LABEL[highest_stub]} and below currently have no authored children of their own, "
      f"so their totals reflect only what the authored band ({band(lowest_authored, highest_authored)}) "
      f"pulls from them. Expect the ranking to shift as lower bands are filled in.")
else:
    _root_heavy = sum(1 for s in ranked[:10] if nodes[s]["grade"] <= 1)
    w("**Caveat on reading these tables.** Every band is now authored, so the counts are "
      "complete — but completeness changes what *total downstream* measures. With no stub "
      "boundary left to stop the chains, that column now largely tracks proximity to the "
      f"root: {_root_heavy} of the top 10 sit at Grade 1 or below, and every Pre-K skill "
      f"scores near the {len(nodes)}-node ceiling simply because the whole graph descends "
      "from it. That is arithmetically true and analytically empty — nobody chooses a "
      "*method* for rote counting. Rank by **direct uses** when the question is where a "
      "teaching decision does the most damage; use total downstream only to confirm that a "
      "skill is genuinely load-bearing rather than incidental.")
w("")
w("---")
w("")

# Section 2: per-grade inventory, reverse order
w("## 2. Atomic Skill Inventory — Grade 12 backward to Pre-K")
w("")
w("*Each skill lists its immediate prerequisites (backward) and what uses it (forward). "
  "Full chains to Pre-K are in Section 3.*")
w("")
for g in sorted({n["grade"] for n in nodes.values()}, reverse=True):
    band = [s for s in nodes if nodes[s]["grade"] == g]
    authored = [s for s in band if nodes[s]["status"] == "authored"]
    w(f"### {GRADE_LABEL[g]}")
    w("")
    if not authored:
        w(f"*Not yet decomposed. {len(band)} stub node(s) referenced by higher grades:*")
        w("")
        for sid in band:
            users = sorted(direct_children[sid], key=lambda x: -nodes[x]["grade"])
            w(f"- **{nodes[sid]['skill']}** — used directly by {len(users)} skill(s); "
              f"{len(all_descendants[sid])} downstream in total")
        w("")
        continue
    by_topic = OrderedDict()
    for sid in authored:
        by_topic.setdefault(nodes[sid]["topic"], []).append(sid)
    for topic, sids in by_topic.items():
        w(f"#### {topic}")
        w("")
        for sid in sids:
            n = nodes[sid]
            w(f"**{n['skill']}**  `{sid}`  · *{STAGE_NAME.get(n['stage'], n['stage'])}*")
            pre = [p for p in n["prereqs"]]
            if pre:
                w("- *Requires:* " + "; ".join(
                    (label(p) + (" `[stub]`" if nodes[p]["status"] == "stub" else ""))
                    if p in nodes else f"{p} **[MISSING]**" for p in pre))
            else:
                w("- *Requires:* — (root of the authored band)")
            kids = sorted(direct_children[sid], key=lambda x: (-nodes[x]["grade"], x))
            if kids:
                w("- *Used by:* " + "; ".join(label(k) for k in kids))
            else:
                w("- *Used by:* nothing downstream in framework (terminal skill)")
            if n["related_to"]:
                w("- *Related to (not a dependency):* " + "; ".join(
                    label(r) if r in nodes else f"{r} **[MISSING]**" for r in n["related_to"]))
            if n["note"].strip():
                w(f"- *Note:* {n['note'].strip()}")
            w("")
    w("")

w("---")
w("")

# Section 3: full chains
w("## 3. Full Prerequisite Chains (generated)")
w("")
w("*Nested expansion of every authored skill down to the deepest available node. Indentation "
  "= depth. `[stub]` marks the current authoring boundary. Each prerequisite appears once "
  "per chain, at the first depth it is reached — a skill reachable by several routes is "
  "listed under the first, not repeated under every one.*")
w("")
for g in sorted({n["grade"] for n in nodes.values() if n["status"] == "authored"}, reverse=True):
    w(f"### {GRADE_LABEL[g]}")
    w("")
    for sid in [s for s in nodes if nodes[s]["grade"] == g and nodes[s]["status"] == "authored"]:
        w(f"**{nodes[sid]['skill']}** — chain depth {depth(sid)}, "
          f"{len(ancestors(sid))} total prerequisite skills")
        w("")
        cs = chain_string(sid)
        out.extend(cs if cs else ["- *(no prerequisites recorded)*"])
        w("")
    w("")

w("---")
w("")

# Section 4: QA
w("## 4. QA / Review Queue")
w("")
w("### Edges that run backward in time")
w("")
w("*A prerequisite in a **later** grade than the skill that needs it. Each one means the edge "
  "is conceptual rather than sequential — the idea is related but is not actually taught first. "
  "These are the edges most likely to be wrong, or to indicate the progression itself has an "
  "ordering problem. User review required.*")
w("")
if forward_edges:
    w("| Skill | Its grade | Prerequisite | Prereq grade |")
    w("|---|---|---|---|")
    for s, p in forward_edges:
        w(f"| {nodes[s]['skill']} | {GRADE_LABEL[nodes[s]['grade']]} | {nodes[p]['skill']} | {GRADE_LABEL[nodes[p]['grade']]} |")
else:
    w("*None.*")
w("")
w("### Edges that run backward developmentally")
w("")
w("*A prerequisite whose Piagetian stage is **later** than that of the skill depending on "
  "it. Stages are minimum developmental requirements, so such an edge is a readiness "
  "contradiction: the skill would have to be learnable before the stage it presupposes. "
  "Either the edge is wrong or one of the two stage tags is.*")
w("")
if stage_violations:
    w("| Skill | Its stage | Prerequisite | Prereq stage |")
    w("|---|---|---|---|")
    for s, p in stage_violations:
        w(f"| {nodes[s]['skill']} ({GRADE_LABEL[nodes[s]['grade']]}) | {nodes[s]['stage']} "
          f"| {nodes[p]['skill']} ({GRADE_LABEL[nodes[p]['grade']]}) | {nodes[p]['stage']} |")
else:
    w("*None — every prerequisite sits at or below the developmental stage of the skill "
      "that needs it.*")
w("")

w("### Circular dependencies")
w("")
if cycles:
    for c in cycles:
        w("- " + " → ".join(nodes[x]["skill"] for x in c))
else:
    w("*None detected.*")
w("")
w("### Unresolved prerequisite IDs")
w("")
if missing:
    for m in missing: w(f"- `{m}`")
else:
    w("*None — every referenced prerequisite exists as a node.*")
w("")
w("### Terminal skills (nothing depends on them)")
w("")
w("*Either genuinely terminal, or a signal the skill is orphaned and worth questioning on "
  "necessity grounds — which is the framework's stated goal of stripping out the non-essential.*")
w("")
# Skills with an onset are terminal by construction after that grade - they carry an
# expectation, not consumer edges - so listing them here as possible orphans is noise.
term = [s for s in nodes if not direct_children[s] and nodes[s]["status"] == "authored"
        and nodes[s]["onset"] is None]
for g in sorted({nodes[s]["grade"] for s in term}, reverse=True):
    names = [nodes[s]["skill"] for s in term if nodes[s]["grade"] == g]
    w(f"- **{GRADE_LABEL[g]}:** " + "; ".join(names))
w("")

w("### Conceptual resemblances (`related_to`, deliberately not edges)")
w("")
w("*Pairs where one skill resembles or is instructionally explained by another, without "
  "depending on it. These are recorded so the resemblance stays visible and auditable — and so "
  "it does not quietly get promoted back into a prerequisite edge. They are excluded from the "
  "traffic counts, the chains, and the backward-in-time check above.*")
w("")
rel_pairs = [(s, r) for s in nodes for r in nodes[s]["related_to"]]
if rel_pairs:
    w("| Skill | Its grade | Related to | Related grade |")
    w("|---|---|---|---|")
    for s, r in rel_pairs:
        rl = f"{nodes[r]['skill']} | {GRADE_LABEL[nodes[r]['grade']]}" if r in nodes else f"{r} **[MISSING]** | —"
        w(f"| {nodes[s]['skill']} | {GRADE_LABEL[nodes[s]['grade']]} | {rl} |")
else:
    w("*None recorded.*")
w("")

w("---")
w("")

# Section 4b: conventions and their onset points
w("## 4b. Conventions and Their Onset Points")
w("")
w("*A skill of this kind lives in **two phases**. At its onset grade it is ordinary "
  "**content**: a real skill being taught, with prerequisites of its own, and it can be "
  "depended on like any other. From the following grade it is a **convention** — a "
  "standing expectation applied to all subsequent work rather than a gate on any "
  "particular skill. Before onset an unconverted answer is complete and correct; after "
  "onset the same answer is still arithmetically right but reveals a gap in the "
  "convention.*")
w("")
w("*This is why a convention carries an onset grade rather than consumer edges: modeling "
  "the second phase as a prerequisite would need an edge to every downstream skill that "
  "could ever produce that output form.*")
w("")
w("*Rule established by user 2026-07-25, generalizing the sqrt(50) / distance-formula "
  "case. Two-phase refinement ruled by user 2026-07-25: \"content if it is the "
  "introduction, convention if it has already been taught.\"*")
w("")

conventions = [s for s in nodes if nodes[s]["onset"] is not None]
if conventions:
    for sid in sorted(conventions, key=lambda s: (nodes[s]["onset"], s)):
        onset = nodes[sid]["onset"]
        before = [s for s in authored_ids if nodes[s]["grade"] < onset]
        after = [s for s in authored_ids if nodes[s]["grade"] > onset]
        # Phase 1 violation: nothing before onset may depend on it, since it is not yet
        # taught. Phase 2 violation: nothing after onset may depend on it either, since
        # from there it is an expectation rather than a gate.
        early = [s for s in before if sid in nodes[s]["prereqs"]]
        late = [s for s in after if sid in nodes[s]["prereqs"]]
        w(f"### {nodes[sid]['skill']}")
        w("")
        w(f"- **Content at:** {GRADE_LABEL[onset]} — taught here as a skill in its own right"
          + (f", resting on {len(nodes[sid]['prereqs'])} prerequisite(s)" if nodes[sid]["prereqs"] else ""))
        w(f"- **Convention from:** {GRADE_LABEL[onset + 1]} onward")
        w(f"- **Not expected of:** {len(before)} authored skills in earlier grades")
        w(f"- **In force for:** {len(after)} authored skills in later grades")
        if early:
            w(f"- **Audit: VIOLATION (before onset)** — {len(early)} skill(s) depend on it "
              "before it is taught: " + "; ".join(label(v) for v in early))
        elif late:
            w(f"- **Audit: VIOLATION (after onset)** — {len(late)} skill(s) take it as a "
              "prerequisite after onset, where it should be an expectation rather than a "
              "gate: " + "; ".join(label(v) for v in late))
        else:
            w("- **Audit:** clean — nothing depends on it in either phase")
        if nodes[sid]["note"].strip():
            w(f"- *Note:* {nodes[sid]['note'].strip()}")
        w("")
else:
    w("*No skills carry an onset.*")
    w("")

w("")
w("### Ambiguous: convention or content?")
w("")
_amb = [s for s in nodes if nodes[s]["kind"] == "ambiguous"]
if _amb:
    w("*Form-transformation skills not yet classified. Each is currently modeled as "
      "**content**. User ruling needed.*")
    w("")
    for sid in sorted(_amb, key=lambda s: (-nodes[s]["grade"], s)):
        kids = sorted(direct_children[sid], key=lambda x: (-nodes[x]["grade"], x))
        w(f"- **{nodes[sid]['skill']}** ({GRADE_LABEL[nodes[sid]['grade']]}) — currently gates "
          f"{len(kids)} skill(s): " + ("; ".join(label(k) for k in kids) if kids else "none"))
else:
    w("*None outstanding — all four form-transformation skills were ruled on 2026-07-25.*")
w("")

w("---")
w("")
w("## 5. Design Filter Flags Raised by This Pass")
w("")
w("*Required by project rules: every method introduced gets checked against **simple / certain / "
  "generalizable**. Flags only — the judgment is the user's.*")
w("")
w("**RESOLVED 2026-07-26, cut — Synthetic division (G11).** Worked only when the divisor is "
  "linear; polynomial long division covers every case including that one and is a direct "
  "structural extension of the G4 numeric long division the framework already endorses. Same "
  "failure shape as FOIL. Doc's ruling (`DECISIONS.md` #1): confirmed zero downstream "
  "connections in `skills.csv` before cutting, per the rule that an unconnected fail-"
  "generalizable node gets cut. Removed from the graph; long division carries the load.")
w("")
w("**RESOLVED 2026-07-26, kept — Special right triangles (G10).** Certain and simple, and "
  "was flagged as a memorized special case since trig ratios generalize to all triangles and "
  "subsume it. Doc's ruling (`DECISIONS.md` #2): special right triangles are the Pythagorean "
  "theorem specialized — the \"special\" part is PT's relationship collapsing from three "
  "variables to two, not an unrelated method — and grounding the unit circle (G11) in a "
  "familiar concrete case is a real instructional advantage. Kept.")
w("")
w("**RESOLVED 2026-07-26, order confirmed — Quadratic formula (G9).** Simple, certain, "
  "generalizable to every quadratic; the map shows it *depends on* completing the square, "
  "since the formula is that method's general result. Doc's ruling (`DECISIONS.md` #3): "
  "the pedagogical progression — linear methods fail on quadratics, factoring succeeds via "
  "the zero-product property but only for factorable cases, completing the square generalizes "
  "further, and deriving the formula from the general quadratic is the intended payoff of that "
  "method — confirms the existing edge is correct. No change; order enforced as authored.")
w("")
_dist = "g9.poly.multiply_mono_poly"
if _dist in nodes:
    _dn = len(all_descendants[_dist])
    w("**PASSES and worth naming — Distributive property (G9).** The map ranks "
      f"`multiply monomial by polynomial` at {_dn} downstream skills, "
      f"{_dn / len(nodes) * 100:.0f}% of the graph. This is the quantitative case for the "
      "framework's existing FOIL rejection: the distributive route feeds a large share of the "
      "graph, FOIL feeds a dead end.")
w("")
w("**AMBIGUOUS — Long division as a load-bearing node (G4).** The framework's positive example "
  "turns out to be a prerequisite for polynomial long division (G11), which is itself a "
  "prerequisite for the remainder/factor theorems. That strengthens the framework's existing "
  "claim, but it is my inference that students actually transfer the numeric procedure to the "
  "polynomial one rather than learning it fresh. Worth testing against your classroom "
  "experience before treating it as established.")
w("")
_low_term = [s for s in term if nodes[s]["grade"] < 6]
if _low_term:
    _names = "; ".join(f"{nodes[s]['skill']} ({GRADE_LABEL[nodes[s]['grade']]})"
                       for s in sorted(_low_term, key=lambda x: -nodes[x]["grade"]))
    if len(_low_term) > 1:
        w("**Structural observation, not a method flag — orphaned elementary skills.** "
          f"{len(_low_term)} authored skills below Grade 6 have nothing downstream depending "
          f"on them: {_names}. Worth checking whether the graph under-connects them or "
          "whether they are genuinely peripheral to mathematical reasoning — the framework's "
          "stated goal of stripping out the non-essential makes the difference matter.")
    else:
        w("**Structural observation, not a method flag — the last orphaned elementary skill.** "
          f"{_names} is now the only authored skill below Grade 6 with nothing downstream "
          "depending on it. Unit conversion, perimeter, and money were orphaned alongside it "
          "until 2026-07-25, when each was found to have a genuine consumer — circumference "
          "*is* perimeter generalized to a curve, money is a child's first two-place decimal, "
          "a scale drawing is a unit conversion done geometrically. No comparable link holds "
          "up here: the candidates (rates, unit rate) are rationalisations rather than real "
          "dependencies. So this is the honest test case for the necessity question — it is "
          "either genuinely peripheral to mathematical reasoning and carried for practical "
          "life-skill reasons the graph cannot see, or it does not earn its place. Doc's call.")
    w("")

w("**Structural observation, not a method flag — Grade 10 logic block.** "
  "`State a conditional` ranks 10th in traffic with 59 downstream skills, and "
  "`hypothesis testing` (G12 Statistics) resolves to it. If that holds up, formal proof is not "
  "a geometry topic that happens to sit in Grade 10 — it is the framework's "
  "conscious-awareness milestone from the Vision section, and its placement in the progression "
  "may be worth revisiting on those grounds rather than on curricular convention.")
w("")

with open("prerequisite-map.md", "w") as f:
    f.write("\n".join(out) + "\n")

print(f"nodes: {len(nodes)}  (authored: {sum(1 for n in nodes.values() if n['status']=='authored')}, "
      f"stub: {sum(1 for n in nodes.values() if n['status']=='stub')})")
print(f"edges: {sum(len(n['prereqs']) for n in nodes.values())}")
print(f"missing refs: {len(missing)}  backward-in-time edges: {len(forward_edges)}  cycles: {len(cycles)}")
print(f"backward-developmental edges: {len(stage_violations)}")
print(f"max chain depth: {max(depth(s) for s in nodes)}")
