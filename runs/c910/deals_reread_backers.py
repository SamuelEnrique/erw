"""Chain 910 (session 23001): for the six rows graded "a party wrong" today, whether the party that is not one
(a backer, a shareholder, a rival bidder, another deal's name, a payer stored as seller) is in the directory
deal_counterparties.csv with that deal's event_id. Reads only.
Run from the repository root: .venv\\Scripts\\python.exe runs/c910/deals_reread_backers.py
"""
import pandas as pd

c = pd.read_csv("warehouse/output/deal_counterparties.csv", comment="#", dtype=str, low_memory=False).fillna("")
g = pd.read_csv("docs/reviews/extraction-read-2026-12-14/deals_106.csv", dtype=str, keep_default_na=False)
WHO = {"D038": "Blackstone", "D039": "Infratil", "D046": "Meta", "D070": "Nvidia", "D092": "Vital", "D103": "DNO"}
print("directory rows:", len(c))
n_in = 0
for r in g[g.party == "wrong"].itertuples():
    who = WHO[r.n]
    hit = c[c.event_ids.str.split(";").apply(lambda ids: r.event_id in ids)]
    names = sorted(hit.name)
    inside = any(who.lower() in x.lower() for x in names)
    n_in += inside
    print(f"{r.n} {r.event_id}: counterparties of this deal in the directory: {names}; {who} among them: {inside}")
print("rows where the party that is not one is a counterparty of the deal in the directory:", n_in, "of", (g.party == "wrong").sum())
