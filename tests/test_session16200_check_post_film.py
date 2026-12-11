"""Chain 850, session 16200: the film check's three rules, on made-up change series.

No film is rendered here: `judge` takes the sample times, the share of pixels
changed in each half-second step, and the final frame's empty share.
"""
import importlib.util
import os
import unittest

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location(
    "check_post_film", os.path.join(ROOT, "scripts", "check_post_film.py"))
cpf = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cpf)

TIMES = [k * 0.5 for k in range(20)] + [9.9667]   # a 10 s film at 30 fps
MOVE, STILL = 0.004, 0.0


def series(still_steps):
    """Twenty steps, moving except at the listed step numbers."""
    return [STILL if k in still_steps else MOVE for k in range(20)]


class Rules(unittest.TestCase):
    def test_steady_film_passes(self):
        j = cpf.judge(TIMES, series({17, 18, 19}), 0.10)
        self.assertEqual(j["faults"], [])
        self.assertAlmostEqual(j["final_hold_s"], 1.4667, places=3)

    def test_last_nights_shape_fails_idle(self):
        # moving for 2 s, still to 7.5 s, the source at 7.5 s, still to the end
        j = cpf.judge(TIMES, series(set(range(4, 15)) | {16, 17, 18, 19}), 0.10)
        self.assertEqual(len(j["faults"]), 1)
        self.assertTrue(j["faults"][0].startswith("idle: 5.5 s"))
        self.assertEqual(j["idle_from_s"], 2.0)

    def test_idle_of_exactly_one_and_a_half_seconds_passes(self):
        self.assertEqual(cpf.judge(TIMES, series({6, 7, 8, 18, 19}), 0.10)["faults"], [])

    def test_idle_of_two_seconds_fails(self):
        j = cpf.judge(TIMES, series({6, 7, 8, 9, 18, 19}), 0.10)
        self.assertTrue(j["faults"][0].startswith("idle: 2.0 s"))

    def test_idle_after_eight_seconds_is_the_holds_business(self):
        # still from 8 s to the end: 2.0 s of hold, not longer, and no idle fault
        self.assertEqual(cpf.judge(TIMES, series({16, 17, 18, 19}), 0.10)["faults"], [])

    def test_long_final_hold_fails(self):
        j = cpf.judge(TIMES, series({15, 16, 17, 18, 19}), 0.10)
        self.assertEqual(len(j["faults"]), 1)
        self.assertTrue(j["faults"][0].startswith("final hold: the last 2.5 s"))

    def test_empty_frame_fails(self):
        j = cpf.judge(TIMES, series({18, 19}), 0.26)
        self.assertTrue(j["faults"][0].startswith("empty: 26%"))
        self.assertEqual(cpf.judge(TIMES, series({18, 19}), 0.25)["faults"], [])

    def test_front_load_is_reported_and_fails_only_when_strict(self):
        ch = [0.2, 0.1, 0.05] + [0.0004] * 17
        j = cpf.judge(TIMES, ch, 0.10)
        self.assertGreater(j["front_load_share"], 0.9)
        self.assertEqual(j["faults"], [])
        self.assertTrue(cpf.judge(TIMES, ch, 0.10, strict=True)["faults"][0].startswith("front load"))


class Empty(unittest.TestCase):
    def test_blank_frame_is_all_empty_and_full_frame_is_not(self):
        blank = np.full((240, 240, 3), 245, dtype=np.uint8)
        share, grid = cpf.empty_share(blank)
        self.assertEqual(share, 1.0)
        self.assertEqual(len(grid), 12)
        full = blank.copy()
        full[::4, :, :] = 20          # a dark line every fourth row
        self.assertEqual(cpf.empty_share(full)[0], 0.0)

    def test_faint_grid_lines_are_not_drawn(self):
        frame = np.full((240, 240, 3), 245, dtype=np.uint8)
        frame[::20, :, :] = 225       # grid lines 20 of 255 from the background
        self.assertEqual(cpf.empty_share(frame)[0], 1.0)

    def test_half_drawn_frame_is_half_empty(self):
        frame = np.full((240, 240, 3), 245, dtype=np.uint8)
        frame[:120:4, :, :] = 20
        self.assertAlmostEqual(cpf.empty_share(frame)[0], 0.5, places=6)


if __name__ == "__main__":
    unittest.main()
