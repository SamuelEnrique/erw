"""Find the blocks of the RDF's Data sheet: rows whose column H names a block, and the bin-edge rows near them."""
import sys
import openpyxl

wb = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
ws = wb["Data"]
prev = None
for i, row in enumerate(ws.iter_rows(min_row=1, max_row=16351, min_col=1, max_col=67, values_only=True), start=1):
    h = row[7]
    if isinstance(h, str) and (h.startswith("Data") or "Ozone" in h or "Load" in h or "Bin" in h):
        print(i, row[7:16])
    if i in (2, 3, 4, 5):
        print("row", i, row[7:22], "...", row[60:67])
    if i < 8770 and i > 8760:
        print("row", i, row[:7])
