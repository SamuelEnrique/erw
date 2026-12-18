"""Chain 940 (session 26023), eye read 19: the Exelon and NorthWestern rows of chain 900's readers not in eye read 17,
each printed with every place its figure and unit stand in the document's kept text. No request, no model.
    python -I runs/c940/eye_c900_prose.py TABLE_DIR"""
import csv, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.argv = [sys.argv[0], sys.argv[1], "C:/Users/Shared/Documents/erw-c940/runs/c940/eye19_unused"]
src = open("C:/Users/Shared/Documents/erw-c940/runs/c940/check_c900_cells.py", encoding="utf-8").read().split("num = lambda")[0]
src = src.replace('r["x_reader"].startswith(("runs/c900/sec_pipe/fe_pipeline.py", "runs/c900/pge_slides.py"))',
                  'r["x_slug"] in ("exelon", "northwestern") and not r["x_reader"].startswith("runs/c925/large_load_rows.py")')
ns = {"__name__": "eye19"}
exec(src, ns)
done = {r["event_id"] for r in csv.DictReader(open("C:/Users/Shared/Documents/erw-c940/runs/c940/eye17/kept_c900.csv", encoding="utf-8"))}
left = [r for r in ns["rows"] if r["event_id"] not in done]
print(len(left), "rows")
for i, r in enumerate(sorted(left, key=lambda r: (r["x_slug"], r["event_date"], -float(r["mw"]))), 1):
    s = ns["text"](r["source_url"])
    v = re.escape(r["x_value_as_written"])
    if re.fullmatch(r"\d{4,}", r["x_value_as_written"]):
        v = "(?:" + v + "|" + re.escape(f"{int(r['x_value_as_written']):,}") + ")"
    pat = r"(?<![\d.,$])" + v + r"\s*\+?\s*(?:GW|GWs|gigawatts|MW|MWs|megawatts)\b"
    hits = list(re.finditer(pat, s))
    print(f"\nP{i} {r['x_slug']} {r['event_date']} {r['parties']} st={r['x_state']} mw={r['mw']} [{r['x_qualifier']} {r['x_value_as_written']} {r['x_unit_as_written']}] {r['status']} y={r['x_service_year']} <{r['x_measure_words'][:90]}>")
    for m in hits[:2]:
        print("   ..." + s[max(0, m.start() - 230):m.end() + 110] + "...")
    if not hits:
        print("   (figure and unit not found together)")
