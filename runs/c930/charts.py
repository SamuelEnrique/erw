"""Chain 930, Part B: the files that reproduce every chart of a report this window's agent writer wrote.

The report gives each trend's chart block (a "Chart:" line naming the series id and a "Values" line with the values it
drew, long series shortened with "..."). For each trend this writes, through runs/c905/ready.py's write_chart (the same
code chain 906 used for the ready niches), chart_N.csv, chart_N.svg, chart_N.py and chart_N.do, runs the Python file
as a reader would, and checks every value the report shows against chart_N.csv. No model call.

Usage (THESIS_TABLE_OVER and OPENBLAS_NUM_THREADS=1 as for the packets):
  python runs/c930/charts.py --report docs/state/c930/reports/X.md --in-dir C:/Users/Shared/Documents/erw/warehouse/output
      --out docs/state/c930/reports/X_charts
"""
import argparse
import datetime as dt
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")


def load_ready():
    spec = importlib.util.spec_from_file_location("c905_ready", os.path.join(ROOT, "runs", "c905", "ready.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def trends_of(text):
    """[(n, title, series id, [(period, value)] shown)] from the report's Trends section."""
    out = []
    for m in re.finditer(r"^### (\d+)\. (.+?)\n(.*?)(?=^### |\n## )", text, re.S | re.M):
        body = m.group(3)
        sid = re.search(r"series id (\S+)", body)
        vals = re.search(r"^Values \(period: value\): (.+)$", body, re.M)
        shown = []
        if vals:
            for part in vals.group(1).split("; "):
                p, _, v = part.partition(": ")
                if p.strip() == "..." or not v:
                    continue
                shown.append((p.strip(), float(v.replace(",", ""))))
        if sid:
            out.append((int(m.group(1)), m.group(2).strip(), sid.group(1).rstrip("."), shown))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", required=True)
    ap.add_argument("--in-dir", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rd = load_ready()
    rd.TABLE_DIR = a.in_dir
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    rd.DAY = today
    text = open(a.report, encoding="utf-8").read()
    niche = re.search(r"^# (.+)$", text, re.M).group(1)
    run = re.search(r"^Run (\S+)", text, re.M).group(1)
    cat = {e["id"]: e for e in rd.sr.catalog(a.in_dir)}
    os.makedirs(a.out, exist_ok=True)
    L = [f"# {niche}: the files that reproduce every chart", "",
         f"Run {run}, written in chain 930 (lab-desktop window 2) by an agent of this session, not by the tool's writer. "
         f"Written by `runs/c930/charts.py` (through `runs/c905/ready.py`'s chart writer) on {today}, no model call.", ""]
    bad = 0
    for n, title, sid, shown in trends_of(text):
        e = cat.get(sid)
        if e is None:
            print(f"trend {n}: series {sid} is not in the catalog of {a.in_dir}")
            bad += 1
            continue
        pts, how, src = rd.write_chart(a.out, n, e, a.in_dir, today, title=title)
        got = {str(p)[:10]: float(v) for p, v in pts}
        # a yearly series is shown by its year alone (runs/c930/packet.py): 2003 is the period 2003-01-01
        key = lambda p: p[:10] if p[:10] in got else (f"{p}-01-01" if re.fullmatch(r"\d{4}", p) else p[:10])      # noqa: E731
        miss = [(p, v) for p, v in shown if key(p) not in got or abs(got[key(p)] - v) > max(0.51, abs(v) * 1e-9)]
        bad += bool(miss)
        L += [f"## Trend {n}: {title}", "", f"- Series `{sid}`: {len(pts)} values, {pts[0][0]} to {pts[-1][0]}", f"- {src}",
              f"- Files: `chart_{n}.csv`, `chart_{n}.svg`; {how}",
              f"- The {len(shown)} values the report shows and these: " + ("the same" if not miss else f"NOT THE SAME at {miss[:3]}"), ""]
        print(f"trend {n}: {len(pts)} values; {len(shown)} shown; {'same' if not miss else 'DIFFER ' + str(miss[:3])}")
    with open(os.path.join(a.out, "README.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
