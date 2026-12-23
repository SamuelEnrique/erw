"""The pages open to visitors, as the owner has said: the one list the tests hold site/lib/release.ts to (session 30079).

Until this session some ninety test files each carried their own copy of the open list, or of one page's line, so opening a page meant editing
all of them. To open or shut a page now: its line in site/lib/release.ts, and its line here, in the order release.ts has them. The two are
written apart on purpose: a line changed in one alone fails the tests.
"""

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

OPEN = [
    "/cost-of-power/battery",   # Samuel's yes of 22 December 2026 (session 30081)
    "/cost-of-power/seller",
    # the owner's instruction of 30 November 2026 (session 11808)
    "/demos",
    "/demos/battery",
    "/demos/network",
    "/demos/datacenter",
]


def status(page):
    """The word release.ts should have beside a page of its own line."""
    return "live" if page in OPEN else "review"


def status_of(path):
    """What statusOf in release.ts should answer for any address: its own line, else its nearest parent's, else review."""
    with open(os.path.join(ROOT, "site", "lib", "release.ts"), encoding="utf-8") as f:
        lines = set(re.findall(r'^\s*"(/[^"]*)":\s*"(?:live|review)"', f.read(), re.M))
    asked = p = re.split(r"[?#]", path)[0].rstrip("/") or "/"
    while True:
        if p in lines and (p == asked or not p.startswith("/demos")):
            return status(p)
        p = p[:p.rfind("/")]
        if not p:
            return "review"


def visitor_gets(path):
    """What the proxy should give a visitor at a page's address."""
    return "open" if status_of(path) == "live" else "curtain"


def release_line(page, gap=" "):
    """The page's line as release.ts writes it, for assertIn; with gap r"\\s*", for assertRegex."""
    return f'"{page}":{gap}"{status(page)}"'
