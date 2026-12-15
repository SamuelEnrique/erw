"""Chain 910 (session 23001): a dry run, on the 106 sampled deals only, of the rules that today's code holds and no
model is needed for (warehouse/deals/fields.py and deal_parties.py), applied to the STORED rows with their evidence
and their stories' words. Nothing is written to a table. For each fault class of the reader's CSV it counts the faults
the rule's answer would remove, and the values the reader graded ok that the rule would change.
Run from the repository root: .venv\\Scripts\\python.exe runs/c910/deals_reread_refinish.py
"""
import importlib.util, json, re
import pandas as pd

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

F = load("c910_deal_fields", "warehouse/deals/fields.py")
P = load("c910_deal_parties", "warehouse/deals/deal_parties.py")
g = pd.read_csv("docs/reviews/extraction-read-2026-12-14/deals_106.csv", dtype=str, keep_default_na=False).set_index("n")
draw = json.load(open("runs/c910/deals_reread.json", encoding="utf-8"))["deals"]
MONEY = re.compile(r"(?:US)?\$\s?\d[\d,.]*\s?(?:billion|bn|million|mn|MM|B|M)\b", re.I)

rows = []
for d in draw:
    t = d["today"]
    n = d["n"]
    evs = [e["evidence"] for e in d["evidence"] if e["evidence"]]
    ev = " ".join(evs)
    raw = " ".join((s.get("title", "") + " " + s.get("summary", "")) for s in d["stories"])
    row = {"deal_type": t["deal_type"], "asset": t["asset"], "technology": t["technology"], "buyer": t["buyer"],
           "seller": t["seller"], "other_parties": [p for p in t["other_parties"].split(";") if p], "kind": ""}
    out = {"n": n}
    # kind: the row read again with its evidence and its stories (kind_of)
    k, kb = F.kind_of({**row, "evidence": ev}, raw)
    out["kind_stored"], out["kind_rule"], out["kind_basis"] = t["kind"], k, kb
    # stage from the deal's own words, where status and stage are both empty
    st = ""
    if not t["status"] and not t["stage"]:
        for e in evs:
            st, span = F.stage_from_words(e)
            if st:
                st = f"{st} ({span})"
                break
    out["stage_rule"] = st
    # country from the words, where state and country are both empty
    c = ""
    if not t["country"] and not t["state"]:
        c, span = F.country_of(raw)
        c = f"{c} ({span})" if c else ""
    out["country_rule"] = c
    # the AI tag by the rule
    ai, basis = F.ai_of(row, raw)
    out["ai_stored"], out["ai_rule"], out["ai_basis"] = t["ai_power"], str(ai), basis
    # a contract's sum that is another thing's; a sum stated in US dollars beside another currency
    other = ""
    if t["dollars"]:
        for span in MONEY.findall(raw):
            other = F.sum_of_other(t["deal_type"], span, raw)
            if other:
                other = " ".join(other.split())
                break
    out["sum_of_other"] = other
    usd = ""
    if not t["dollars"]:
        for e in evs:
            v, span = F.usd_stated(e)
            if v is not None:
                usd = f"{v:g} ({span})"
                break
    out["usd_stated"] = usd
    # not a deal: a project led, talks with one party, two governments; a party the words do not name
    why = []
    for e in evs:
        led = F.project_led({**row, "evidence": e})
        talks = F.one_party_talks({**row, "evidence": e})
        if led:
            why.append(f"project_led: {led}")
        if talks:
            why.append(f"one_party_talks: {talks}")
    f = P.fault(row, raw)
    if f:
        why.append("fault: two governments")
    if not F.named_party(row, raw):
        why.append("named_party: none")
    out["not_kept"] = "; ".join(dict.fromkeys(why))
    out["unnamed_roles"] = ";".join(P.unnamed(row, raw))
    cp = None
    for e in evs:
        cp = cp or F.credit_parties({**row, "evidence": e})
    out["credit_parties"] = f"buyer {cp[0]}, seller {cp[1]}" if cp else ""
    rows.append(out)

