"""Session 30094 (chain 970): the page files the data machine puts back when a test fails are files its commit holds.

site/data/siting/regions was built each night from 28 November 2026, named in its test group, and left out of PAGE_PATHS: the run
set the 39 files aside in a stash every night and the siting pages stood still for 25 days."""
import os
import re
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
with open(os.path.join(ROOT, "warehouse", "run_data_machine.sh"), encoding="utf-8") as f:
    SCRIPT = f.read()


def listed():
    bare = re.sub(r"(^|\s)#.*", r"\1", SCRIPT)   # the comments first: some hold brackets
    return [p for body in re.findall(r"^(?:PAGE|META)_PATHS\+?=\(([^)]*)\)", bare, re.M) for p in body.split()] \
        + [p for body in re.findall(r"^git add -u -- (.*)$", bare, re.M) for p in body.split()]


def grouped():
    out = set()
    for line in re.sub(r"\\\n", " ", SCRIPT).splitlines():
        m = re.match(r'group \S+ .* -- (.*)$', line)
        if m:
            out |= {p.strip('"') for p in re.sub(r"\s#.*", "", m.group(1)).split() if re.match(r'"?(site|replication)/', p)}
    return out


class EveryBuiltFileIsPublished(unittest.TestCase):
    def test_the_lists_are_read(self):
        self.assertIn("site/data/regions", listed())
        self.assertIn("site/data/siting/regions", grouped())
        self.assertGreater(len(grouped()), 10)

    def test_each_put_back_file_is_one_the_commit_adds(self):
        """A folder put back whole may be committed by the names of its files (site/public/datacenter)."""
        held = listed()
        missing = sorted(p for p in grouped() if not any(p == h or p.startswith(h + "/") or h.startswith(p + "/") for h in held))
        self.assertEqual(missing, [], "built and tested each night, and never committed")


if __name__ == "__main__":
    unittest.main()
