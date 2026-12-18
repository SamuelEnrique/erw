"""Chain 940 (session 26023): the main text of a kept page (the <main> element, else the body), tags removed.
    python runs/c940/parte/main_text.py FILE [START_WORDS]"""
import html, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = open(sys.argv[1], "rb").read().decode("utf-8", "replace")
m = re.search(r"<main.*?</main>", t, re.S)
x = m.group(0) if m else t
x = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", x, flags=re.S)
x = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)))
if len(sys.argv) > 2 and sys.argv[2] in x:
    x = x[x.index(sys.argv[2]):]
print(x)
