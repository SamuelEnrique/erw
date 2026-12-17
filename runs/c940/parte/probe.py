"""Chain 140 template, redirects capped at 5 (from session 2766, from session 2764, from session 2750, from session 2736, from session 2722, from session 2708, from session 2698, from session 2693, from session 2692, from session 2689, from session 2688, from session 2687, from session 2686, from session 2684, from session 2679, from session 2678, from session 2675, from session 2674, from session 2673, from session 2672, from session 2670, from session 2665, from session 2664, from session 2661, from session 2660, from session 2659, from session 2658, from session 2656, from session 2651, from session 2650, from session 2647, from session 2646, from session 2645, from session 2644, from session 2642, from session 2637, from session 2636, from session 2635, from session 2633, from session 2632, from session 2631, from session 2630, from session 2628, from session 2623, from session 2622, from session 2621, from session 2619, from session 2618, from session 2617, from session 2616, from session 2614, from session 2609, from session 2608, from session 2607, from session 2605, from session 2604, from session 2603, from session 2602, from session 2588, from session 2574, from session 2572, from session 2566, from session 2565, from session 2563, from session 2562, from session 2561, from session 2560, from session 2546, from session 2532, from session 2525, from session 2308, from session 2134's) (from session 980's probe.py): robots and files of one source. One GET a line, no retry, counted.

Usage: python runs/s666/probe.py LIST.csv     (columns: host_key,kind,method,url)
Writes runs/s666/probe.csv (one row a request) and keeps each body under runs/license_reads/s666/ (not in git).
"""
import csv, datetime as dt, hashlib, os, re, sys
import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import iso_prices as ip  # noqa: E402

UA = {"User-Agent": "Mozilla/5.0 (compatible; ERW-connector/0.1; +https://github.com/SamuelEnrique/erw)"}
KEEP = os.path.join(ROOT, "runs", "license_reads", "c940_parte")
OUT = os.path.join(os.path.dirname(__file__), "probe.csv")
CEILING = 165  # session 26023: raised from 60 for the states past Oregon, from 90 for the states past the list, then from 130 for the last eight (ME, NH, RI, HI, DE, DC, TN, AK; robots files first); chain 940 decisions, on the review page


def main(path):
    done = list(csv.DictReader(open(OUT, encoding="utf-8"))) if os.path.exists(OUT) else []
    todo = list(csv.DictReader(open(path, encoding="utf-8")))
    os.makedirs(KEEP, exist_ok=True)
    new = not os.path.exists(OUT)
    f = open(OUT, "a", encoding="utf-8", newline="")
    w = csv.DictWriter(f, fieldnames=["n", "host_key", "kind", "method", "url", "final_url", "at", "status", "bytes",
                                      "content_length", "content_type", "last_modified", "sha256", "outcome"], lineterminator="\n")
    if new:
        w.writeheader()
    n = len(done)
    for t in todo:
        if any(d["url"] == t["url"] and d["method"] == t["method"] for d in done):
            print("already asked:", t["url"]); continue
        if n >= CEILING:
            print("ceiling reached; not asked:", t["url"]); continue
        host = re.sub(r"^https?://", "", t["url"]).split("/")[0]
        if ip.paused_host(host):
            print("paused, not asked:", t["url"]); continue
        n += 1
        at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        row = dict(n=n, host_key=t["host_key"], kind=t["kind"], method=t["method"], url=t["url"], at=at)
        try:
            ses = requests.Session()
            ses.max_redirects = 5  # session 2766: a redirect loop cost about 31 requests under requests' default of 30
            r = ses.request(t["method"], t["url"], headers=UA, timeout=60, allow_redirects=True,
                            stream=t["method"] == "GET")
            body = r.content[:400_000_000] if t["method"] == "GET" else b""
            row.update(final_url=r.url, status=r.status_code, bytes=len(body),
                       content_length=r.headers.get("Content-Length", ""), content_type=r.headers.get("Content-Type", ""),
                       last_modified=r.headers.get("Last-Modified", ""), sha256=hashlib.sha256(body).hexdigest() if body else "",
                       outcome="read" if r.ok else f"HTTP {r.status_code}")
            if body:
                safe = re.sub(r"[^a-z0-9]+", "_", t["url"].lower())[-90:]
                open(os.path.join(KEEP, f"{n:02d}_{safe}.bin"), "wb").write(body)
        except Exception as exc:
            row.update(outcome=f"{type(exc).__name__}: {str(exc)[:150]}")
        w.writerow(row); f.flush()
        print(n, row.get("status"), row.get("content_length"), row["outcome"], t["url"])
    f.close()


if __name__ == "__main__":
    main(sys.argv[1])
