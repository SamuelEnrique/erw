"""Chain 805 (s14505, part D): a read of the review list (scanner_drafts): how many deep drafts carry the statistics
block chain 795 landed on 29 November, and what it says of each. A read only; nothing is written to the database.
Writes d11_cards.csv (draft id, state, has block, step, break year, p, q, claims tested and passed as the block says)."""
import csv
import io
import collections

import psycopg
from dotenv import dotenv_values

ENV = dotenv_values("C:/Users/Shared/Documents/erw/.env")
W = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
con = psycopg.connect(ENV["SUPABASE_DB_URL"])
cur = con.cursor()
cur.execute("select column_name from information_schema.columns where table_name = 'scanner_drafts' order by ordinal_position")
print("columns:", [r[0] for r in cur.fetchall()])
cur.execute("select id, state, card -> 'statistics' from scanner_drafts where id like 'scan-deep-%'")
rows = cur.fetchall()
print("deep drafts in the review list:", len(rows), collections.Counter(r[1] for r in rows).most_common())
out = []
keys = collections.Counter()
for i, state, st in rows:
    if not st:
        out.append([i, state, "no", "", "", "", "", "", ""])
        continue
    keys.update(st.keys())
    rd = st.get("round") or {}
    keys.update("round." + k for k in rd)
    sh = st.get("shape") or {}
    out.append([i, state, "yes", "yes" if sh.get("step_better") else ("no" if sh else "not held"), sh.get("break_year", ""), rd.get("p_trend", ""), rd.get("q_value", rd.get("q", "")),
                rd.get("claims", rd.get("tested", "")), rd.get("passed", "")])
print("with the block:", sum(1 for r in out if r[2] == "yes"), "by state:", collections.Counter((r[1], r[2]) for r in out).most_common())
print("keys:", keys.most_common())
print("step:", collections.Counter(r[3] for r in out).most_common())
one = next((st for _, _, st in rows if st), None)
print("one block:", str(one)[:900])
with io.open(W + "d11_cards.csv", "w", encoding="utf-8", newline="") as f:
    f.write("# Chain 805 (s14505, part D): the statistics block on the deep drafts of the review list (scanner_drafts), read " + __import__("datetime").datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ") + chr(10))
    w = csv.writer(f, lineterminator=chr(10))
    w.writerow(["draft_id", "state", "has_block", "step", "break_year", "p_trend", "q_value", "claims", "passed"])
    w.writerows(sorted(out))
con.close()
