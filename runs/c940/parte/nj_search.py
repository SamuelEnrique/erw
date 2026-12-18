"""Chain 940, Part E (session 26017): New Jersey BPU's Public Document Search for one docket number, by its own form
(publicaccess.bpu.state.nj.us has no robots file; www.nj.gov's terms state a copyright and no reuse rule: figures held
internal, no text quoted). One GET of the form, one POST, then GETs of the pages named on the command line only, five
seconds apart; each request logged in runs/c940/parte/nj_requests.csv; bodies kept in runs/license_reads/c940_parte/nj/.
    python -I runs/c940/parte/nj_search.py search EO26080463
    python -I runs/c940/parte/nj_search.py get URL [URL ...]
"""
import csv, datetime as dt, hashlib, html, os, re, sys, time
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
KEEP = os.path.join(ROOT, "runs", "license_reads", "c940_parte", "nj")
LOG = os.path.join(HERE, "nj_requests.csv")
UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
BASE = "https://publicaccess.bpu.state.nj.us/"
CEILING = 40


def log_req(method, url, r, body):
    new = not os.path.exists(LOG)
    n = 0 if new else sum(1 for _ in open(LOG, encoding="utf-8")) - 1
    if n >= CEILING:
        raise SystemExit("ceiling reached")
    with open(LOG, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        if new:
            w.writerow(["n", "at", "method", "url", "status", "bytes", "content_type", "sha256", "kept"])
        sha = hashlib.sha256(body).hexdigest()
        name = f"{n + 1:02d}_{re.sub(r'[^a-z0-9]+', '_', url.lower())[-70:]}.bin"
        open(os.path.join(KEEP, name), "wb").write(body)
        w.writerow([n + 1, dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), method, url, r.status_code, len(body),
                    r.headers.get("Content-Type", ""), sha, name])
    print(n + 1, method, r.status_code, len(body), url)
    return name


def main():
    os.makedirs(KEEP, exist_ok=True)
    s = requests.Session()
    s.max_redirects = 5
    if sys.argv[1] == "search":
        r = s.get(BASE + "Search.aspx", headers=UA, timeout=60)
        log_req("GET", BASE + "Search.aspx", r, r.content)
        hidden = dict(re.findall(r'<input type="hidden" name="([^"]+)" id="[^"]*" value="([^"]*)"', r.text))
        hidden = {k: html.unescape(v) for k, v in hidden.items()}
        time.sleep(5)
        data = dict(hidden)
        data["ctl00$ContentPlaceHolder1$searchFilter$AdvanceCaseNumber"] = sys.argv[2]
        data["ctl00$ContentPlaceHolder1$searchFilter$btnAdvanceSearch"] = "Search"
        r = s.post(BASE + "Search.aspx", data=data, headers=UA, timeout=60)
        name = log_req("POST", BASE + "Search.aspx#case=" + sys.argv[2], r, r.content)
        for m in re.finditer(r'href="([^"]*(?:CaseSummary|DocumentHandler|Document)[^"]*)"[^>]*>([^<]{0,120})', r.text):
            print("  link:", html.unescape(m.group(1)), "|", m.group(2).strip())
    else:
        for i, u in enumerate(sys.argv[2:]):
            if i:
                time.sleep(5)
            r = s.get(u, headers=UA, timeout=120)
            log_req("GET", u, r, r.content)


if __name__ == "__main__":
    main()
