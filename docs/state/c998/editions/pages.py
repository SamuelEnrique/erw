"""Chain 998 (session 42110): a short edition printed, and its pages counted.

    pages.py NAME.md [--most 7]     -> runs/c998/editions/NAME.html and NAME.pdf (US Letter, margins of 0.8 inch, 10.5 point text, sources at 8 point in two columns)
Exit 0 when the pages are at most --most. The file is private to this machine (runs/ is not in git); the print is by the local Chrome, no page of the web is opened."""
import argparse
import html
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe"
CSS = """@page{size:Letter;margin:.8in}*{box-sizing:border-box}body{font:10.5pt/1.42 Georgia,serif;color:#2E2D29;margin:0}
h1{font-size:19pt;line-height:1.2;margin:0 0 6pt}h2{font-size:13pt;line-height:1.25;margin:15pt 0 5pt;color:#8C1515;break-after:avoid}h3{font-size:11pt;margin:10pt 0 3pt;break-after:avoid}
p{margin:0 0 6pt}ol,ul{margin:0 0 6pt;padding-left:16pt}li{margin:0 0 4pt}.id{font-size:7pt;color:#6b6a64;vertical-align:2pt}
table{border-collapse:collapse;width:100%;margin:4pt 0 8pt;font-size:8.8pt;line-height:1.28}th{text-align:left;border-bottom:1pt solid #2E2D29;padding:3pt 6pt 3pt 0;vertical-align:bottom}
td{border-bottom:.5pt solid #d5d0c0;padding:3pt 6pt 3pt 0;vertical-align:top}tr{break-inside:avoid}.src{columns:2;column-gap:16pt;font-size:7.6pt;line-height:1.3}.src p{margin:0 0 2.5pt;overflow-wrap:anywhere}"""


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", s)
    return re.sub(r"\[((?:a|[ST]\d+)(?:, (?:a|[ST]\d+))*)\]", r'<span class="id">\1</span>', s)


def page(md):
    out, rows, kind, src = [], [], None, False

    def close():
        nonlocal rows, kind
        if kind == "table":
            body = [r for r in rows if not re.fullmatch(r"\|[\s:|-]+\|", r)]
            cells = [[c.strip() for c in re.split(r"(?<!\\)\|", r.strip().strip("|"))] for r in body]
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in cells[0]) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in cells[1:]) + "</tbody></table>")
        elif kind:
            out.append(f"<{kind}>" + "".join(f"<li>{inline(r)}</li>" for r in rows) + f"</{kind}>")
        rows, kind = [], None

    for line in md.split("\n"):
        s = line.strip()
        k = "table" if s.startswith("|") else "ol" if re.match(r"\d+\. ", s) else "ul" if s.startswith("- ") else None
        if k != kind:
            close()
        if k:
            kind = k
            rows.append(s if k == "table" else re.sub(r"^(\d+\.|-) ", "", s))
        elif re.match(r"#{1,3} ", s):
            n = len(s) - len(s.lstrip("#"))
            out.append(f"<h{n}>{inline(s[n + 1:])}</h{n}>")
            if s == "## Sources":
                src = True
                out.append('<div class="src">')
        elif s:
            out.append(f"<p>{inline(s)}</p>")
    close()
    return f'<!doctype html><html lang="en"><meta charset="utf-8"><title>edition</title><style>{CSS}</style><body>' + "\n".join(out) + ("</div>" if src else "") + "</body></html>"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--most", type=int, default=7)
    a = ap.parse_args()
    with open(a.file, encoding="utf-8") as f:
        md = f.read()
    d = os.path.join(ROOT, "runs", "c998", "editions")
    os.makedirs(d, exist_ok=True)
    name = os.path.splitext(os.path.basename(a.file))[0]
    h, p = os.path.join(d, name + ".html"), os.path.join(d, name + ".pdf")
    with open(h, "w", encoding="utf-8", newline="\n") as f:
        f.write(page(md))
    if os.path.exists(p):
        os.remove(p)      # its own print of before: an old one must not be counted
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={t}", "--no-pdf-header-footer", f"--print-to-pdf={p}", "file:///" + h.replace(os.sep, "/")], capture_output=True, timeout=60)
    if not os.path.exists(p):
        print("Chrome printed nothing; the pages were not counted")
        sys.exit(2)
    with open(p, "rb") as f:
        n = len(re.findall(rb"/Type\s*/Page(?![s\w])", f.read()))
    body = md.split("## Sources")[0]
    print(f"{name}: {n} pages, {len(body.split())} words before the sources, {len(re.findall(r'(?m)^- S|^S', md.split('## Sources')[-1]))} source lines; {p}")
    sys.exit(0 if 0 < n <= a.most else 1)
