"""Chain 805 (session 12410, window 1's reviewer walk): move merchant_revenue_monthly's codebook entry from the
cost_of_power note to cost_of_power_seller in site/data/codebook_methods.json, by hand, in build_docs.py's own format
(a full regeneration would also carry three unrelated changes: eia930_more_emissions, predict, predict_price)."""
import json
import sys

PATH = "site/data/codebook_methods.json"
raw = open(PATH, encoding="utf-8").read()
book = json.loads(raw)
again = json.dumps(dict(sorted(book.items())), ensure_ascii=False, separators=(",", ":")) + "\n"
if again != raw:
    sys.exit("the file does not round-trip in build_docs.py's format; not written")
cop = book["cost_of_power"]
moved = [e for e in cop if e["table"] == "merchant_revenue_monthly"]
if len(moved) != 1:
    sys.exit(f"expected one merchant_revenue_monthly entry under cost_of_power, found {len(moved)}")
book["cost_of_power"] = [e for e in cop if e["table"] != "merchant_revenue_monthly"]
seller = book.get("cost_of_power_seller", [])
seller.append(moved[0])
book["cost_of_power_seller"] = sorted(seller, key=lambda e: e["table"])
out = json.dumps(dict(sorted(book.items())), ensure_ascii=False, separators=(",", ":")) + "\n"
open(PATH, "w", encoding="utf-8", newline="\n").write(out)
print("moved; cost_of_power now", [e["table"] for e in book["cost_of_power"]], "; cost_of_power_seller", [e["table"] for e in book["cost_of_power_seller"]])
