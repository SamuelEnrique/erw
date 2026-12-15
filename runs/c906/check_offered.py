"""Chain 906, Part D: a check of runs/c906/ready_series.py that shares none of its code path. For each niche ready,
warehouse/thesis/run.py's execute_market itself is called with a stand-in for the model: the small call for the series'
words fails (as a refused call does, so the run goes on with the niche's own words), and the first research call
captures the text it was given and stops the run. Nothing is sent anywhere. The series list in that text must be the
one in the niche's series_offered.txt, line for line.

Usage: THESIS_TABLE_OVER=... python runs/c906/check_offered.py --in-dir C:/Users/Shared/Documents/erw/warehouse/output --ready docs/state/c906/ready
Exit 0 every niche the same, 1 one differs, 2 a run did not reach its first research call.
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for k in [k for k in os.environ if "ANTHROPIC" in k]:
    os.environ.pop(k)
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import run as rn  # noqa: E402


class Reached(Exception):
    pass


class NoModel:
    def create(self, **kw):
        raise RuntimeError("no model call in this check")


class Stand:
    """What execute_market reads of its researcher before the first research call; no call leaves the process."""
    model, partial, fit, year_events, max_usd = "none", None, None, None, 0.0

    def __init__(self):
        self.client = type("C", (), {"messages": NoModel()})()
        self.sources, self.erw, self.calls, self.got = [], [], [], None

    def guard(self, what):
        self.calls.append(what)

    def charge(self, *a, **k):
        raise RuntimeError("no charge: no call was made")

    def research(self, what, system, user, *a, **k):
        self.got = user
        raise Reached(what)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in-dir", required=True)
    ap.add_argument("--ready", required=True)
    a = ap.parse_args()
    rn.TABLE_DIR = rn.tb.TABLE_DIR = os.path.abspath(a.in_dir)      # as run.py's main sets them
    head = rn.MARKET_RESEARCH + rn.MARKET_SERIES
    bad = 0
    for d in sorted(os.listdir(a.ready)):
        p = os.path.join(a.ready, d, "series_offered.txt")
        if not os.path.exists(p):
            continue
        txt = open(p, encoding="utf-8").read()
        first = txt.split("\n", 1)[0]
        niche, geo = first[2:].split(", geography ", 1)
        geo = geo.split(": what a run", 1)[0]
        want = txt.split("\nThe series:\n", 1)[1].split("\n\nWhat the tables hold:\n", 1)[0]
        r, lines = Stand(), []
        try:
            rn.execute_market(r, "check-c906", niche, "", geo, lines.append)
            print(f"{d}: the run did not reach its first research call")
            bad = max(bad, 2)
            continue
        except Reached as stop:
            reached = str(stop)
        if not r.got.startswith(head):
            print(f"{d}: the research text does not begin with the run's fixed instructions")
            bad = max(bad, 1)
            continue
        got = r.got[len(head):]
        words_failed = any("series words: the call failed" in ln for ln in lines)
        same = got == want
        print(f"{d}: {reached!r} reached; the small call refused: {words_failed}; series list {'THE SAME' if same else 'DIFFERS'} "
              f"({len(got.splitlines())} lines against {len(want.splitlines())})")
        if not same:
            bad = max(bad, 1)
            for i, (x, y) in enumerate(zip(got.splitlines(), want.splitlines())):
                if x != y:
                    print(f"  first difference at line {i + 1}:\n  run:   {x[:200]}\n  ready: {y[:200]}")
                    break
    return bad


if __name__ == "__main__":
    sys.exit(main())
