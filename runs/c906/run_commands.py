"""Chain 906, Part D: the command that runs each ready niche when the key returns, written out as text (nothing is run,
nothing is sent). The niche and geography are the ready list's own first line; the events store is chain 905's where
one exists. The command is chain 905's runs/c905/run_local.sh, whose spend check is chain 905's own ledger and cap: the
chain that runs these writes its own ledger and cap first and puts its own spend script in that line.

Writes docs/state/c906/ready/run_commands.md. Usage: python runs/c906/run_commands.py --ready docs/state/c906/ready
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
STORES = os.path.join(ROOT, "runs", "c905", "events")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ready", required=True)
    a = ap.parse_args()
    stores = sorted(f for f in os.listdir(STORES) if re.fullmatch(r"events_.+\.json", f) and not f.endswith("_pages.json"))
    L = ["# Running a ready niche when the key returns (chain 906, Part D)", "",
         "Written by `runs/c906/run_commands.py`; nothing here has been run. Each line is chain 905's run script",
         "(`runs/c905/run_local.sh`: the tables read in place from the data machine's checkout, the corrected copies of",
         "`runs/c875/tables` until row 58 of window 2's landing file lands, a cap of USD 1.00 a run) with the niche and",
         "geography of the niche's ready list, and chain 905's events store where one exists.", "",
         "Before the first line: the chain that runs them writes its own spend ledger and cap, and puts its own spend script",
         "in place of `runs/c905/spend.py` in a copy of the run script (chain 905's cap of USD 20 is its own). `SESSION`",
         "is that chain's session number for the run.", ""]
    for d in sorted(os.listdir(a.ready)):
        p = os.path.join(a.ready, d, "series_offered.txt")
        if not os.path.exists(p):
            continue
        first = open(p, encoding="utf-8").readline()[2:]
        niche, rest = first.split(", geography ", 1)
        geo = rest.split(": what a run's writer reads", 1)[0]
        slug = re.sub(r"[^a-z0-9]+", "-", f"{niche} {geo}".lower()).strip("-")[:80]
        hit = [s for s in stores if s[len("events_"):-len(".json")] == slug[:len(s) - len("events_.json")] and slug.startswith(s[len("events_"):-len(".json")])]
        events = f' --events-from runs/c905/events/{hit[0]}' if hit else ""
        L += [f"## {d}", "", "```bash", f'bash runs/c905/run_local.sh "{niche}" "{geo}" SESSION{events}', "```", "",
              (f"Events store: `runs/c905/events/{hit[0]}` (its block for today: `{d}/events_offered.txt`)." if hit else
               "No events store: the run's research finds the year's events itself (paid calls)."), ""]
        print(f"{d}: {niche} | {geo} | {'store ' + hit[0] if hit else 'no store'}")
    with open(os.path.join(a.ready, "run_commands.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
