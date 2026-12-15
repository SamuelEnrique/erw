"""Chain 910 reader: write the text of a saved PDF (in runs/c910/pages) beside it as .txt.

Usage: python runs/c910/pdftext.py name.pdf
Tries pypdf, then PyPDF2, then pdfminer. Fails loudly if none is installed.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = os.path.join(HERE, "pages")


def extract(path):
    try:
        from pypdf import PdfReader
    except ImportError:
        try:
            from PyPDF2 import PdfReader
        except ImportError:
            PdfReader = None
    if PdfReader is not None:
        reader = PdfReader(path)
        return "\n\n".join((page.extract_text() or "") for page in reader.pages), len(reader.pages)
    from pdfminer.high_level import extract_text
    return extract_text(path), -1


def main(name):
    path = os.path.join(PAGES, name)
    text, pages = extract(path)
    dest = os.path.splitext(path)[0] + ".txt"
    with open(dest, "w", encoding="utf-8") as f:
        f.write(text)
    print(name, "pages:", pages, "chars:", len(text))


if __name__ == "__main__":
    main(sys.argv[1])
