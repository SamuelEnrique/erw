"""Chain 910 (session 23002): the fixed sample of 60 rows of policy_actions read by hand on 14 December 2026.

Reads warehouse/output/policy_actions.csv (read only) and writes runs/c910/policy_sample.json. No request, no model.

THE RULE (nothing is random; the same table gives the same 60):

1. Order. Every row, sorted by event_date (its first ten characters) descending, then event_id ascending.
2. Left out. The 240 event ids of the three earlier audits' samples (docs/reviews/policy-audit-2026-11-06-sample.csv,
   -fresh-sample.csv, -third-sample.csv): the rules of warehouse/policy/fields.py were written against those rows,
   so a row read here was never used to write a rule.
3. Quota by publisher (the `source` column). 60 in proportion to each source's rows in the whole table; a source
   whose share is under two rows gets two; the sources above that floor share what is left by largest remainder.
4. Model-empty rows. A row is model-empty when significance, sector and why are all empty (the three columns a
   model fills, warehouse/policy/score.py). A source may give quota // 5 such rows (10 of the 60 at most in all).
5. The take, inside a source, in the order of 1: of its scored rows the 1st, 6th, 11th and so on (every fifth, as
   the earlier audits took every fifth row) until quota less allowance rows are taken; of its model-empty rows
   the 1st, 6th, 11th and so on until the allowance is taken. If a list runs out, the rows still owed are taken
   from the other list of the same source at the same stride, after the rows already taken.
6. Numbering. The 60 are sorted as in 1 and numbered P001 to P060.

The JSON holds every column of each row as the table holds it, and `printed_text_local`: the document's printed
text from this machine's own store (warehouse/raw/policy_sources/fr_text/<fr_document_number>.txt, kept by the
connector, read once from the Register), cut to 6,000 characters, where the store holds it; "" where it does not.
The table has no column of body text (its `body` column is the issuing body), so this stands in for it.
"""
import json
import math
import os

import pandas as pd

TABLE = "warehouse/output/policy_actions.csv"
EARLIER = ["docs/reviews/policy-audit-2026-11-06-sample.csv", "docs/reviews/policy-audit-2026-11-06-fresh-sample.csv",
           "docs/reviews/policy-audit-2026-11-06-third-sample.csv"]
TEXTS = "warehouse/raw/policy_sources/fr_text"
OUT = "runs/c910/policy_sample.json"
N, FLOOR, STRIDE, CUT = 60, 2, 5, 6000


def quotas(counts):
    total = sum(counts.values())
    share = {s: N * c / total for s, c in counts.items()}
    q = {s: FLOOR for s, v in share.items() if v < FLOOR}
    rest = {s: c for s, c in counts.items() if s not in q}
    left = N - sum(q.values())
    exact = {s: left * c / sum(rest.values()) for s, c in rest.items()}
    for s, v in exact.items():
        q[s] = math.floor(v)
    owed = N - sum(q.values())
    for s in sorted(exact, key=lambda s: (-(exact[s] - math.floor(exact[s])), s))[:owed]:
        q[s] += 1
    return q


def every_fifth(rows, want, taken):
    got = [r for r in rows[::STRIDE] if r not in taken][:want]
    return got


def main():
    df = pd.read_csv(TABLE, comment="#", dtype=str, keep_default_na=False)
    df["_day"] = df.event_date.str.slice(0, 10)
    df = df.sort_values(["_day", "event_id"], ascending=[False, True], kind="mergesort").reset_index(drop=True)
    earlier = set()
    for path in EARLIER:
        earlier |= set(pd.read_csv(path, comment="#", dtype=str, keep_default_na=False).event_id)
    counts = df.source.value_counts().to_dict()
    q = quotas(counts)
    empty = (df.significance.str.strip() == "") & (df.sector.str.strip() == "") & (df.why.str.strip() == "")
    picked = []
    print(f"table rows {len(df)}; earlier audits' ids {len(earlier)}, of them in the table {df.event_id.isin(earlier).sum()}")
    for s in sorted(q, key=lambda s: -counts[s]):
        pool = df[(df.source == s) & ~df.event_id.isin(earlier)]
        scored, bare = list(pool.index[~empty[pool.index]]), list(pool.index[empty[pool.index]])
        allow = q[s] // STRIDE
        a = every_fifth(bare, allow, set())
        b = every_fifth(scored, q[s] - len(a), set())
        if len(a) + len(b) < q[s]:   # a list ran out: the rest from the other, at the same stride, after those taken
            more = every_fifth([r for r in bare if r not in a], q[s] - len(a) - len(b), set())
            a += more
        print(f"{s:22s} rows {counts[s]:5d} quota {q[s]:2d} scored taken {len(b):2d} model-empty taken {len(a):2d} "
              f"(pool: {len(scored)} scored, {len(bare)} model-empty)")
        picked += a + b
    sample = df.loc[sorted(picked)].copy()
    assert len(sample) == N and sample.event_id.is_unique, len(sample)
    out = []
    for i, (_, r) in enumerate(sample.iterrows(), 1):
        d = {"n": f"P{i:03d}"}
        d.update({c: r[c] for c in df.columns if c != "_day"})
        path = os.path.join(TEXTS, f"{r.fr_document_number}.txt") if r.fr_document_number else ""
        text = ""
        if path and os.path.exists(path):
            with open(path, encoding="utf-8", errors="replace") as f:
                text = f.read()
        d["printed_text_local_chars"] = len(text)
        d["printed_text_local"] = text[:CUT]
        out.append(d)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"wrote {OUT}: {len(out)} rows; model-empty {int(empty[sample.index].sum())}; "
          f"with a local printed text {sum(1 for d in out if d['printed_text_local'])}; "
          f"dates {sample._day.min()} to {sample._day.max()}")
    print(sample.groupby("source").size().to_string())
    print(sample.groupby("agency").size().to_string())


if __name__ == "__main__":
    main()
