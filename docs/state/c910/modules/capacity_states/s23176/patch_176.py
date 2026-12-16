"""Chain 910 (session 23176): move the gas kinds from q_capacity_states's new block into q_capacity_by_technology (with the same wrapper there),
and add the kind words to both answers' first MATCH group. Run from the research tree's root; refuses if a block is not found once.

    <python> runs/c910/patch_176.py
"""
import re
import sys

R = "warehouse/analysis/research/"
states = open(R + "q_capacity_states.py", encoding="utf-8").read()
start = states.index("GAS_KINDS_176 = [")
end = states.index("_compute_176 = compute")
if states.count("GAS_KINDS_176 = [") != 1 or states.count("_compute_176 = compute") != 1:
    sys.exit("q_capacity_states: the block is not found once")
kinds_src = states[start:end]
states = (states[:start]
          + "from q_capacity_by_technology import GAS_KINDS_176, GAS_WORD_176, KIND_WORDS_176      # noqa: E402 (defined there, read by both)\n"
          + "MATCH = [tuple(MATCH[0]) + KIND_WORDS_176] + list(MATCH[1:])\n"
          + states[end:])
open(R + "q_capacity_states.py", "w", encoding="utf-8", newline="\n").write(states)

tech = open(R + "q_capacity_by_technology.py", encoding="utf-8").read()
if "GAS_KINDS_176" in tech:
    sys.exit("q_capacity_by_technology already holds the block")
block = '''

# chain 910 (session 23176, the sixteenth thirty's rc01, a growth investor's "How many MW of natural gas combined-cycle capacity began operating
# in the US in 2025, and in which states?", given all natural gas by q_capacity_states). EIA lists gas generators by kind: combined cycle,
# combustion turbine, internal combustion engine, steam turbine. A kind named is read as EIA's one technology name for it (a "peaker" or
# "simple cycle" is a combustion turbine), here and in q_capacity_states, which imports these; with no word of gas beside it a kind is read
# as gas's, and beside coal it is left to coal's reading (EIA's coal gasification combined cycle is coal's). Two kinds are refused by name
''' + kinds_src + '''# the kinds' words as engine.words pads them, for the first MATCH group of both answers ("combined-cycle" keeps its hyphen there)
KIND_WORDS_176 = ("combined cycle", "combined-cycle", "ccgt", "ngcc", "combustion turbine", "simple cycle", "simple-cycle", "peaker", "peaking",
                  "internal combustion", "internal-combustion", "reciprocating", " recip")
MATCH = [tuple(MATCH[0]) + KIND_WORDS_176] + list(MATCH[1:])
_compute_176 = compute


def kind_176(question):
    """The one gas kind a question names, as (the word, EIA's technology names), or None; two kinds are NoData by name."""
    q = (question or "").lower()
    kinds = [k for k in GAS_KINDS_176 if k[0].search(q)]
    if not kinds or re.search(r"\\bcoal\\b", q):
        return None
    if len(kinds) > 1:
        raise NoData("the question names more than one kind of gas generator (" + ", ".join(k[1] for k in kinds) + "); this answer reads one "
                     "kind, or all natural gas")
    return kinds[0][1], list(kinds[0][2])


def compute(in_dir=None, question=None):      # noqa: F811
    global TECH
    kind = kind_176(question)
    if kind is None:
        return _compute_176(in_dir, question)
    keep = TECH
    TECH = dict(keep)
    TECH["gas"] = kind
    try:
        return _compute_176(in_dir, question if GAS_WORD_176.search((question or "").lower()) else f"{question} (natural gas)")
    finally:
        TECH = keep
'''
# the PY of this module is a string built above; the block goes at the very end
tech = tech.rstrip("\n") + "\n" + block
for name in ("re", "NoData"):
    if not re.search(rf"^(?:import {name}\b|from \S+ import .*\b{name}\b)", tech, re.M):
        sys.exit(f"q_capacity_by_technology does not import {name}")
open(R + "q_capacity_by_technology.py", "w", encoding="utf-8", newline="\n").write(tech)

# q_capacity_states's own wrapper reads the kind through kind_176, so that both refuse two kinds in the same words
states = open(R + "q_capacity_states.py", encoding="utf-8").read()
old = '''    q = (question or "").lower()
    kinds = [k for k in GAS_KINDS_176 if k[0].search(q)]
    if not kinds or re.search(r"\\bcoal\\b", q):
        return _compute_176(in_dir, question)
    if len(kinds) > 1:
        raise NoData("the question names more than one kind of gas generator (" + ", ".join(k[1] for k in kinds) + "); this answer ranks the states "
                     "by one kind, or by all natural gas")
    keep = TECH
    TECH = dict(keep)
    TECH["gas"] = (kinds[0][1], list(kinds[0][2]))'''
new = '''    q = (question or "").lower()
    kind = kind_176(question)
    if kind is None:
        return _compute_176(in_dir, question)
    keep = TECH
    TECH = dict(keep)
    TECH["gas"] = kind'''
if states.count(old) != 1:
    sys.exit("q_capacity_states: the wrapper is not found once")
states = states.replace(old, new).replace("from q_capacity_by_technology import GAS_KINDS_176, GAS_WORD_176, KIND_WORDS_176",
                                          "from q_capacity_by_technology import GAS_KINDS_176, GAS_WORD_176, KIND_WORDS_176, kind_176")
open(R + "q_capacity_states.py", "w", encoding="utf-8", newline="\n").write(states)
print("patched both")
