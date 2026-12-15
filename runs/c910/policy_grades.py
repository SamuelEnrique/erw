"""Chain 910 (session 23002): the hand reading of the 60 sampled rows of policy_actions, written as a table.

The grades below were set by a reader, row by row, against each row's own text (title, abstract, first paragraph,
place_words, its evidence spans, and for 17 rows the printed text this machine holds). No model, no request. This
script only lays them out: a field not named in FAULTS takes its default (ok where the field is filled, na where it
is empty and the text seen states nothing for it; significance, sector and why are na on an unscored row; scope,
empty on all 60, is ok unless marked missed). It writes docs/reviews/extraction-read-2026-12-14/policy_60.csv.

Grades: ok, wrong, missed (the text states it, the field is empty or lacks it), unsupported (filled, the row's text
does not say it), na. significance: ok, too_high, too_low, na. span_form (not a field, the form of the evidence spans):
ok, cut (begins or ends in mid-sentence), joined (two sentences or the title run together), rule_line (a footnote's
rule line kept), na."""
import csv
import json
import os

OUT_DIR = "docs/reviews/extraction-read-2026-12-14"
OUT = os.path.join(OUT_DIR, "policy_60.csv")
FIELDS = ["body", "instrument", "action_status", "dates", "dates_evidence", "next_step", "next_step_date",
          "next_step_evidence", "figure_value", "figure_unit", "figure_evidence", "docket_ids", "scope", "significance",
          "sector", "why", "sector_tags", "states", "place_words"]
NONE = "no fault found"

