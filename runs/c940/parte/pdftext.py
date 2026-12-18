"""Chain 940, Part E: print a kept PDF's text (pdfplumber), whitespace folded. python -I pdftext.py FILE [CHARS]"""
import io, re, sys
import pdfplumber
with pdfplumber.open(sys.argv[1]) as pdf:
    t = "\n".join((p.extract_text() or "") for p in pdf.pages)
sys.stdout.reconfigure(encoding="utf-8")
print(re.sub(r"\s+", " ", t)[: int(sys.argv[2]) if len(sys.argv) > 2 else 4000])
