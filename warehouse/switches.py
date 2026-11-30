#!/usr/bin/env python3
"""The switches of the scheduled jobs (session 11802, chain 790): warehouse/config/switches.env, one line a switch.

Energy Research Warehouse (ERW). Standard library only (a step may run it before anything is installed).

    python warehouse/switches.py NEWSLETTERS      prints one line; exit 0 when the switch is on, 75 (the skip exit of
                                                  warehouse/health.py) when it is off
    python warehouse/switches.py                  every switch and its state

A switch the file does not name, or names with another word than "on", is off: a job that asks for a switch never runs
because a line was lost. A file that cannot be read is every switch off, for the same reason."""

import os
import sys

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config", "switches.env")
SKIP = 75
WORDS = {
    "NEWSLETTERS": "the Energy Digest and the Energy Roundup are switched off (NEWSLETTERS in "
                   "warehouse/config/switches.env): neither is written nor sent",
    "MODEL_STEPS": "the scheduled model steps are switched off (MODEL_STEPS in warehouse/config/switches.env) until the "
                   "owner approves an amount",
}


def read(path=FILE):
    """{name: 'on' or 'off'} of the file; {} when it cannot be read."""
    out = {}
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    out[k.strip()] = "on" if v.strip().lower() == "on" else "off"
    except OSError:
        return {}
    return out


def is_on(name, path=FILE):
    return read(path).get(name) == "on"


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        for k, v in read().items():
            print(f"{k}={v}")
        return 0
    name = argv[0]
    if is_on(name):
        print(f"{name} is on (warehouse/config/switches.env)")
        return 0
    print(WORDS.get(name, f"{name} is off (warehouse/config/switches.env)"))
    return SKIP


if __name__ == "__main__":
    sys.exit(main())
