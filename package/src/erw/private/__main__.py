"""python -m erw.private: the private workspace from a shell (chain 915).

    python -m erw.private init [FOLDER]
    python -m erw.private check FILE
    python -m erw.private add FILE --label home --kind bills --state TX
    python -m erw.private add FILE --label home --kind meter --tz America/Chicago
    python -m erw.private add FILE --label home --kind terms [--from 2026-01-01]
    python -m erw.private add FILE --label fleet --kind standard
    python -m erw.private pull TABLE [--start 2024-01-01] [--from-file COPY.csv]
    python -m erw.private bills --label home [--sector RES] [--hub ercot:HB_NORTH]
    python -m erw.private battery --label home [--battery-kw 5 --battery-kwh 13.5] [--round-trip 86]
    python -m erw.private load --label site1 [--mw 50 --price 41.5 --share 60] [--hub ercot:HB_NORTH]
    python -m erw.private meter --label home [--hub ercot:HB_NORTH]
    python -m erw.private large --label site1 [--hub ercot:HB_NORTH]     (a meter and terms under one label)
    python -m erw.private add FILE --label bess1 --kind statements --tz America/Chicago --state TX
    python -m erw.private revenue --label bess1 --node ADL_RN [--hub ercot:HB_NORTH]   (a battery's statements)
    python -m erw.private list

Every command but init takes --workspace FOLDER (default: ERW_PRIVATE_DIR, else erw-private in the home folder).
Exit 0 done, 1 refused (the message says what to change), 2 a file that cannot be read or a wrong command line.

Only `pull` opens a connection (without --from-file). What a command prints holds no value of the reader's but the
answer of a run, which is printed to the screen and written inside the workspace, and nowhere else.
"""

from __future__ import annotations

import argparse
import sys

from .. import ownfile
from . import PrivateFileRefused, PrivateRunLeak, PrivateWorkspaceRefused, Workspace, add, check
from .run import PrivateRunRefused


def _parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="python -m erw.private",
                                description="A reader's own files beside public ERW tables, on this machine only.")
    sub = p.add_subparsers(dest="command", required=True)

    def ws_arg(s):
        s.add_argument("--workspace", default=None, help="the workspace folder (default: ERW_PRIVATE_DIR, else "
                                                         "erw-private in the home folder)")
        return s

    s = sub.add_parser("init", help="make the workspace")
    s.add_argument("folder", nargs="?", default=None)
    s = sub.add_parser("check", help="say whether a file fits the ERW standard, and its shape; nothing is written")
    s.add_argument("file")
    s = ws_arg(sub.add_parser("add", help="type one of your files into the workspace"))
    s.add_argument("file")
    s.add_argument("--label", required=True)
    s.add_argument("--kind", required=True, choices=["bills", "meter", "terms", "statements", "standard"])
    s.add_argument("--state", default=None)
    s.add_argument("--tz", default=None)
    s.add_argument("--from", dest="start", default=None)
    s.add_argument("--ambiguous", default="infer", choices=["infer", "first", "second"])
    s.add_argument("--replace", action="store_true")
    s = ws_arg(sub.add_parser("pull", help="copy a public ERW table into the workspace (the one step with a connection)"))
    s.add_argument("table")
    s.add_argument("--start", default=None)
    s.add_argument("--end", default=None)
    s.add_argument("--backend", default=None)
    s.add_argument("--from-file", default=None)
    s = ws_arg(sub.add_parser("bills", help="your bills beside the retail and wholesale prices held (sealed)"))
    s.add_argument("--label", required=True)
    s.add_argument("--sector", default="RES")
    s.add_argument("--hub", default=None)
    s = ws_arg(sub.add_parser("battery", help="what a battery saves you, on your terms and meter (sealed)"))
    s.add_argument("--label", required=True)
    s.add_argument("--battery-kw", type=float, default=None)
    s.add_argument("--battery-kwh", type=float, default=None)
    s.add_argument("--round-trip", type=float, default=None)
    s = ws_arg(sub.add_parser("load", help="a flat load at the hub's price beside your contract (sealed)"))
    s.add_argument("--label", required=True)
    s.add_argument("--mw", type=float, default=None)
    s.add_argument("--price", type=float, default=None)
    s.add_argument("--share", type=float, default=None)
    s.add_argument("--hub", default=None)
    s = ws_arg(sub.add_parser("meter", help="your meter's intervals at the hub's interval price (sealed)"))
    s.add_argument("--label", required=True)
    s.add_argument("--hub", default=None)
    s = ws_arg(sub.add_parser("large", help="a large load's intervals on its contract, beside the hub's price, the "
                                            "grid's two carbon rates and the waits to connect (sealed)"))
    s.add_argument("--label", required=True)
    s.add_argument("--hub", default=None)
    s = ws_arg(sub.add_parser("revenue", help="a battery's statements beside its settlement point's and the hub's "
                                              "prices, the services' prices and the grid's two carbon rates (sealed)"))
    s.add_argument("--label", required=True)
    s.add_argument("--node", required=True)
    s.add_argument("--hub", default=None)
    ws_arg(sub.add_parser("list", help="what the workspace holds"))
    return p


