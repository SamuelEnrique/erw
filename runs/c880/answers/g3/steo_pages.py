"""Print full text of chosen pages of the fetched STEO PDF: argv[1] path, argv[2:] page numbers (1-based)."""
import sys
import pdfplumber

with pdfplumber.open(sys.argv[1]) as pdf:
    for n in sys.argv[2:]:
        print("===== page", n)
        print(pdf.pages[int(n) - 1].extract_text())
