"""The pages open to visitors, as the owner has said: the one list the tests hold site/lib/release.ts to (session 30079).

Until this session some ninety test files each carried their own copy of the open list, or of one page's line, so opening a page meant editing
all of them. To open or shut a page now: its line in site/lib/release.ts, and its line here, in the order release.ts has them. The two are
written apart on purpose: a line changed in one alone fails the tests.
"""

OPEN = [
    # the owner's instruction of 30 November 2026 (session 11808)
    "/demos",
    "/demos/battery",
    "/demos/network",
    "/demos/datacenter",
]


def status(page):
    """The word release.ts should have beside a page of its own line."""
    return "live" if page in OPEN else "review"


def release_line(page, gap=" "):
    """The page's line as release.ts writes it, for assertIn; with gap r"\\s*", for assertRegex."""
    return f'"{page}":{gap}"{status(page)}"'