def main(argv=None) -> int:
    try:
        args = _parser().parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code else 0
    try:
        if args.command == "init":
            ws = Workspace.create(args.folder)
            print(f"The private workspace is {ws.root}. Nothing in it is sent anywhere by the erw package.")
            return 0
        if args.command == "check":
            report = check(args.file)
            print(report)
            return 0 if report["fits"] else 1
        ws = Workspace.open(args.workspace)
        if args.command == "add":
            r = add(ws, args.file, label=args.label, kind=args.kind, state=args.state, tz=args.tz, start=args.start,
                    ambiguous=args.ambiguous, replace=args.replace)
            rows = "1 row" if r["rows"] == 1 else f"{r['rows']} rows"
            print(f"Typed as {r['shape']}: private/{r['table']}.csv, {rows} ({r['summary']}). Every row carries "
                  "source, retrieved_at and x_license private.")
            print(ownfile.SENT)
        elif args.command == "pull":
            from .public import pull
            r = pull(ws, args.table, start=args.start, end=args.end, backend=args.backend, from_file=args.from_file)
            print(f"Copied: public/{r['table']}.csv, {r['rows']} rows. {r['version_line']}")
        elif args.command == "bills":
            from .run import run_bills
            r = run_bills(ws, args.label, sector=args.sector, hub=args.hub)
            print(r["answer"])
            print(f"Written to {r['folder']}")
        elif args.command == "battery":
            from .run import run_battery
            r = run_battery(ws, args.label, battery_kw=args.battery_kw, battery_kwh=args.battery_kwh,
                            round_trip=args.round_trip)
            print(r["answer"])
            print(f"Written to {r['folder']}")
        elif args.command == "load":
            from .load import run_load
            r = run_load(ws, args.label, mw=args.mw, price=args.price, share=args.share, hub=args.hub)
            print(r["answer"])
            print(f"Written to {r['folder']}")
        elif args.command == "meter":
            from .meter import run_meter
            r = run_meter(ws, args.label, hub=args.hub)
            print(r["answer"])
            print(f"Written to {r['folder']}")
        elif args.command == "large":
            from .large import run_large
            r = run_large(ws, args.label, hub=args.hub)
            print(r["answer"])
            print(f"Written to {r['folder']}")
        elif args.command == "revenue":
            from .revenue import run_revenue
            r = run_revenue(ws, args.label, node=args.node, hub=args.hub)
            print(r["answer"])
            print(f"Written to {r['folder']}")
        else:
            print(f"The private workspace {ws.root}")
            for side in ("private", "public"):
                names = ws.tables(side)
                print(f"{side}: {', '.join(names) if names else 'nothing yet'}")
            runs = sorted(p.name for p in ws.runs.iterdir() if p.is_dir())
            print(f"runs: {', '.join(runs) if runs else 'none yet'}")
        return 0
    except ownfile.ERWFileUnreadable as exc:
        print(f"The file cannot be read: {exc}", file=sys.stderr)
        return 2
    except (PrivateFileRefused, PrivateWorkspaceRefused, PrivateRunRefused, PrivateRunLeak) as exc:
        print(f"Refused: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
