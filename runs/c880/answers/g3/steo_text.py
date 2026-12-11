"""Extract text of the fetched STEO PDF (path as argv[1]) and print lines mentioning residential electricity price and the date."""
import sys
import pdfplumber

with pdfplumber.open(sys.argv[1]) as pdf:
    print("pages", len(pdf.pages))
    for i, page in enumerate(pdf.pages):
        t = page.extract_text() or ""
        for line in t.splitlines():
            low = line.lower()
            if i < 2 and ("release" in low or "2026" in low and "december" in low):
                print(i + 1, "|", line)
            if "residential" in low and ("cents" in low or "price" in low or "electric" in low):
                print(i + 1, "|", line)