# n: ({field: grade}, span_form or None, note)
FAULTS = {
    "P001": ({"dates": "wrong"}, None,
             "comments_due=2024-06-03 is the 2024 direct final rule's own period (\"if adverse comments were received by June 3, 2024\"), not a step of this rule; the effective date is right"),
    "P002": ({"docket_ids": "wrong"}, None, "docket_ids keeps a label: \"CEQ ID: EISX-429-00-000-1796644098\""),
    "P004": ({"body": "missed", "instrument": "missed", "action_status": "missed", "states": "missed"}, None,
             "row never derived: body, instrument, action_status, docket_ids, fields_from and retrieved_at all empty, though \"Public Land Order.\" and \"Fort Huachuca, Arizona\" stand in the row; one of 24 such rows, all BLM or Interior"),
    "P005": ({"docket_ids": "wrong"}, None, "docket_ids keeps a label, upper-cased: \"ASLBP NO. 27-998-01-SP-BD01\""),
    "P010": ({"instrument": "wrong", "action_status": "wrong"}, None,
             "title \"NRC Licenses World's First Commercial Laser Uranium Enrichment Plant\": a licence issued, held as announcement and announced"),
    "P011": ({}, "cut", "place_words cut at \"St.\": \"Louis Counties, Minnesota.\" (the state is right); date and 14.45 MW right"),
    "P013": ({"instrument": "wrong", "why": "unsupported", "sector_tags": "unsupported"}, None,
             "\"Closes $480 Million Loan\" held as announcement (award is the nearest instrument; a judgment); why says \"oil and gas production\" and the tags gas;oil, the title says neither and the release's summary is not kept"),
    "P014": ({"action_status": "wrong", "scope": "missed"}, None,
             "\"This notice announces the cancellation of this virtual meeting\": held as scheduled; a PCAST meeting has no energy subject and scope is not marked"),
    "P017": ({"dates": "missed", "next_step": "missed", "next_step_date": "missed"}, None,
             "\"will convene a technical conference ... on Tuesday, February 9, and Wednesday, February 10, 2027\": no date held, no next step"),
    "P019": ({"docket_ids": "wrong"}, None, "docket_ids \"OE EA-243-E\" from \"OE Docket No. EA-243-E\": the head is cut out of the middle"),
    "P021": ({"dates": "wrong"}, None,
             "meeting=2026-03-19 is past: \"The NRC hosted a public meeting on March 19, 2026 ... during the public comment period\"; the effective date is right"),
    "P022": ({"states": "missed"}, None,
             "states empty: \"in Honolulu County, Hawai'i\". The title names public scoping sessions and no meeting date is held; the text past the first paragraph is not in the row"),
    "P024": ({}, None, NONE + "; the why speaks of the summary (\"details are not given in the summary\"): the scorer saw the title only"),
    "P025": ({}, "joined", "figure_evidence runs the title into the sentence (\"...Environmental Assessment On November 30, 2023, ...\"); dates empty and the text past the first paragraph is not in the row (the same notice type states an EA date, see P055)"),
    "P026": ({}, "joined", "figure_evidence runs the title into the sentence (\"...Environmental Assessment On July 30, 2024, ...\"); dates empty and the text past the first paragraph is not in the row (see P055)"),
    "P028": ({"instrument": "wrong", "action_status": "wrong", "states": "unsupported"}, None,
             "\"Authorizes Strategic Petroleum Reserve Exchange\": an authorization held as announcement and announced; states LA stands nowhere in the row (only the title is kept)"),
    "P029": ({"instrument": "wrong", "docket_ids": "wrong", "sector": "wrong"}, None,
             "\"Issuance of Multiple Exemptions\" held as notice (an exemption issued is an order by the rules; the pattern reads the singular); docket_ids \"446\" from \"50-445 and 446\"; sector policy for NRC exemptions tagged nuclear"),
    "P030": ({"instrument": "wrong", "action_status": "wrong"}, None,
             "\"Draft report; request for comment.\" held as application and filed: \"request for\" matches the application rule; it is a draft report issued for comment"),
    "P032": ({"instrument": "wrong", "action_status": "wrong"}, None,
             "\"Notice of Reasonable Period of Time for Water Quality Certification Application\" held as application and filed; it sets the certifying agency's deadline and nothing is filed with FERC; the date is right"),
    "P033": ({"sector_tags": "unsupported"}, None,
             "sector_tags \"nuclear\": no word of the title, abstract or first paragraph says it (air standards delegated to a Washington State agency)"),
    "P034": ({}, None, NONE + "; \"This is the third of four consecutive weekly notifications\": one action on four rows, scored 6 each time (records.py groups them)"),
    "P035": ({"action_status": "wrong"}, "cut",
             "status withdrawn, but the proceeding \"has been initiated by the Commission\" with comments due \"November 9, 2026\": not yet terminated; figure_evidence starts in mid-number, \".2 feet msl; a reservoir\""),
    "P036": ({}, "cut", "figure_evidence starts in mid-word: \"ong, 4-foot-high flashboard section\"; the values are right"),
    "P037": ({"instrument": "wrong", "action_status": "wrong"}, "rule_line",
             "\"Notice of Existing Licensee's Failure To File a Timely Notice of Intent\" held as application and filed; no application exists; dates_evidence ends with footnote marks and a rule line"),
    "P038": ({"states": "wrong"}, None,
             "states IN;KY: the plan is \"for the Kentucky portion of the bi-state Louisville, Kentucky-Indiana\" area; Indiana stands only in the area's name"),
    "P040": ({"instrument": "wrong", "why": "unsupported"}, None,
             "\"Texas Energy Fund Loan For 452 MW\" held as announcement (award is the nearest; a judgment); why says \"dispatchable\" and \"in ERCOT\", the title says neither"),
    "P041": ({"figure_value": "missed", "figure_unit": "missed"}, None,
             "figure empty: \"to provide an incremental 183,100 dekatherms per day\" stands past the 4,000 characters the figure rule reads (printed text held)"),
    "P042": ({"instrument": "wrong", "dates": "missed"}, "cut",
             "\"Construction Permit and Record of Decision\", \"Notice; issuance.\" held as notice; \"The CP, which is immediately effective\", \"issued on September 28, 2026\": no effective date held; place_words starts \"preparation.'' The CP\""),
    "P045": ({"dates": "missed", "figure_value": "missed", "figure_unit": "missed", "significance": "too_high"}, None,
             "figure empty: \"536,903 dekatherms/day (Dth/day)\" in the first paragraph (the pattern reads \"dekatherms per day\" and \"Dth/d\"); \"Issuance of Final Order--June 17, 2027\" not held; 6 for a notice of schedule"),
    "P046": ({"action_status": "wrong"}, None, "\"CPUC Staff Issue Proposal Penalizing Liberty Utilities $16 Million\": a proposal held as announced"),
    "P047": ({"figure_value": "missed", "figure_unit": "missed"}, None,
             "figure empty: \"to provide 185,000 dekatherms per day of incremental firm natural gas transportation service\" stands past the lead the figure rule reads"),
    "P048": ({"states": "missed", "place_words": "missed", "figure_value": "missed", "figure_unit": "missed"}, None,
             "states and place_words empty: \"in Saratoga, Rensselaer, and Washington counties, New York\"; figure empty: \"two turbines with a combined capacity of 3.5 megawatts\""),
    "P049": ({"instrument": "wrong", "action_status": "wrong", "dates": "missed", "next_step_date": "wrong"}, None,
             "\"Notice of Scoping Comment Sessions and Environmental Site Review\" held as notice and issued (a meeting, scheduled); site review \"on Wednesday, October 14, 2026\" and PAD comments \"November 16, 2026\" not held, so the next step is a day late"),
    "P050": ({"states": "missed", "place_words": "missed"}, None,
             "states and place_words empty: \"On the Clark Fork River in Sanders County in the city of Thompson Falls, Montana\"; units' capacities are listed with no total, so no figure is right"),
    "P051": ({}, "cut", "figure_evidence cut at both ends: \"ced concrete dam ... step- up transf\"; 450 kW is right"),
    "P053": ({"dates": "missed"}, "joined",
             "schedule not held: draft supplemental EIS \"January 14, 2027\", final \"July 16, 2027\", \"Issuance of the License Order--October 21, 2027\"; dates_evidence runs the sentence before into its own after the footnote mark"),
    "P054": ({"significance": "too_high"}, "rule_line",
             "5 for a notice of schedule (a procedural step, 1 to 3 by the scorer's note); dates_evidence ends with a rule line; the dates and 319,000 Dth/d are right"),
    "P055": ({"dates": "missed", "next_step": "missed", "next_step_date": "missed"}, None,
             "\"Commission staff plans to issue an EA by December 15, 2026\": no date held, no next step (the whole printed text was read)"),
    "P057": ({"instrument": "wrong", "action_status": "wrong", "sector": "wrong"}, None,
             "\"NRC Proposes Rule\" held as announcement and announced (proposed_rule, proposed); sector policy though the title names uranium recovery"),
    "P058": ({"scope": "missed"}, None,
             "\"Streamline Radioactive Medical Treatment Regulations\": no energy subject and scope is not marked (the why itself says \"outside core power generation\")"),
    "P059": ({"instrument": "wrong", "action_status": "wrong", "sector": "wrong"}, None,
             "\"NRC Schedules Public Outreach to Discuss Grand Gulf Plant Performance\" held as announcement and announced (a meeting, scheduled: four words stand before \"to discuss\", the rule allows three); sector policy for a plant's oversight"),
    "P060": ({"sector": "wrong"}, None,
             "sector policy though the title names \"Electric Reliability\" (the same kind of release moved to grid conditions in session 3128's trial); the award and the figure are right"),
}
MODEL = ("significance", "sector", "why")
SPANS = ("dates_evidence", "next_step_evidence", "figure_evidence", "place_words")


