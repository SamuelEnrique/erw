"""Chain 910 reader: turn saved HTML pages into visible text files beside them.

Usage: python runs/c910/totext.py name1.html name2.html ...   (names inside runs/c910/pages)
Writes name.txt for each. Reads untrusted downloaded files: standard library only.
"""
import html
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = os.path.join(HERE, "pages")

SKIP = {"script", "style", "noscript", "svg", "template"}
BLOCK = {"p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "tr", "br", "section",
         "article", "header", "footer", "td", "th", "title", "a", "button", "span"}


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.skip = 0
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        if tag == "a":
            d = dict(attrs)
            if d.get("href"):
                self.links.append(d["href"])
        if tag == "meta":
            d = dict(attrs)
            key = d.get("name") or d.get("property") or ""
            if key in ("description", "og:description", "og:title") and d.get("content"):
                self.out.append("\n[meta %s] %s\n" % (key, d["content"]))
        if tag in BLOCK and tag not in ("a", "span"):
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP and self.skip:
            self.skip -= 1
        if tag in BLOCK and tag not in ("a", "span"):
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def main(names):
    for name in names:
        path = os.path.join(PAGES, name)
        with open(path, encoding="utf-8", errors="replace") as f:
            raw = f.read()
        p = Text()
        p.feed(raw)
        text = "".join(p.out)
        text = re.sub(r"[ \t\r\f\v]+", " ", text)
        text = re.sub(r"\n\s*\n+", "\n", text).strip()
        links = sorted(set(p.links))
        dest = os.path.splitext(path)[0] + ".txt"
        with open(dest, "w", encoding="utf-8") as f:
            f.write(text)
            f.write("\n\n==== LINKS ====\n")
            f.write("\n".join(links))
        print(name, len(raw), "->", len(text), "chars,", len(links), "links")


if __name__ == "__main__":
    main(sys.argv[1:])
