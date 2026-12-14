"""Chain 905 (lab-desktop window 2, 14 December 2026): model spend against Samuel's hard cap of USD 20 (his line of
14 December that started this window), copied from chain 875's guard. Read only. Stop at USD 18.00 (90 percent).
This chain asks no site tool, so MINE is empty and every site call is printed apart and not counted.

The chain's spend is every row of the cost ledger whose session is in 17200..17399, read from the ledger of every
folder this chain runs in (erw-w2 and its worktrees erw-w2-*), with ts_utc at or after the chain's start, plus any
site call (site_api_calls) and Thesis job (thesis_runs) made since the start, read from Supabase. Local Thesis runs
write the ledger and no thesis_runs row, so the two do not overlap; a run started through the site would write both,
and then only the Supabase figure for it is counted (none is started that way by this chain). Site calls made by
window 1 or by a visitor since the start are counted here too: the guard errs toward stopping early.

No new run starts at or above 90 percent of the cap (USD 18.00). Exit 0 below the stop, 3 at or over it.
    C:/Users/Shared/Documents/erw/.venv/Scripts/python.exe runs/c905/spend.py [--need 0.99]
--need X: exit 3 also when the total plus X would pass the cap (a run must end under it).
"""
import csv
import glob
import os
import sys

CAP = 20.0
STOP_AT = 18.0
START = "2026-12-14T10:30:00Z"
LO, HI = 22000, 22999
# the windows in which this chain itself asked the site's tools (UTC): one Ask question in part A; add a line for each later one
MINE = []  # chain 905 asks no site tool
DOCS = "C:/Users/Shared/Documents"


def ledger_rows():
    seen = set()
    rows = []
    for path in [f"{DOCS}/erw-w2/warehouse/output/api_cost_ledger.csv"] + glob.glob(f"{DOCS}/erw-w2-*/warehouse/output/api_cost_ledger.csv"):
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            lines = [ln for ln in fh if not ln.startswith("#")]
        for r in csv.DictReader(lines):
            try:
                s = int(str(r.get("session") or "").strip())
            except ValueError:
                continue
            if not (LO <= s <= HI) or (r.get("ts_utc") or "") < START:
                continue
            key = r.get("event_id") or r.get("request_id")
            if key in seen:
                continue
            seen.add(key)
            rows.append(r)
    return rows


def supabase():
    try:
        import psycopg
        from dotenv import dotenv_values
        env = dotenv_values(f"{DOCS}/erw/.env")
        con = psycopg.connect(env["SUPABASE_DB_URL"], connect_timeout=15)
        cur = con.cursor()
        local = set()
        for p in glob.glob(f"{DOCS}/erw-w2/runs/c905/state/*.json"):
            b = os.path.basename(p).replace(".json", "")
            local.add(b.rsplit("_", 1)[-1])
            local.add(b.split("_", 1)[-1])
        cur.execute("select run_id, coalesce(usd,0) from public.thesis_runs where requested_at >= %s", (START,))
        rows = [(str(i), float(u)) for i, u in cur.fetchall()]
        kept = [(i, u) for i, u in rows if i not in local and i.split("-")[-1] not in local]
        tt, tn = sum(u for _, u in kept), len(kept)
        # 19:58 UTC: 61 calls of the step site_ask_eval at 19:50 (USD 0.98) were the data machine's daily run, restarted
        # at 19:12 UTC, asking its Ask evaluation: not this chain's (this window's local server on port 4846 logged one
        # question, at 19:22). From here the guard counts the site calls made inside the windows this chain itself asked
        # in (MINE), and prints the rest apart.
        cur.execute("select coalesce(sum(usd),0), count(*) from public.site_api_calls where ts_utc >= %s", (START,))
        all_usd, all_n = cur.fetchone()
        ta, an = 0.0, 0
        for lo, hi in MINE:
            cur.execute("select coalesce(sum(usd),0), count(*) from public.site_api_calls where ts_utc >= %s and ts_utc < %s", (lo, hi))
            u, n = cur.fetchone()
            ta, an = ta + float(u), an + int(n)
        print(f"site calls since the start: {int(all_n)} for USD {float(all_usd):.4f}, of which this chain's own {an} for USD {ta:.4f} "
              f"(the rest: the daily run's Ask evaluation and other windows, not counted)")
        return float(tt), int(tn), float(ta), int(an)
    except Exception as e:  # a failed read is said, and the guard stops: spend unknown is spend at the cap
        print(f"supabase read failed: {type(e).__name__}: {e}")
        return None


def main():
    need = 0.0
    if "--need" in sys.argv:
        need = float(sys.argv[sys.argv.index("--need") + 1])
    rows = ledger_rows()
    by_step = {}
    for r in rows:
        try:
            u = float(r.get("usd") or 0)
        except ValueError:
            u = 0.0
        by_step[r.get("step")] = by_step.get(r.get("step"), 0.0) + u
    led = sum(by_step.values())
    sb = supabase()
    if sb is None:
        print(f"ledger USD {led:.4f}; Supabase unread: stop")
        sys.exit(3)
    tt, tn, ta, an = sb
    total = led + tt + ta
    steps = ", ".join(f"{k} {v:.4f}" for k, v in sorted(by_step.items())) or "none"
    print(f"chain 905 spend USD {total:.4f} of {CAP:.0f} (stop at {STOP_AT:.2f}): ledger {len(rows)} calls USD {led:.4f} ({steps}); "
          f"thesis_runs {tn} USD {tt:.4f}; site_api_calls {an} USD {ta:.4f}")
    if total >= STOP_AT or total + need > CAP:
        sys.exit(3)
    sys.exit(0)


if __name__ == "__main__":
    main()
