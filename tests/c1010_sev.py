"""Chain 1010 (lane "sit", session 49101): what the severance tests of the chain share. Not a test file.

Energy Research Warehouse (ERW). draw(spec) runs site/scripts/c1010-severance-draw.mjs, which draws the severance
calculator, its lease tool and its list of choices to HTML without a build and runs the page's own library, and gives
back its JSON. A test that calls it is skipped where node or site/node_modules is missing (NEEDS_NODE), as the other
tests that draw a page are.
"""

import json
import os
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
RULES = os.path.join(SITE, "data", "severance_rules.json")
HAS_NODE = bool(shutil.which("node")) and os.path.isdir(os.path.join(SITE, "node_modules"))
NEEDS_NODE = unittest.skipUnless(HAS_NODE, "node and site/node_modules are needed to draw the page")
COLUMNS = ["state", "well_id", "month", "oil_bbl", "gas_mcf", "condensate_bbl", "oil_price", "gas_price", "condensate_price",
           "completion_date", "depth_ft", "horizontal", "days_produced", "water_cut_pct", "well_type", "inactive_months",
           "hcg_cost_ratio", "nm_district", "royalty_pct", "trucking_per_unit", "transport_per_bbl", "exemptions"]


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


def rules():
    with open(RULES, encoding="utf-8") as f:
        return json.load(f)


def lease_file(rows):
    """A lease file of the tool's own columns from a list of dicts."""
    return "\n".join([",".join(COLUMNS)] + [",".join(str(r.get(c, "")) for c in COLUMNS) for r in rows]) + "\n"


def draw(spec):
    fd, path = tempfile.mkstemp(suffix=".json", prefix="c1010_sev_")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(spec, f)
        r = subprocess.run(["node", "--no-warnings", "--import", "./scripts/tsx-register.mjs", "scripts/c1010-severance-draw.mjs", path],
                           cwd=SITE, capture_output=True, text=True, encoding="utf-8", timeout=300)
    finally:
        os.remove(path)
    if r.returncode != 0:
        raise RuntimeError("c1010-severance-draw.mjs failed: " + (r.stderr or r.stdout)[-1500:])
    return json.loads(r.stdout)
