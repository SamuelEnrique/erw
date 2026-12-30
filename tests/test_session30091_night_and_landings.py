"""Session 30091: the night's page files reach main when a landing rebuilt some of them meanwhile: those folders stay main's, whole."""
import os
import subprocess
import unittest

from test_session11200_resolve_metadata import TheResolver as Base


class TheNight(Base):
    def files(self, stamp, shape):
        for p in ("site/data/states", "site/data/grid", "site/data/datacenter"):
            os.makedirs(os.path.join(self.d, p), exist_ok=True)
        for p in ("site/data/states/tx.json", "site/data/states/us.json", "site/data/grid/spp.json", "site/data/map.json",
                  "site/data/datacenter/rules.json", "site/data/datacenter/sites.json"):
            self.write(p, '{"built":"%s","shape":%d}\n' % (stamp, shape if "grid" not in p and "sites" not in p else 1))

    def stop(self):
        """Base, then a landing with new builders on main, then the night's commit replayed onto it."""
        self.files("2026-12-21", 1)
        self.g("add", "-A")
        self.g("commit", "-qm", "pages")
        self.g("checkout", "-q", "-b", "dm")
        self.files("2026-12-22", 1)
        self.write("site/data/states/zz.json", '{"built":"2026-12-22","shape":1}\n')
        self.g("add", "-A")
        self.g("commit", "-qm", "the night")
        self.g("checkout", "-q", "main")
        for p in ("site/data/states/tx.json", "site/data/map.json", "site/data/datacenter/rules.json"):
            self.write(p, '{"built":"2026-12-21","shape":2}\n')
        self.g("commit", "-qam", "a landing")

    def test_the_rest_goes_through_and_the_rebuilt_folders_stay_mains(self):
        self.stop()
        self.g("checkout", "-q", "dm")
        self.assertNotEqual(self.g("rebase", "main", check=False).returncode, 0)
        r = self.resolver()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual([x.split(": ")[1] for x in r.stdout.splitlines() if x.startswith("kept from main")],
                         ["site/data/datacenter/rules.json", "site/data/map.json", "site/data/states"])
        env = dict(os.environ, GIT_EDITOR="true")
        self.assertEqual(subprocess.run(["git", "rebase", "--continue"], cwd=self.d, env=env, capture_output=True).returncode, 0)
        self.assertIn("2026-12-22", self.read("site/data/grid/spp.json"))              # no landing touched it: the night's
        self.assertIn("2026-12-22", self.read("site/data/datacenter/sites.json"))      # a builder of its own: the night's
        for p in ("site/data/states/tx.json", "site/data/map.json", "site/data/datacenter/rules.json"):
            self.assertIn('"shape":2', self.read(p))
        self.assertIn("2026-12-21", self.read("site/data/states/us.json"))             # the folder whole, never half the night's
        self.assertFalse(os.path.exists(os.path.join(self.d, "site/data/states/zz.json")))

    def test_a_merge_by_hand_is_left_to_the_person(self):
        self.stop()
        self.assertNotEqual(self.g("merge", "dm", check=False).returncode, 0)
        self.assertEqual(self.resolver().returncode, 1)

    def test_the_run_names_what_it_left(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with open(os.path.join(root, "warehouse", "run_data_machine.sh"), encoding="utf-8") as fh:
            s = fh.read()
        self.assertIn("pushed to main${mains_kept:+; kept from main:$mains_kept}", s)


del Base

if __name__ == "__main__":
    unittest.main()
