"""Chain 900, part E (session 21036): fetch named EDGAR files once each through sec_edgar.py's client, keep them under
runs/c900/sec_pipe/raw/ (not in git), and print the sentences around a phrase.
    python -I runs/c900/sec_pipe/fetch_one.py "<phrase regex>" URL [URL ...]
"""
import html
import importlib.util
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw")
os.makedirs(RAW, exist_ok=True)
spec = importlib.util.spec_from_file_location("sec_c900", os.path.join(ROOT, "warehouse", "connectors", "sec_edgar.py"))
sec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sec)
c = None
phrase = sys.argv[1]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # -I ignores PYTHONIOENCODING
_out = sys.stdout.write
sys.stdout.write = lambda x, _w=_out: _w(x.replace(chr(0x2014), "-"))  # _nodash: the repository holds no em dash; a filing's is printed as a hyphen
for url in sys.argv[2:]:
    p = os.path.join(RAW, re.sub(r"[^A-Za-z0-9.]+", "_", url.split("/data/")[-1]))
    if not os.path.exists(p):
        c = c or sec.Client(print)
        r = c.get(url)
        print(f"{url}: HTTP {r.status_code}, {len(r.content)} bytes")
        if r.status_code != 200:
            continue
        open(p, "wb").write(r.content)
    t = open(p, "rb").read().decode("utf-8", "replace")
    t = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", " ", t)
    x = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    hits = [m.group(0) for m in re.finditer(r"[^.]{0,260}(" + phrase + r")[^.]{0,260}\.", x, re.I)]
    print(f"== {os.path.basename(p)}: {len(hits)} sentences")
    for h in hits[:12]:
        print("   -", h.strip()[:520])
print(f"requests: {c.n if c else 0}")
