"""Session 23006 (chain 910): the patch of docs/reviews/extraction-read-2026-12-14/policy_60.md to
warehouse/policy/fields.py (the instrument, the status that follows it, the dates of a schedule, the figure in
"dekatherms/day", the docket ids' labels, a footnote's rule line on an evidence span), one case a changed rule, and
one case for each wording the reader narrowed after reading the trial, which must stay as it was.

Every title, docket number and text below is MADE UP for this test, in the wording of the reader's examples (P029,
P037, P042, P045, P049, P053, P055 of the sample): no company, plant, project or docket named here exists. No
warehouse table is read, no request is made, no environment variable is set.

    .venv/Scripts/python.exe -m pytest -q tests/test_session23006_policy_fields.py
"""

import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
p = os.path.join(ROOT, "warehouse", "policy")
if p not in sys.path:
    sys.path.insert(0, p)

import policy_fields as F  # noqa: E402  session 3233: its own name, beside the deals tracker's fields

RULE_LINE = "-" * 75


def derived(title, line="", action_type="notice", docket="", event_date="2026-11-20", agency="FERC", text=""):
    row = {"agency": agency, "action_type": action_type, "title": title, "status": line, "docket": docket,
           "event_date": event_date, "parties": "", "abstract": "", "first_paragraph": ""}
    return F.derive(row, text, None)


def kind_status(title, line="", action_type="notice", **more):
    d = derived(title, line, action_type, **more)
    return d["instrument"], d["action_status"]


def steps(text):
    return [(k, d) for k, d, _ in F.dates(text)]


