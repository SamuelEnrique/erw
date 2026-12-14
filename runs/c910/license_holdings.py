"""Chain 910, session 23005 (part D): what the ERW holds of PJM, ISO-NE and NYISO, from the registers as committed.

Standard library only. No request, no model call. It reads four files of warehouse/metadata/
(license_verdicts.csv, license_status.csv, license_tables.csv, coverage.csv) and license_confirmations.csv,
and prints the counts that docs/reviews/*-permission-email.md and docs/state/c910/license_requests.md cite.

Run from the repository root, by name:
    .venv\\Scripts\\python.exe runs\\c910\\license_holdings.py

Each printed line starts with a label (H1, P1, ...) that the documents cite.

Rules, so that anyone can redo them:
- "Held" for a publisher: a row of license_status.csv whose status is "license needed" and whose publishers
  cell (split on ";") names the publisher.
- "Rows" is n_rows of the table's row in coverage.csv: the whole table, not the publisher's share of it.
  A table fed by several grids holds other publishers' rows too; the registers do not split them.
- "Own" tables: a held table whose name starts with the publisher's prefix (nyiso_, isone_).
- PJM's tables: the rows of license_tables.csv whose publishers cell names PJM, and beside them the rows of
  coverage.csv whose source_report names a "pjm:" report.
- The register's date is the day of the last commit that changed each file (git log).
"""
import csv
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
META = "warehouse/metadata"
PUBLISHERS = [("PJM", "pjm_"), ("ISO-NE", "isone_"), ("NYISO", "nyiso_")]


def rd(name):
    with open(os.path.join(ROOT, META, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def names(cell):
    return [p.strip() for p in (cell or "").split(";") if p.strip()]


def last_commit(name):
    out = subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%h %cI", "--", META + "/" + name],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stdout.strip()
    return out or "no commit found"


def num(s):
    try:
        return int(s)
    except (TypeError, ValueError):
        return None


def main():
    verdicts = rd("license_verdicts.csv")
    status = rd("license_status.csv")
    tables = rd("license_tables.csv")
    coverage = {r["table"]: r for r in rd("coverage.csv")}
    confirmations = rd("license_confirmations.csv")

    print("R0 registers as committed (short hash, commit time):")
    for name in ("coverage.csv", "license_status.csv", "license_verdicts.csv", "license_tables.csv",
                 "license_confirmations.csv"):
        print("R1 %s: %s" % (name, last_commit(name)))
    print("R2 coverage.csv: %d tables; license_status.csv: %d rows, %d of them 'license needed'" % (
        len(coverage), len(status), sum(1 for r in status if r["status"] == "license needed")))
    print("R3 license_status.csv: rows with a permission or a permission_ref written: %d" % sum(
        1 for r in status if (r["permission"] or "").strip() or (r["permission_ref"] or "").strip()))
    print()

    for pub, prefix in PUBLISHERS:
        print("=" * 70)
        print(pub)
        print("=" * 70)
        for r in verdicts:
            if r["key"] == pub:
                print("V1 %s read: %s" % (pub, r["read"]))
                print("V2 %s sentence: %s" % (pub, r["sentence"]))
                print("V3 %s verdict: %s | if_commercial: %s" % (pub, r["verdict"], r["if_commercial"]))
                print("V4 %s contact cell: [%s]" % (pub, r["contact"]))
                print("V5 %s price cell: [%s]" % (pub, r["price"]))
                print("V6 %s note: %s" % (pub, r["note"]))
        for r in confirmations:
            if r["key"] == pub:
                print("V7 %s confirmation: read %s at %s, sentence %s, session %s" % (
                    pub, r["read"], r["read_at"], r["sentence"], r["session"]))

        held = [r for r in status if r["status"] == "license needed" and pub in names(r["publishers"])]
        print("H1 %s: %d tables held as 'license needed' in license_status.csv" % (pub, len(held)))
        if held:
            days = sorted(set(r["from"] for r in held))
            print("H2 %s: held from %s; permission recorded in %d rows" % (
                pub, ", ".join(days), sum(1 for r in held if (r["permission"] or "").strip())))
            own = [r for r in held if r["table"].startswith(prefix)]
            only = [r for r in held if names(r["publishers"]) == [pub]]
            total = 0
            missing = []
            own_total = 0
            for r in held:
                c = coverage.get(r["table"])
                n = num(c["n_rows"]) if c else None
                if n is None:
                    missing.append(r["table"])
                else:
                    total += n
                    if r in own:
                        own_total += n
            print("H3 %s: %d own tables (name starts %s), %d rows in coverage.csv" % (
                pub, len(own), prefix, own_total))
            print("H4 %s: %d tables where it is the only publisher that asks: %s" % (
                pub, len(only), ", ".join(r["table"] for r in only)))
            print("H5 %s: all %d held tables, %d rows in coverage.csv (whole tables, other publishers' rows "
                  "included); not in coverage.csv: %s" % (pub, len(held), total, ", ".join(missing) or "none"))
            print("H6 %s: table | rows (coverage.csv) | flag (coverage.csv) | newest observation | "
                  "publishers that ask" % pub)
            for r in held:
                c = coverage.get(r["table"])
                if c:
                    print("H7   %s | %s | %s | %s | %s" % (
                        r["table"], c["n_rows"], c["license"], c["ts_max"], "; ".join(names(r["publishers"]))))
                else:
                    print("H7   %s | not in coverage.csv | | | %s" % (
                        r["table"], "; ".join(names(r["publishers"]))))
            print("H8 %s: names only: %s" % (pub, ", ".join(r["table"] for r in held)))

        mine = [r for r in tables if pub in names(r["publishers"])]
        print("P1 %s: %d tables name it as a publisher in license_tables.csv" % (pub, len(mine)))
        flags = {}
        for r in mine:
            c = coverage.get(r["table"])
            flag = c["license"] if c else "not in coverage.csv"
            flags.setdefault(flag, []).append(r["table"])
        for flag in sorted(flags):
            print("P2 %s: %d flagged %s" % (pub, len(flags[flag]), flag))
        internal = flags.get("internal", [])
        if internal:
            print("P3 %s: the internal ones, table | rows | newest observation | source_report | last_run" % pub)
            for t in internal:
                c = coverage[t]
                print("P4   %s | %s | %s | %s | %s" % (t, c["n_rows"], c["ts_max"], c["source_report"],
                                                       c["last_run"]))
        report = [c for c in coverage.values() if (pub.lower().replace("-", "") + ":") in c["source_report"]]
        print("P5 %s: %d tables of coverage.csv whose source_report names a '%s:' report" % (
            pub, len(report), pub.lower().replace("-", "")))
        for c in report:
            print("P6   %s | %s rows | %s | %s | last_run %s" % (
                c["table"], c["n_rows"], c["license"], c["source_report"], c["last_run"]))
        print()


if __name__ == "__main__":
    main()
