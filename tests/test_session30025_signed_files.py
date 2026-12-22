"""Session 30025 (chain 970): a page never asks for a file the review curtain closes without the site's own sign-in. proxy.ts answers 404 at
/seller/ and /battery/ (CLOSED_FILES, session 12210) to a request without the cookie, and SellerProfile.tsx asked with credentials omitted, so
the box "your plant's profile" said "the prices could not be read" to every signed-in reader."""
import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / "site"


class TheRequests(unittest.TestCase):
    def test_no_page_asks_our_own_server_without_the_sign_in(self):
        bad = []
        for d in ("app", "components", "lib"):
            for p in (SITE / d).rglob("*.ts*"):
                if "_retired" in p.parts:
                    continue
                code = re.sub(r"(?m)^\s*//.*$", "", p.read_text(encoding="utf-8"))
                bad += [f"{p.relative_to(SITE).as_posix()}: {m}" for m in re.findall(r"fetch\(\s*[`\"']/[^)]*credentials:\s*[\"']omit[\"'][^)]*\)", code)]
        self.assertEqual(bad, [])

    def test_the_price_file_is_one_the_curtain_closes(self):
        self.assertIn("(seller|battery)", (SITE / "proxy.ts").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