class TheInstrumentAndTheStatusThatFollows(unittest.TestCase):
    """Before the patch each of these was read as the pair in its comment."""

    def test_a_certifying_agencys_deadline_is_a_notice(self):
        # application, filed (the word "Application" in the title)
        self.assertEqual(kind_status("Made-Up Creek Hydro, LLC; Notice of Reasonable Period of Time for Water Quality "
                                     "Certification Application"), ("notice", "issued"))

    def test_a_licensees_failure_to_file_is_a_notice(self):
        # application, filed: no application exists
        self.assertEqual(kind_status("Jane Q. Madeup; Notice of Existing Licensee's Failure To File a Timely Notice of "
                                     "Intent To File a Subsequent License Application, and Soliciting Notices of Intent "
                                     "To File a License Application and Pre-Application Documents"), ("notice", "issued"))

    def test_a_request_for_comment_is_not_an_application(self):
        # application, filed (the action line's "request for")
        self.assertEqual(kind_status("Made-Up Point Station, Unit 1; Draft Safety Evaluation",
                                     "Notice; request for comment.", agency="NRC"), ("notice", "issued"))
        self.assertEqual(kind_status("Made-Up Point Station, Unit 1; Draft Safety Evaluation",
                                     "Notice; request for comments.", agency="NRC"), ("notice", "issued"))

    def test_a_request_for_something_else_is_still_an_application(self):
        self.assertEqual(kind_status("Made-Up Pipeline Company; Request for Extension of Time"), ("application", "filed"))
        self.assertEqual(kind_status("Made-Up Pipeline Company; Notice of Request Under Blanket Authorization"),
                         ("application", "filed"))

    def test_a_release_that_schedules_outreach_is_a_meeting(self):
        # announcement, announced (four words stand before "to discuss")
        self.assertEqual(kind_status("NRC Schedules Public Outreach to Discuss Made-Up Point Plant Performance",
                                     action_type="press_release", agency="NRC"), ("meeting", "scheduled"))

    def test_a_release_that_licenses_or_authorizes_is_an_order(self):
        # announcement, announced
        self.assertEqual(kind_status("NRC Licenses Made-Up Fuel Fabrication Facility in Tennessee",
                                     action_type="press_release", agency="NRC"), ("order", "issued"))
        self.assertEqual(kind_status("Energy Department Authorizes Made-Up Reserve Exchange to Support Fuel Supply",
                                     action_type="press_release", agency="DOE"), ("order", "issued"))

    def test_exemptions_issued_are_an_order(self):
        # notice, issued (the rule read the singular "exemption")
        self.assertEqual(kind_status("Issuance of Multiple Exemptions", "Notice; issuance.", agency="NRC"),
                         ("order", "issued"))
        self.assertEqual(kind_status("Made-Up Nuclear Operating Company; Made-Up Electric Generating Plant, Units 3 "
                                     "and 4; Exemptions", "Notice; issuance.", agency="NRC"), ("order", "issued"))

    def test_a_construction_permit_issued_is_an_order(self):
        # notice, issued
        self.assertEqual(kind_status("Made-Up Valley Authority; Made-Up River Nuclear Unit 1; Construction Permit and "
                                     "Record of Decision", "Notice; issuance.", agency="NRC"), ("order", "issued"))

    def test_narrowed_the_plural_exemptions_of_an_environmental_assessment_stays_a_review(self):
        """The reader's first wording read "exemptions" in the plural everywhere and moved this title to order."""
        self.assertEqual(kind_status("Made-Up Energy, LLC; Made-Up Generating Station; Environmental Assessment, "
                                     "Finding of No Significant Impact, and Exemptions", "Notice; issuance.",
                                     agency="NRC"), ("environmental_review", "issued"))

    def test_scoping_comment_sessions_and_a_site_review_are_a_meeting(self):
        # notice, issued
        self.assertEqual(kind_status("Made-Up Operating Limited Partnership; Notice of Scoping Comment Sessions and "
                                     "Environmental Site Review"), ("meeting", "scheduled"))

    def test_a_meeting_called_off_is_withdrawn(self):
        # meeting, scheduled
        self.assertEqual(kind_status("Made-Up Gas Transmission, LLC; Notice of Cancellation of Public Scoping Session "
                                     "for the Made-Up Energy Storage Project"), ("meeting", "withdrawn"))
        self.assertEqual(kind_status("Made-Up Council of Advisors on Energy",
                                     "Notice of cancellation of open virtual meeting.", agency="DOE"),
                         ("meeting", "withdrawn"))

    def test_a_termination_opened_for_comment_is_proposed(self):
        # notice, withdrawn
        self.assertEqual(kind_status("Made-Up Hydro, LLC; Notice of Termination of License (Major Project) by Implied "
                                     "Surrender and Soliciting Comments, Protests, and Motions To Intervene"),
                         ("notice", "proposed"))

    def test_a_termination_with_no_comment_asked_is_still_withdrawn(self):
        self.assertEqual(kind_status("Made-Up Hydro, LLC; Notice of Termination of License by Implied Surrender"),
                         ("notice", "withdrawn"))


