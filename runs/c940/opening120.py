"""Chain 940 (session 26023): bring the review page's opening lines 1 and 2 to a written table's counts, after the write.
    python -I runs/c940/opening120.py TABLE_DIR HH:MM
Reads the table and TABLE_DIR.verify.out; each replacement must match once, or nothing is written. No request."""
import collections, csv, os, re, sys
t, hhmm = sys.argv[1], sys.argv[2]
P = "docs/reviews/review-2026-12-17-large-load.md"
rows = [r for r in csv.DictReader(l for l in open(os.path.join(t, "large_load_utility_filings.csv"), encoding="utf-8") if not l.startswith("#"))]
st = collections.Counter(r["status"] for r in rows)
figs = [r for r in rows if r["status"] != "none named"]
ver = open(t.rstrip("/\\") + ".verify.out", encoding="utf-8").read()
m = re.search(r"found again: (\d+); failed: (\d+)", ver)
assert m and m.group(2) == "0", ver[-200:]
yrs = sorted({r["event_date"][:4] for r in rows})
s = open(P, encoding="utf-8").read()
old1 = re.search(r"1\. \*\*Rows:\*\* .*?\n   - .*?\n   - Written internal under the data lock at .*?\n", s, re.S).group(0)
new1 = (f"1. **Rows:** {len(rows):,} in `large_load_utility_filings`, from SEC filings of {yrs[0]} to {yrs[-1]}.\n"
        f"   - {len(figs):,} figures: asked {st['asked']}, in study {st['in study']}, under agreement {st['under agreement']}, "
        f"in service {st['in service']}, not stated {st['not stated']}; and {st['none named']} \"none named\".\n"
        f"   - Written internal under the data lock at {hhmm} UTC. Validator PASS. All {int(m.group(1)):,} of the generic reader's rows found again in the filing's text.\n")
old2 = re.search(r"2\. \*\*Utilities:\*\* 52 parents on the list\. \d+ have rows \(\d+ companies named\)", s).group(0)
new2 = f"2. **Utilities:** 52 parents on the list. {len({r['x_slug'] for r in figs})} have rows ({len({r['parties'] for r in figs})} companies named)"
assert s.count(old1) == 1 and s.count(old2) == 1
s = s.replace(old1, new1, 1).replace(old2, new2, 1)
assert "\u2014" not in s
open(P, "w", encoding="utf-8", newline="\n").write(s)
print(new1 + new2)
