"""Session 30060 (the launch audit's lines on the network and the exchange views): the seven big grids are named in the picture,
from the list the gravity shape draws, and a chosen grid's own figure stands first, with the key the section below it carries."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


class NetworkNames(unittest.TestCase):
    def test_the_names_are_the_gravity_shapes_and_take_no_click(self):
        n = src("site", "app", "network", "Network.tsx")
        self.assertIn("GRAVITY_GRIDS.find((x) => x.id === n.id)?.label", n)
        self.assertIn("s.raycast = () => {};", n)
        self.assertIn("sizeAttenuation: false", n)
        g = src("site", "lib", "networkGravity.ts")
        for label in ("CAISO", "SPP", "MISO", "ISO-NE", "NYISO", "PJM", "ERCOT"):
            self.assertIn(f'label: "{label}"', g)

    def test_the_chosen_grids_figure_stands_first(self):
        v = src("site", "components", "grid", "NetworkView.tsx")
        self.assertLess(v.index("{lead}\n"), v.index("The {snap.nodes.length} balancing authorities"))
        self.assertIn('check={`net|${net > 0 ? "export" : "import"}|${grid.ba}|${at}`}', v)
        self.assertIn("const at = shownHour(snap, complete);", v)
        x = src("site", "components", "grid", "ExchangeView.tsx")
        self.assertIn('check={`net|${out ? "export" : "import"}|${ba}|${hour}`}', x)


if __name__ == "__main__":
    unittest.main()
