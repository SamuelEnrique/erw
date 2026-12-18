"""Chain 940 (session 26023): every row chain 900's FirstEnergy and PG&E readers gave, checked by machine against its
cell in the deck's own table, as kept in runs/c925/raw.
  FirstEnergy: "Data Center Demand - By State (MW) 2026F 2031F 2035F OH Contracted a b c Pipeline - d e Total ..." and
  the same line for FE; the row's state (or FE), stage (Contracted: under agreement; Pipeline: asked) and column year
  must give its figure.
  PG&E: "MWs <month year> <month year> Total ... <stage> a b ..."; the row's stage words and period (the column's month)
  must give its figure.
Rows the parser cannot place are listed for an eye read. Prints one line a row; no request, no model.
    python -I runs/c940/check_c900_cells.py TABLE_DIR"""
import calendar, csv, glob, gzip, html, os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
T = sys.argv[1]
RAW = os.path.join("C:/Users/Shared/Documents/erw-c940/runs/c925/raw")
rows = [r for r in csv.DictReader(ln for ln in open(os.path.join(T, "large_load_utility_filings.csv"), encoding="utf-8") if not ln.startswith("#"))
        if r["mw"] and r["x_reader"].startswith(("runs/c900/sec_pipe/fe_pipeline.py", "runs/c900/pge_slides.py"))]
cache = {}
def text(url):
    if url not in cache:
        m = re.search(r"/data/(\d+)/(\d+)/([^/]+)$", url)
        stem = m.group(3).replace("-", "_").split(".")[0]
        fs = [f for f in glob.glob(os.path.join(RAW, "*", f"*_{m.group(2)}_*")) if stem in os.path.basename(f)]
        b = (gzip.open(fs[0]).read() if fs[0].endswith(".gz") else open(fs[0], "rb").read()) if fs else b""
        cache[url] = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", b.decode("utf-8", "replace"))))
    return cache[url]
num = lambda x: int(x.replace(",", ""))
out = []
for r in rows:
    s, mw = text(r["source_url"]), int(float(r["mw"]))
    res = "not placed"
    if r["x_slug"] == "firstenergy" and r["x_measure_words"].startswith("cumulative data center demand"):
        st = re.search(r"\((OH|PA|MD|WV|NJ)\)", r["parties"])
        key = st.group(1) if st else "FE"
        hd = re.search(r"By State \(MW\) (\d{4})F (\d{4})F (\d{4})F", s)
        line = re.search(r"\b" + key + r" Contracted ([\d,]+) ([\d,]+) ([\d,]+) Pipeline - ([\d,]+) ([\d,]+) Total", s)
        if hd and line:
            years = [hd.group(i) for i in (1, 2, 3)]
            y = r["x_service_year"]
            if r["x_measure_words"].endswith("contracted"):
                want = num(line.group(1 + years.index(y))) if y in years else None
                stage_ok = r["status"] == "under agreement"
            else:
                want = num(line.group(3 + years.index(y))) if y in years[1:] else None
                stage_ok = r["status"] == "asked"
            res = "agrees" if want == mw and stage_ok else f"DIFFERS (cell {want}, stage ok {stage_ok}, year {y})"
        elif hd is None and key == "FE":
            res = "not placed (no state table in this deck)"
    elif r["x_slug"] == "pge":
        stage = r["x_measure_words"].split(", ", 1)[1]
        hd = re.search(r"MWs ([A-Z][a-z]+\.?) ?(\d{4})\d? ([A-Z][a-z]+\.?) ?(\d{4})\d? Total", s)
        line = re.search(re.escape(stage) + r" ([\d,]+) ([\d,]+)", s)
        if hd and line:
            def end(mon, yr):
                mon = mon.rstrip(".")
                k = next(i for i in range(1, 13) if calendar.month_name[i].startswith(mon) or calendar.month_abbr[i] == mon[:3])
                return f"{yr}-{k:02d}-{calendar.monthrange(int(yr), k)[1]:02d}"
            cols = [end(hd.group(1), hd.group(2)), end(hd.group(3), hd.group(4))]
            if r["x_period"] in cols:
                want = num(line.group(1 + cols.index(r["x_period"])))
                res = "agrees" if want == mw else f"DIFFERS (cell {want}, columns {cols})"
            else:
                res = f"not placed (period {r['x_period']}, columns {cols})"
    out.append((res, r))
    print(f"{res} | {r['x_slug']} {r['event_date']} {r['parties']} {r['mw']} {r['status']} y={r['x_service_year']} p={r['x_period']} <{r['x_measure_words'][:70]}>")
c = {}
for res, r in out:
    k = res.split(" (")[0]
    c[k] = c.get(k, 0) + 1
print("SUMMARY", len(out), "rows:", c)
