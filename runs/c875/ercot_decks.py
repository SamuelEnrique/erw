"""Chain 875: do ERCOT's TAC decks of July to November 2026, saved by the connector's run of 11 December 18:20 UTC,
carry the figures of the Large Load Interconnection Status Update? No request: the saved zips are read with the
connector's own functions (pages_of, is_status_update, rows_from). Prints, for each deck, whether the connector would
take it, and the figures its patterns find."""
import importlib.util
import os
import sys
import zipfile

RAW = sys.argv[1]
spec = importlib.util.spec_from_file_location("lls", os.path.join("warehouse", "connectors", "ercot_large_load_status.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

for f in sorted(os.listdir(RAW)):
    if not f.lower().endswith(".zip") or not m.ZIP.search(f):
        continue
    z = zipfile.ZipFile(os.path.join(RAW, f))
    for inner in z.namelist():
        if not inner.lower().endswith((".pdf", ".pptx")) or "2026" not in inner and "2026" not in f:
            continue
        pages = m.pages_of(inner, z.read(inner))
        name_ok = bool(m.DOC.search(inner))
        status = m.is_status_update(pages)
        text = " ".join(pages)
        hits = []
        for var, unit, rx, grp in m.FIGURES:
            for x in rx.finditer(text):
                hits.append((var, x.group(1), x.group(grp) if grp else ""))
        print(f"{f} | {inner} | name taken: {name_ok} | status update: {status} | pages {len(pages)}")
        print("   first page:", (pages[0] if pages else "")[:160].replace("\n", " "))
        for h in hits[:8]:
            print("   ", h)
