"""Chain 930: what the tool's assembly (run.py market_report, the SEC list of tickers rules) would set for each company of
an agent-written report's Companies table. No model call; reads the newest SEC list beside the tables of --in-dir.

Usage: python runs/c930/sec_check.py --report docs/state/c930/reports/X.md --in-dir C:/Users/Shared/Documents/erw/warehouse/output
"""
import argparse
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import run as rn  # noqa: E402


def companies(path):
    rows, on = [], False
    for line in open(path, encoding="utf-8"):
        if line.startswith("## "):
            on = line.strip() == "## Companies"
            continue
        if on and line.startswith("| ") and not line.startswith("| Company") and not line.startswith("|---"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append(cells)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", required=True)
    ap.add_argument("--in-dir", required=True)
    a = ap.parse_args()
    rn.TABLE_DIR = rn.tb.TABLE_DIR = os.path.abspath(a.in_dir)
    sec = rn.tb.sec_listed()
    print(f"SEC list entries: {len(sec)}")
    for cells in companies(a.report):
        name, ticker, status = cells[0], cells[1], cells[2]
        keys = rn.tb.corp_keys(re.sub(r"\(.*?\)", " ", name))
        hit = next((sec[k] for k in sorted(keys) if k in sec), "")
        how = "exact"
        if not hit:
            for k in keys:
                starts = [s for s in sec if s.startswith(k + " ") and set(s[len(k):].split()) <= rn._GENERAL_WORDS] if len(k) >= 6 else []
                if len(starts) == 1:
                    hit, how = sec[starts[0]], f"begins ({starts[0]})"
        util = rn.operating_utility(name)
        gov = bool(keys & rn._GOVERNMENT)
        print(f"{name} | written: {ticker or '-'} {status} | SEC: {hit or 'none'}{' (' + how + ')' if hit else ''}"
              f"{' | operating utility: the SEC listing is not taken' if util and hit else ''}{' | Government' if gov else ''}")


if __name__ == "__main__":
    main()
