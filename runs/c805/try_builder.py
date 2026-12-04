"""Chain 805 (session 12410): the builder's new rules tried by hand (no model, no request)."""
import importlib.util
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
spec = importlib.util.spec_from_file_location("thesis_run_try", os.path.join(ROOT, "warehouse", "thesis", "run.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
print(repr(R.amount_words("66 million USD", "USD")), repr(R.amount_words("not disclosed", "USD")), repr(R.amount_words("12.5 million", "USD")), repr(R.amount_words("", "USD")))
print(R.table_publishers("interconnection_durations_summary"))
print(R.series_line({"source": "ERW", "url": "erw:interconnection_durations_summary", "retrieved": "2026-12-04"}))
print(R.series_line({"source": "ERW", "url": "erw:no_such_table", "retrieved": ""}))

sys.path.insert(0, os.path.join(ROOT, "warehouse", "thesis"))
import build as tb  # noqa: E402
print(tb.SEARCH_BLOCKED)


class Fake:
    def __init__(self, pool):
        self.pool = pool

    def texts_of(self, ids):
        return self.pool


log = lambda m: print("  log:", m)  # noqa: E731
r = Fake(["The fleet ran 91.1 percent in 2025, with 94 reactors."])
print(repr(tb.check_numbers(r, "The vulnerability CVE-2022-29303 affected inverters made by one vendor in 2025.", ["S1"], log, "t11a")))
print(repr(tb.check_numbers(r, "Uprates added 55.9 GW of capacity across 135 units by 2024, a long-running effort.", ["S1"], log, "trend 2 fact")))
print(repr(tb.check_numbers(r, "The fleet ran 91.1 percent in 2025, a figure that rose to 93.4 percent by the end.", ["S1"], log, "t11c")))
