"""Chain 906, Part D: for each ready niche with an events store (runs/c905/events, built by chain 905's paid calls before
the key's limit), the block of the year's events a run would give its writer today, made by the run's own functions in
the run's own order (warehouse/thesis/run.py, execute_market: load_store, told_by_its_maker, load_pages, register,
notes_block), with no model call and no request. The run's researcher numbers the sources; here its own source() is
used on a researcher made without a client. Also: how many of the store's events leave the year's window by
1 January 2027, when the key returns (events.in_span, the run's own rule).

Writes docs/state/c906/ready/NN_key/events_offered.txt beside the niche's series list.

Usage: python runs/c906/ready_events.py --ready docs/state/c906/ready
"""
import argparse
import datetime as dt
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
for k in [k for k in os.environ if "ANTHROPIC" in k]:
    os.environ.pop(k)
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import run as rn  # noqa: E402

ev, tb = rn.ev, rn.tb
STORES = os.path.join(ROOT, "runs", "c905", "events")
KEY_RETURNS = dt.date(2027, 1, 1)


def researcher():
    r = object.__new__(tb.Researcher)      # its own source(), with no client: nothing can be sent
    r.sources, r.erw = {}, []
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ready", required=True)
    a = ap.parse_args()
    today = dt.datetime.now(dt.timezone.utc).date()
    stores = sorted(f for f in os.listdir(STORES) if f.startswith("events_") and not f.endswith("_pages.json"))
    for d in sorted(os.listdir(a.ready)):
        p = os.path.join(a.ready, d, "series_offered.txt")
        if not os.path.exists(p):
            continue
        niche = open(p, encoding="utf-8").readline()[2:].split(", geography ", 1)[0]
        slug = re.sub(r"[^a-z0-9]+", "-", niche.lower()).strip("-")[:40]
        hit = [s for s in stores if slug in s]
        if not hit:
            print(f"{d}: no events store")
            continue
        path = os.path.relpath(os.path.join(STORES, hit[0]), ROOT).replace(os.sep, "/")
        lines = []
        store = ev.load_store(path)
        changed = ev.told_by_its_maker(store, ev.sibling_stores(path), lines.append)
        pages = dict(ev.load_pages(path))
        r = researcher()
        offered = ev.register(r, store, today, pages=pages)
        block = ev.notes_block(offered, store)
        held = store.get("events") or []
        in_year = [e for e in held if ev.in_span(e["date"], today)]
        left = [e for e in offered if not ev.in_span(e["date"], KEY_RETURNS)]
        head = (f"# {niche}: the year's events a run would give its writer on {today.isoformat()}, from {path} (built by chain 905's\n"
                f"# paid calls), made by the run's own functions with no model call (runs/c906/ready_events.py). The store holds\n"
                f"# {len(held)} events; {len(in_year)} fall in the twelve months to today; {len(offered)} are offered (an event left with\n"
                f"# no primary page by today's rule, or a held grid's own figure, is not); {changed} told as another store's own page\n"
                f"# tells it. By 1 January 2027, when the key returns, {len(left)} of the {len(offered)} offered leave the year's window.\n"
                f"# The source numbers are this run's; a run that registers other sources first numbers them after those.\n# ----\n")
        with open(os.path.join(a.ready, d, "events_offered.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(head + (block or "none") + "\n")
        print(f"{d}: store {len(held)}, in the year {len(in_year)}, offered {len(offered)}, sources {len(r.sources)}, "
              f"leave by 2027-01-01 {len(left)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
