"""Print the sheet names and the top-left corner of each sheet of the AVERT RDF given as argv[1]."""
import sys
import openpyxl

wb = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
for ws in wb.worksheets:
    print("==", ws.title, ws.max_row, ws.max_column)
    for i, row in enumerate(ws.iter_rows(min_row=1, max_row=8, max_col=12, values_only=True)):
        print("  ", row)
