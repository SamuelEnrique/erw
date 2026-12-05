"""Session 13502 (chain 805, 5 December 2026): first-visit read G5-5
(docs/reviews/scv-2026-12-04/first-visit/grid-5.md). The Ask form's default placeholder, which the Grid tool's Lower 48
panel shows, is a plain question, not a hub code; a caller's own placeholder is kept."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def src(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


class AskPlaceholder(unittest.TestCase):
    def test_default_is_plain(self):
        form = src("site", "app", "ask", "AskForm.tsx")
        self.assertIn('placeholder={placeholder ?? "For example: which grid used the most power yesterday?"}', form)
        self.assertNotIn("median ERCOT HB_WEST real-time price", form)

    def test_caller_placeholder_kept(self):
        form = src("site", "app", "ask", "AskForm.tsx")
        self.assertIn("placeholder?: string", form)
        self.assertIn("placeholder ??", form)


class HeldGridsLeftOut(unittest.TestCase):
    """Hard cases h03, h04 (5 December) and h20 (4 December): asked for NYISO or ISO-NE, the chat read iso_trader_daily,
    whose held grids' rows lib/supabase.ts leaves out, and wrote that the table "holds no NYISO rows". A read of a table
    held by grid with no entity named now says which grids' rows were left out (lib/chat/heldrows.ts heldGridsLeftOut)."""

    def test_the_helper(self):
        h = src("site", "lib", "chat", "heldrows.ts")
        self.assertIn("export function heldGridsLeftOut(table: string)", h)
        self.assertIn("Never say that the table holds no rows for these grids: say that their rows are held", h)

    def test_query_carries_it(self):
        t = src("site", "lib", "chat", "tools.ts")
        self.assertIn("const leftOut = a.entity ? null : heldGridsLeftOut(a.table);", t)
        self.assertIn("if (leftOut) out.held_grids_left_out = leftOut;", t)
        self.assertIn("import { heldGridsLeftOut, heldRowsWords", t)

    def test_node_test_names_it(self):
        n = src("site", "scripts", "test-ask-heldrows.test.mjs")
        self.assertIn('heldGridsLeftOut("iso_trader_daily")', n)


if __name__ == "__main__":
    unittest.main()
