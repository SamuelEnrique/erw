"""Chain 1010: /learn/bill drawn to HTML on the kept rows (replication/bill/source_rows.csv), for the tests of the
page's sentences. site/scripts/bill-figures.mjs draws the page with no network and, with BILL_DUMP set, keeps the HTML.
Not a test module (its name does not begin with test_)."""

import html
import os
import re
import shutil
import subprocess
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = os.path.join(ROOT, "site")
NODE = shutil.which("node")
CAN_DRAW = bool(NODE) and os.path.isdir(os.path.join(SITE, "node_modules"))
_PAGE = {}


def drawn():
    """The page's HTML, and the exit code of the figures check that drew it."""
    if "html" not in _PAGE:
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "bill.html")
            r = subprocess.run([NODE, "--no-warnings", "--import", "./scripts/battery-awards-page-register.mjs", "scripts/bill-figures.mjs", "--check"], cwd=SITE,
                               capture_output=True, text=True, encoding="utf-8", timeout=900, env={**os.environ, "BILL_DUMP": out})
            _PAGE["code"], _PAGE["log"] = r.returncode, (r.stdout + r.stderr)[-2000:]
            with open(out, encoding="utf-8") as f:
                _PAGE["html"] = f.read()
    return _PAGE["html"], _PAGE["code"], _PAGE["log"]


def words(fragment):
    """Visible text of a piece of HTML."""
    t = html.unescape(re.sub(r"<[^>]+>", " ", fragment))
    return re.sub(r" ([,.;:)])", r"\1", re.sub(r"\s+", " ", t)).replace("( ", "(").strip()


def outside_a_fold(page, at):
    """No <details> is open at that place of the page."""
    before = page[:at]
    return before.count("<details") == before.count("</details>")
