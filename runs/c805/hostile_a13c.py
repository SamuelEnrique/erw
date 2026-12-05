"""Chain 805 (session 12410), hostile read A13, third step: the ledger line test_session1111 pins kept as it was; the
closed rule spread beside it in each of the route's three ask() calls. Run from the repository root."""
from pathlib import Path


def edit(path, reps):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b, n in reps:
        assert s.count(a) == n, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    assert chr(0x2014) not in s
    p.write_text(s, encoding="utf-8")


edit("site/app/api/ask/route.ts", [
    ("const ledgerOpts = { ...(evaluation ? { step: EVAL_STEP, strictLedger: true, record: true } : {}), ...closedOpts };",
     "const ledgerOpts = evaluation ? { step: EVAL_STEP, strictLedger: true, record: true } : {};", 1),
    ("...ledgerOpts }", "...ledgerOpts, ...closedOpts }", 3),
])

edit("tests/test_session12405_window2.py", [
    ('        self.assertIn("...closedOpts };", route)\n        self.assertEqual(route.count("...ledgerOpts"), 3)\n',
     '        self.assertEqual(route.count("...ledgerOpts, ...closedOpts }"), 3)\n', 1),
])
print("ok")
