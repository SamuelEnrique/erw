"""Session 30001 (chain 970): the health gate's two causes of 19 to 21 December 2026. EIA's site refuses a browser's name that
is no browser's, and PortWatch's shared quota asks for a minute's wait. No request is made here."""

import os
import sys
import unittest
from unittest import mock

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "warehouse", "connectors"))
import eia860  # noqa: E402
import portwatch as pw  # noqa: E402


class Answer:
    def __init__(self, body, status=200):
        self.body, self.status_code, self.url = body, status, "https://example.test/query"

    def json(self):
        return self.body


QUOTA = {"error": {"code": 429, "message": "Unable to perform query. Too many requests."}}


class EiaIdentity(unittest.TestCase):
    def test_no_browser_name_is_sent(self):
        self.assertNotIn("mozilla", str(eia860.UA).lower())


class Quota(unittest.TestCase):
    def waits(self, call, deadline=None):
        slept = []
        with mock.patch.object(pw.ip, "pull_deadline", lambda: deadline), mock.patch.object(pw.time, "sleep", slept.append):
            got = pw.patiently("x", call, lambda *_: None)
        return got, slept

    def test_the_first_wait_is_the_minute_the_service_asks_for(self):
        self.assertGreaterEqual(min(pw.QUOTA_WAITS), 60)
        self.assertLess(sum(pw.QUOTA_WAITS), 13 * 60)       # inside the step's budget of 15 minutes

    def test_asked_again_until_the_quota_is_free(self):
        answers = [pw.QuotaExceeded("a"), pw.QuotaExceeded("b"), "rows"]
        got, slept = self.waits(mock.Mock(side_effect=answers))
        self.assertEqual((got, slept), ("rows", list(pw.QUOTA_WAITS[:2])))

    def test_a_quota_that_never_frees_fails_loudly(self):
        with self.assertRaisesRegex(RuntimeError, "shared quota was spent on 6 tries"):
            self.waits(mock.Mock(side_effect=pw.QuotaExceeded("a")))

    def test_no_wait_past_the_budget(self):
        with self.assertRaisesRegex(RuntimeError, "on 1 tries"):
            self.waits(mock.Mock(side_effect=pw.QuotaExceeded("a")), deadline=0.0)

    def test_fetch_reads_both_forms_of_the_quota_answer(self):
        rows = {"features": [{"attributes": {"date": "2026-01-01"}}]}
        for first in (Answer(QUOTA), Answer({}, 429)):
            slept = []
            with mock.patch.object(pw.requests, "get", side_effect=[first, Answer(rows)]) as got, \
                    mock.patch.object(pw.ip, "pull_deadline", lambda: None), \
                    mock.patch.object(pw.time, "sleep", slept.append):
                self.assertEqual(len(pw.fetch("chokepoint6", lambda *_: None)), 1)
            self.assertEqual((got.call_count, slept), (2, [pw.QUOTA_WAITS[0]]))


if __name__ == "__main__":
    unittest.main()