class TheDates(unittest.TestCase):
    def test_a_review_date_gained_from_plans_to_issue_an_ea_by(self):
        text = ("    This notice identifies Commission staff's intention to prepare an \nenvironmental assessment (EA) "
                "under the National Environmental Policy \nAct for the project.\\1\\ Commission staff plans \nto issue "
                "an EA by December 15, 2026. Revisions to the schedule may be \nmade as appropriate. The EA will be "
                "issued for a 30-day comment period.\n")
        self.assertEqual(steps(text), [("review_due", "2026-12-15")])
        d = derived("Made-Up Dam, LLC; Notice of Intent To Prepare an Environmental Assessment",
                    docket="Project No. 99998-004", event_date="2026-09-14", text=text)
        self.assertEqual(d["dates"], "review_due=2026-12-15")
        self.assertEqual((d["next_step"], d["next_step_date"]), ("environmental document due", "2026-12-15"))
        self.assertIn("plans to issue an EA by December 15, 2026.", d["next_step_evidence"])

    def test_narrowed_the_date_a_revised_schedule_replaces_is_not_taken(self):
        """The reader's first wording took March 2, 2026 here: the date an earlier notice gave, which this notice
        replaces. No date was read from this sentence before the patch, and none is now."""
        text = ("    On August 25, 2025, the Commission issued a Notice of Intent that \ninformed the public that "
                "Commission staff plans to issue an \nEnvironmental Assessment (EA) \\1\\ by March 2, 2026. On October "
                "2, 2025, \nCommission staff requested additional information from the licensee.\n")
        self.assertEqual(steps(text), [])

    def test_the_revised_schedules_own_date_is_taken(self):
        text = ("    On August 25, 2025, the Commission issued a Notice of Intent that \ninformed the public that "
                "Commission staff plans to issue an \nEnvironmental Assessment (EA) \\1\\ by March 2, 2026. On October "
                "2, 2025, \nCommission staff requested additional information from the licensee.\n" + RULE_LINE +
                "\n\n    \\1\\ The unique identification number for documents relating to \nthis environmental review "
                "is EAXX-000-00-000-0000000000.\n" + RULE_LINE + "\n\n    Commission staff is revising the schedule to "
                "issue an EA by July \n10, 2026. The EA will be issued for a 30-day comment period.\n")
        self.assertEqual(steps(text), [("review_due", "2026-07-10")])

    def test_a_schedules_lines_for_a_supplemental_eis_and_the_order(self):
        text = ("    The Commission's anticipated schedule is:\n\nIssuance of Notice of Availability of the draft "
                "supplemental EIS \nJanuary 14, 2027\nIssuance of Notice of Availability for the final supplemental "
                "EIS July \n16, 2027\n\n    We currently anticipate issuing the final order for the project no later "
                "\nthan:\n\nIssuance of the License Order--October 21, 2027\n\nAdditional Information\n")
        self.assertEqual(steps(text), [("review_due", "2027-01-14"), ("review_due", "2027-07-16"),
                                       ("decision_due", "2027-10-21")])
        self.assertEqual(steps("We currently anticipate issuing a final order for the project no later than:\n\n"
                               "Issuance of Final Order--June 17, 2027\n\n    If a schedule change becomes necessary, "
                               "additional notice will be provided.\n"), [("decision_due", "2027-06-17")])

    def test_narrowed_a_drafts_past_notice_of_availability_is_not_a_step(self):
        """The reader's first wording read any "notice of availability of the draft EIS on <date>" and took the past
        publication of two drafts as a step. Not read before the patch, and not now."""
        self.assertEqual(steps("    The staff published a notice of availability of the draft EIS on March 6, 2026, "
                               "in the Federal Register.\n"), [])
        self.assertEqual(steps("    The staff published a notice of availability of the draft supplemental EIS on "
                               "March 6, 2026, in the Federal Register.\n"), [])

    def test_a_permit_immediately_effective_takes_the_day_it_was_issued(self):
        text = ("    The CP, which is immediately effective, authorizes the applicant to construct a \npower reactor "
                "facility in Made-Up County, Tennessee.\n    Accordingly, the immediately effective CP was issued on "
                "September \n28, 2026.\n\nII. Further Information\n")
        self.assertEqual(steps(text), [("effective", "2026-09-28")])
        self.assertEqual(steps("    The CP was issued on September 28, 2026.\n"), [])   # no "immediately effective"


class TheFigure(unittest.TestCase):
    def test_dekatherms_a_day_written_with_a_stroke(self):
        text = ("    On July 1, 2026, Made-Up Pipeline, LLC filed an application in Docket No. CP99-999-000 to "
                "construct and operate certain natural gas pipeline facilities. The proposed project would provide "
                "about \n536,903 dekatherms/day (Dth/day) of long-term firm transportation \ncapacity.\n")
        d = derived("Made-Up Pipeline, LLC; Notice of Schedule for the Preparation of an Environmental Assessment "
                    "for the Made-Up Expansion Project", docket="Docket No. CP99-999-000", event_date="2026-09-29",
                    text=text)
        self.assertEqual((d["figure_value"], d["figure_unit"]), ("536903", "Dth/d"))
        self.assertIn("536,903 dekatherms/day (Dth/day)", d["figure_evidence"])
        self.assertEqual(F.figure("", "The project adds 12,500 Dth/day of capacity.", "notice")[:2], (12500, "Dth/d"))

    def test_the_forms_read_before_are_read_as_before(self):
        self.assertEqual(F.figure("", "one 120,000 Dth/d vaporization system.", "notice")[:2], (120000, "Dth/d"))
        self.assertEqual(F.figure("", "up to 250,000 dekatherms per day of capacity.", "notice")[:2], (250000, "Dth/d"))