r = pd.DataFrame(rows).set_index("n")
j = g.join(r)
deal = j.not_a_deal != "1"
print("the 106 stored rows read again by today's rules, no model (a dry run; no table written)\n")

TOTAL = {"removed": 0, "changed_ok": 0}
def line(name, fault, mended, harmed=None):
    TOTAL["removed"] += int((fault & mended).sum())
    TOTAL["changed_ok"] += int(harmed.sum()) if harmed is not None else 0
    s = f"{name}: {int(fault.sum())} faults today, the rule's answer removes {int((fault & mended).sum())}"
    s += " (" + ", ".join(j.index[fault & mended]) + ")" if (fault & mended).any() else ""
    if harmed is not None:
        s += f"; it would change {int(harmed.sum())} values the reader graded ok"
        s += " (" + ", ".join(j.index[harmed]) + ")" if harmed.any() else ""
    print(s)

kind_fault = (j.kind_ok == "0") & deal
line("kind (fields.kind_of with the evidence and the stories)", kind_fault, j.kind_rule == j.kind,
     (j.kind_ok == "1") & (j.kind_rule != j.kind_stored))
line("status missed (fields.stage_from_words)", j.status == "missed", j.stage_rule != "",
     (j.status != "missed") & (j.stage_rule != ""))
line("place missed (fields.country_of)", j.place == "missed", j.country_rule != "",
     (j.place != "missed") & (j.country_rule != ""))
line("AI-power tag wrong (fields.ai_of)", j.ai_power == "wrong", j.ai_rule != j.ai_stored,
     (j.ai_power == "ok") & (j.ai_rule != j.ai_stored))
line("USD wrong (fields.sum_of_other)", j.usd.isin(["wrong", "invented"]), j.sum_of_other != "",
     (j.usd == "ok") & (j.sum_of_other != ""))
line("USD missed (fields.usd_stated)", j.usd == "missed", j.usd_stated != "", (j.usd != "missed") & (j.usd_stated != ""))
line("not a deal (fields.project_led, one_party_talks, named_party; deal_parties.fault)", j.not_a_deal == "1",
     j.not_kept != "", (j.not_a_deal == "0") & (j.not_kept != ""))
line("a party a description (deal_parties.unnamed: the role is emptied)", j.party == "unnamed", j.unnamed_roles != "",
     (j.party == "ok") & (j.unnamed_roles != ""))
line("credit provider as buyer (fields.credit_parties)", j.credit_parties != "", j.credit_parties != "")

print(f"in all: {TOTAL['removed']} fault marks removed; {TOTAL['changed_ok']} values the reader graded ok changed")
print("\nper row, where a rule's answer differs from the stored value:")
for n, x in j.iterrows():
    bits = []
    if x.kind_rule != x.kind_stored:
        bits.append(f"kind {x.kind_stored} -> {x.kind_rule} [{x.kind_basis}] (reader: {x.kind}, kind_ok {x.kind_ok})")
    if x.stage_rule:
        bits.append(f"stage -> {x.stage_rule} (reader: status {x.status})")
    if x.country_rule:
        bits.append(f"country -> {x.country_rule} (reader: place {x.place})")
    if x.ai_rule != x.ai_stored:
        bits.append(f"ai_power {x.ai_stored} -> {x.ai_rule} [{x.ai_basis}] (reader: {x.ai_power})")
    if x.sum_of_other:
        bits.append(f"dollars not the deal's: {x.sum_of_other} (reader: usd {x.usd})")
    if x.usd_stated:
        bits.append(f"dollars -> {x.usd_stated} (reader: usd {x.usd})")
    if x.not_kept:
        bits.append(f"not kept: {x.not_kept} (reader: not_a_deal {x.not_a_deal})")
    if x.unnamed_roles:
        bits.append(f"role emptied: {x.unnamed_roles} (reader: party {x.party})")
    if x.credit_parties:
        bits.append(f"credit: {x.credit_parties}")
    if bits:
        print(f"{n}: " + " | ".join(bits))