def main():
    rows = json.load(open("runs/c910/policy_sample.json", encoding="utf-8"))
    assert len(rows) == 60 and set(FAULTS) <= {r["n"] for r in rows}
    os.makedirs(OUT_DIR, exist_ok=True)
    cols = ["n", "event_id", "source", "event_date", "agency", "text_seen", "scored"] + FIELDS + ["span_form", "note"]
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write("# The 60 rows of policy_actions read by hand on 2026-12-14 (chain 910, session 23002; docs/reviews/extraction-read-2026-12-14/policy_60.md): "
                "the sample of runs/c910/policy_draw.py from warehouse/output/policy_actions.csv (2,230 rows, run 20261213T153646Z). "
                "One grade a field: ok, wrong, missed, unsupported, na; significance ok, too_high, too_low, na; span_form ok, cut, joined, rule_line, na. "
                "text_seen: what the reader had (title only; row = title with abstract or first paragraph; row and printed text).\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        for r in rows:
            over, form, note = FAULTS.get(r["n"], ({}, None, NONE))
            scored = bool(r["significance"].strip())
            g = {}
            for c in FIELDS:
                if c == "scope":
                    g[c] = "ok"
                elif c in MODEL:
                    g[c] = "ok" if scored else "na"
                else:
                    g[c] = "ok" if r[c].strip() else "na"
            for c, v in over.items():
                assert c in FIELDS, c
                g[c] = v
            span = form or ("ok" if any(r[c].strip() for c in SPANS) else "na")
            seen = "row and printed text" if r["printed_text_local"] else ("row" if (r["abstract"] or r["first_paragraph"]) else "title only")
            assert len(note) < 300, (r["n"], len(note))
            assert chr(0x2014) not in note
            w.writerow([r["n"], r["event_id"], r["source"], r["event_date"][:10], r["agency"], seen, "yes" if scored else "no"]
                       + [g[c] for c in FIELDS] + [span, note])
    print("wrote", OUT, len(rows))


if __name__ == "__main__":
    main()