class TheDocketIds(unittest.TestCase):
    def test_a_label_is_taken_off(self):
        self.assertEqual(F.docket_ids("OE Docket No. EA-999-Z"), "EA-999-Z")                       # was "OE EA-999-Z"
        self.assertEqual(F.docket_ids("Docket No. M70-9999-ML;ASLBP No. 99-999-01-ML-BD02"),
                         "M70-9999-ML;99-999-01-ML-BD02")                    # was "...;ASLBP NO. 99-999-01-ML-BD02"

    def test_an_environmental_reviews_identifier_is_no_docket(self):
        self.assertEqual(F.docket_ids("Docket No. 52-999;CEQ ID: EISX-000-00-000-0000000000;NRC-2099-0001"),
                         "52-999;NRC-2099-0001")

    def test_a_bare_fragment_takes_its_docket(self):
        self.assertEqual(F.docket_ids("Docket Nos. 50-991, 50-992, 72-99, 50-995 and 996;NRC-2099-0002"),
                         "50-991;50-992;72-99;50-995;50-996;NRC-2099-0002")                  # was "...;50-995;996;..."

    def test_the_forms_read_before_are_read_as_before(self):
        self.assertEqual(F.docket_ids("Docket Nos. 050-991 and 050-992"), "50-991;50-992")
        self.assertEqual(F.docket_ids("Project No. 99997-000"), "99997-000")
        self.assertEqual(F.docket_ids("Docket No. CP99-999-000"), "CP99-999-000")
        self.assertEqual(F.docket_ids("Docket ID BOEM-2099-0001;1010-ZZ99"), "BOEM-2099-0001;1010-ZZ99")
        self.assertEqual(derived("Made-Up Station; Exemption", docket="OE Docket No. EA-999-Z")["docket_ids"], "EA-999-Z")


class TheSpan(unittest.TestCase):
    TEXT = ("    The current license for the Made-Up Creek Project was issued for a term of 50 years.\n\n    Any "
            "notice of intent to file a license application must be filed with the \nCommission on or before August "
            "31, 2029.\\2\\\n" + RULE_LINE + "\n\n    \\2\\ See the made-up footnote, 99 FERC 99,999 (2099).\n" +
            RULE_LINE + "\n\n    The project consists of a dam.\n")

    def test_a_footnotes_rule_line_is_taken_off_a_span(self):
        got = F.dates(self.TEXT)
        self.assertEqual([(k, d) for k, d, _ in got], [("filing_due", "2029-08-31")])
        self.assertEqual(got[0][2], "Any notice of intent to file a license application must be filed with the "
                                    "Commission on or before August 31, 2029.")
        d = derived("Jane Q. Madeup; Notice of Existing Licensee's Failure To File a Timely Notice of Intent",
                    docket="Project No. 99996-000", event_date="2026-10-08", text=self.TEXT)
        for col in ("dates_evidence", "next_step_evidence", "figure_evidence"):
            self.assertNotIn("-----", d[col], col)
            self.assertNotIn("\\2\\", d[col], col)

    def test_a_span_with_no_rule_line_is_as_before(self):
        text = "    Comments are due on or before October 13, 2026. The staff will then prepare its report.\n"
        got = F.dates(text)
        self.assertEqual(got, [("comments_due", "2026-10-13", "Comments are due on or before October 13, 2026.")])
        self.assertEqual(F._sentence_at("A range of 10-20 MW is planned. Next.", 11, 19), "A range of 10-20 MW is planned.")


if __name__ == "__main__":
    unittest.main()
