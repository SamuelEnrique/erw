"""Session 12201 (chain 800, part B): make a reviewer link's token (site/lib/reviewer.ts, docs/release-gate.md).

Energy Research Warehouse (ERW). Prints three things and writes nothing anywhere:

  - the link to send the reviewer:          https://<site>/r/<token>
  - the pair to add to REVIEWER_TOKENS:     reviewer-N:<digest>   (in Vercel's environment, never in the repository)
  - the token itself, once, so it can be sent

The digest is SHA-256 of "erw-reviewer:<token>" in hex, as the site computes it. The token is 32 random bytes in
base64url (43 characters). Keep the link private: whoever holds it opens what the reviewer opens, until the date in
site/lib/reviewer.ts (EXPIRES) or until its label is named in REVIEWER_OFF.

    .venv\\Scripts\\python.exe scripts\\reviewer_token.py --label reviewer-1
    .venv\\Scripts\\python.exe scripts\\reviewer_token.py --label reviewer-2 --site https://erw-flame.vercel.app
    .venv\\Scripts\\python.exe scripts\\reviewer_token.py --digest <token>     # the digest of a token already made

Exit codes: 0 done, 2 bad input.
"""

import argparse
import hashlib
import re
import secrets
import sys

LABELS = [f"reviewer-{i}" for i in range(1, 9)]
TOKEN_SHAPE = re.compile(r"^[A-Za-z0-9_-]{32,64}$")
DEFAULT_SITE = "https://erw-flame.vercel.app"


def digest(token):
    return hashlib.sha256(f"erw-reviewer:{token}".encode("utf-8")).hexdigest()


def make_token():
    return secrets.token_urlsafe(32)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--label", help="reviewer-1 to reviewer-8")
    ap.add_argument("--site", default=DEFAULT_SITE, help=f"the site's address (default {DEFAULT_SITE})")
    ap.add_argument("--digest", metavar="TOKEN", help="print the digest of a token already made, and nothing else")
    a = ap.parse_args(argv)
    if a.digest is not None:
        if not TOKEN_SHAPE.match(a.digest):
            print("a token is 32 to 64 letters, digits, '-' or '_'", file=sys.stderr)
            return 2
        print(digest(a.digest))
        return 0
    if a.label not in LABELS:
        print(f"--label must be one of {', '.join(LABELS)}", file=sys.stderr)
        return 2
    token = make_token()
    assert TOKEN_SHAPE.match(token)
    site = a.site.rstrip("/")
    print(f"link to send:         {site}/r/{token}")
    print(f"add to REVIEWER_TOKENS: {a.label}:{digest(token)}")
    print("REVIEWER_TOKENS holds the pairs separated by commas, e.g. reviewer-1:<digest>,reviewer-2:<digest>")
    return 0


if __name__ == "__main__":
    sys.exit(main())
