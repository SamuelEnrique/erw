"""Session 28002 (chain 950, portable-laptop): mend 1 of docs/reviews/thesis-diagnosis-2026-12-17.md, the company list
of each niche in the store: its schema and validator (warehouse/thesis/company_list.py), its builder from the held
documents (warehouse/thesis/eval/company_lists.py) and the nine lists (warehouse/thesis/lists/companies/).

Energy Research Warehouse (ERW). No model call, no network: the lists are filled from chain 930's stored reports and
from nowhere else, and the validator opens each report to see that a cell's words stand in it. Every row quoted from a
report below stands in that report; the companies named Testco and Parentco are written for the test.
"""

import copy
import glob
import importlib.util
import json
import os
import sys
import unittest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.environ.setdefault("ERW_LOCK_EXEMPT", "1")


def _load(name, *path):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, *path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


CL = _load("thesis_company_list_28002", "warehouse", "thesis", "company_list.py")
BL = _load("thesis_company_lists_28002", "warehouse", "thesis", "eval", "company_lists.py")
ST = _load("thesis_stored_28002", "warehouse", "thesis", "eval", "stored.py")

DOC = "docs/state/c930/reports/testco.md"
PAGE = "https://testco.example/about"


def cell(value, said=None, **more):
    return dict({"value": value, "pages": [PAGE], "from": DOC, "said": said or f"Testco is {value}"}, **more)


def sound():
    """A small list with nothing wrong: one company of each kind of cell, and one plant."""
    companies = [
        {"name": "Testco Inc.", "status": cell("Private"), "owner": None,
         "round": cell("Series A, USD 10 million, May 2026", "Series A, USD 10 million, May 2026", date="2026-05", kind="Series A", amount="USD 10 million", **{"class": "equity round"}), "gaps": [], "leads": []},
        {"name": "Testco Terminal LLC", "status": cell("Subsidiary"), "owner": cell("Parentco", "a subsidiary of Parentco"),
         "round": {"applies": False, "why": "subsidiary"}, "gaps": [], "leads": []},
        {"name": "Parentco", "status": cell("Public", "| Parentco | NYSE: PCO | Public |", ticker="NYSE: PCO"), "owner": {"applies": False, "why": "listed"},
         "round": {"applies": False, "why": "listed"}, "gaps": [], "leads": []},
        {"name": "Quietco", "status": None, "owner": None, "round": None,
         "gaps": ["status: no try states it", "owner: no try's row names the owner", "round: no try gives a round with a date"],
         "leads": [{"cell": "round", "reader": "testco_try1 a", "says": "Quietco's round is missing"}]}]
    plants = [{"plant": "Testco Bay terminal", "counted": "testco_try1, the Companies table",
               "owner": cell("Testco Terminal LLC", "Owns the Testco Bay terminal", role="owner")}]
    return {"version": CL.VERSION, "key": "testco", "niche": "Test terminals", "geography": "United States", "built": "2026-12-18", "built_from": [DOC],
            "companies": companies, "plants": plants, "gaps": [f"Quietco: {g}" for g in companies[3]["gaps"]]}


def wrong(lst, held=None):
    return " / ".join(CL.validate(lst, held=held))


class TheSchema(unittest.TestCase):
    def test_a_sound_list_has_nothing_wrong(self):
        self.assertEqual(CL.validate(sound()), [])

    def test_an_empty_cell_is_listed_as_a_gap_or_the_list_is_wrong(self):
        for c in ("status", "owner", "round"):
            lst = sound()
            q = lst["companies"][3]
            q["gaps"] = [g for g in q["gaps"] if not g.startswith(c)]
            lst["gaps"] = [f"Quietco: {g}" for g in q["gaps"]]
            self.assertIn(f"the {c} is empty and not listed as a gap", wrong(lst), c)

    def test_a_filled_cell_is_not_also_a_gap(self):
        lst = sound()
        lst["companies"][0]["gaps"] = ["status: unsure"]
        lst["gaps"].append("Testco Inc.: status: unsure")
        self.assertIn("the status is filled and listed as a gap", wrong(lst))

    def test_a_filled_cell_needs_its_value_pages_document_and_words(self):
        for k in ("pages", "from", "said"):
            lst = sound()
            del lst["companies"][0]["status"][k]
            self.assertIn(f"a filled cell has no {k}", wrong(lst), k)

    def test_the_value_stands_in_the_documents_words(self):
        lst = sound()
        lst["companies"][0]["status"]["said"] = "Testco is a company"
        self.assertIn("the value 'Private' is not in the document's words", wrong(lst))

    def test_a_status_is_one_of_six(self):
        self.assertEqual(CL.STATUSES, ("Public", "Private", "Subsidiary", "Nonprofit", "State-owned", "Government"))
        lst = sound()
        lst["companies"][0]["status"] = cell("Not stated")
        self.assertIn("status 'Not stated' is not one of", wrong(lst))

    def test_a_public_company_needs_its_ticker(self):
        lst = sound()
        del lst["companies"][2]["status"]["ticker"]
        self.assertIn("a Public company has no ticker", wrong(lst))

    def test_no_round_applies_for_a_subsidiary_and_a_round_there_is_wrong(self):
        lst = sound()
        self.assertEqual(lst["companies"][1]["round"], {"applies": False, "why": "subsidiary"})
        lst["companies"][1]["round"] = copy.deepcopy(lst["companies"][0]["round"])
        # chain 975: a project company that took money from outside keeps it (Texas LNG); a listed company still carries none
        self.assertNotIn("carries a round", wrong(lst))
        lst["companies"][1]["status"]["value"] = "Government"
        self.assertIn("a Government company carries a round; no round applies", wrong(lst))

    def test_no_round_applies_must_fit_the_status(self):
        lst = sound()
        lst["companies"][0]["round"] = {"applies": False, "why": "subsidiary"}      # Testco Inc. is Private
        self.assertIn("'no round applies' ('subsidiary') does not fit the status 'Private'", wrong(lst))
        lst = sound()
        lst["companies"][0]["owner"] = {"applies": False, "why": "listed"}
        self.assertIn("'no owner applies' ('listed') does not fit the status 'Private'", wrong(lst))

    def test_a_round_carries_its_date_kind_amount_and_class(self):
        for date in ("2026", "2026-05", "2026-05-15"):
            lst = sound()
            lst["companies"][0]["round"]["date"] = date
            self.assertEqual(CL.validate(lst), [], date)
        for date in ("May 2026", "2026-13", "", None):
            lst = sound()
            lst["companies"][0]["round"]["date"] = date
            self.assertIn("the round has no date", wrong(lst), date)
        for k in ("kind", "amount", "class"):
            lst = sound()
            del lst["companies"][0]["round"][k]
            self.assertIn(f"the round has no {k}", wrong(lst), k)

    def test_a_subsidiary_needs_its_owner_or_a_gap(self):
        lst = sound()
        lst["companies"][1]["owner"] = None
        self.assertIn("Testco Terminal LLC: the owner is empty and not listed as a gap", wrong(lst))
        lst["companies"][1]["gaps"] = ["owner: no try's row names the owner"]
        lst["gaps"].append("Testco Terminal LLC: owner: no try's row names the owner")
        self.assertEqual(CL.validate(lst), [])

    def test_a_private_company_with_a_round_may_leave_its_owner_empty(self):
        lst = sound()
        self.assertIsNone(lst["companies"][0]["owner"])
        self.assertEqual(CL.validate(lst), [])
        lst["companies"][0]["round"] = None      # with no round held, the owner is wanted too
        lst["companies"][0]["gaps"] = ["round: no try gives a round with a date"]
        lst["gaps"].append("Testco Inc.: round: no try gives a round with a date")
        self.assertIn("Testco Inc.: the owner is empty and not listed as a gap", wrong(lst))

    def test_a_page_is_an_address_and_never_a_blocked_source(self):
        lst = sound()
        lst["companies"][0]["status"]["pages"] = ["S12"]
        self.assertIn("'S12' is not a page's address", wrong(lst))
        lst["companies"][0]["status"]["pages"] = ["https://pitchbook.com/profiles/company/1"]
        self.assertIn("is a source the tool does not read", wrong(lst))

    def test_a_company_is_listed_once(self):
        lst = sound()
        lst["companies"].append(dict(copy.deepcopy(lst["companies"][0]), name="Testco, Inc"))
        self.assertIn("listed twice", wrong(lst))

    def test_a_readers_lead_fills_nothing(self):
        lst = sound()
        q = lst["companies"][3]
        self.assertTrue(q["leads"])
        self.assertIsNone(q["round"])
        q["leads"].append({"cell": "round", "says": "no reader named"})
        self.assertIn("a lead needs its cell, its reader and what the reader says", wrong(lst))

    def test_a_plants_owner_is_a_company_of_the_list(self):
        lst = sound()
        lst["plants"][0]["owner"]["value"] = "Somebody Else LLC"
        self.assertIn("is not a company of the list", wrong(lst))

    def test_the_documents_words_name_the_plant(self):
        lst = sound()
        lst["plants"][0]["owner"]["said"] = "Owns a terminal on the bay"
        self.assertIn("the document's words do not name the plant", wrong(lst))

    def test_a_plant_whose_owner_is_not_held_is_a_gap(self):
        lst = sound()
        lst["plants"][0]["owner"] = None
        self.assertIn("its owner is empty and not listed as a gap", wrong(lst))
        lst["gaps"].append("plant Testco Bay terminal: no held words say whose it is")
        self.assertEqual(CL.validate(lst), [])

    def test_a_developer_or_an_operator_is_not_an_owner(self):
        self.assertEqual(CL.ROLES, ("owner", "developer", "operator"))
        for role in ("developer", "operator"):
            lst = sound()
            lst["plants"][0]["owner"]["role"] = role
            self.assertIn(f"the held words name its {role}, and the plant's owner is not listed as a gap", wrong(lst))
            lst["gaps"].append("plant Testco Bay terminal: testco_try1 says Testco Terminal LLC runs it; who owns it is not held")
            self.assertEqual(CL.validate(lst), [])
        lst = sound()
        lst["plants"][0]["owner"]["role"] = "builder"
        self.assertIn("role is 'builder'", wrong(lst))

    def test_the_lists_gaps_are_its_companies_and_its_plants_no_more_and_no_fewer(self):
        lst = sound()
        lst["gaps"] = lst["gaps"][1:]
        self.assertIn("is not in the list's gaps", wrong(lst))
        lst = sound()
        lst["gaps"].append("Nobody: status: stray")
        self.assertIn("belongs to no company and no plant", wrong(lst))
        lst = sound()
        lst["gaps"].append("missing company (a reader's lead): Otherco is missing (testco_try1 a)")
        self.assertEqual(CL.validate(lst), [])

    def test_the_gaps_are_counted_by_kind(self):
        lst = sound()
        lst["gaps"] += ["plant Other Bay: no held words say whose it is", "missing company (a reader's lead): Otherco is missing (testco_try1 a)"]
        self.assertEqual([k for k, _ in CL.gaps(lst)], ["status", "owner", "round", "plant", "missing"])
        n = CL.counts(sound())
        self.assertEqual((n["companies"], n["status"], n["owner"], n["owner_na"], n["round"], n["round_na"], n["plants"], n["plants_owned"], n["leads"]), (4, 3, 1, 1, 1, 2, 1, 1, 1))


class AgainstTheHeldDocument(unittest.TestCase):
    """With `held`, the validator opens the document a cell names: the cell's words stand there and its pages are cited there."""

    TEXT = ("| Parentco | NYSE: PCO | Public |\nTestco is Private\nTestco is Subsidiary; a subsidiary of Parentco\nOwns the Testco Bay terminal\n"
            "Series A, USD 10 million, May 2026\n- S1: " + PAGE + "\n")

    def held(self, path):
        if path != DOC:
            raise OSError(path)
        return self.TEXT, {PAGE}

    def test_a_list_whose_words_and_pages_stand_in_the_document_is_sound(self):
        self.assertEqual(CL.validate(sound(), held=self.held), [])

    def test_words_the_document_does_not_hold_are_refused(self):
        lst = sound()
        lst["companies"][1]["owner"] = cell("Parentco", "wholly owned by Parentco")
        self.assertIn("Testco Terminal LLC, owner: its words do not stand in " + DOC, wrong(lst, self.held))

    def test_a_page_the_document_does_not_cite_is_refused(self):
        lst = sound()
        lst["companies"][0]["status"]["pages"] = ["https://elsewhere.example/page"]
        self.assertIn("https://elsewhere.example/page is not a page " + DOC + " cites", wrong(lst, self.held))

    def test_a_document_the_store_does_not_hold_is_refused(self):
        lst = sound()
        lst["plants"][0]["owner"]["from"] = "docs/state/c930/reports/never_written.md"
        self.assertIn("is not held", wrong(lst, self.held))

    def test_a_held_document_is_a_file_inside_the_repository(self):
        for path in ("../outside.md", os.path.abspath(__file__)):
            with self.assertRaises(ValueError):
                CL.held_in_repo(path)
        text, urls = CL.held_in_repo("docs/state/c930/reports/lng_try5.md")
        self.assertIn("Owns the Sabine Pass terminal through Sabine Pass Liquefaction, LLC", text)
        self.assertTrue(urls)


class ReadingARow(unittest.TestCase):
    """What the builder reads off a stored row, and what it leaves alone."""

    def test_an_owner_is_read_only_from_a_form_that_says_it(self):
        for words, owner in (
                ("Owns the Elba Island Terminal; a wholly owned indirect subsidiary of Kinder Morgan, Inc.", "Kinder Morgan, Inc"),
                ("Joint venture of QatarEnergy (70%) and ExxonMobil (30%); first LNG from Train 1 on 30 March 2026", "QatarEnergy (70%) and ExxonMobil (30%)"),
                ("Owns and operates the Freeport LNG Terminal; its owners are Freeport LNG Investments (63.5%) and JERA (about 21.9%)", "Freeport LNG Investments (63.5%) and JERA (about 21.9%)"),
                ("Plans an LNG export terminal at Port Fourchon; its sole member is Argent LNG HoldCo LLC, in which Baker Hughes Energy Services LLC owns 5%", "Argent LNG HoldCo LLC"),
                ("Energy investment company owned by the Abu Dhabi National Oil Company; holds equity in Rio Grande LNG Trains 4 and 5", "Abu Dhabi National Oil Company"),
                ("Joint venture of Silex Systems (51%) and Cameco (49%), exclusive licensee of the SILEX laser technology", "Silex Systems (51%) and Cameco (49%)"),
                ("X's moonshot for the electric grid (X is a division of Google LLC)", "Google LLC")):
            self.assertEqual(BL.owner_in(words)[0], owner, words)

    def test_an_owner_shared_out_by_percentages_is_kept_in_the_rows_words(self):
        words = ("Owns and operates the Cove Point terminal in Calvert County, Maryland; BHE GT&S, an indirect wholly owned subsidiary of Berkshire Hathaway Energy Company, "
                 "owns 75% and Bowie Acquisitions LLC, an affiliate of Brookfield Asset Management Inc., 25%")
        owner, clause = BL.owner_in(words)
        self.assertTrue(owner.startswith("BHE GT&S") and owner.endswith("25%"), owner)      # not "Berkshire Hathaway Energy Company", which owns BHE GT&S
        self.assertEqual(BL.owner_in("Owned 65% by the KKR Partners, 25% by Sempra and 10% by ADIA; its subsidiary Port Arthur LNG, LLC owns the Port Arthur LNG Phase 1 project")[0],
                         "Owned 65% by the KKR Partners, 25% by Sempra and 10% by ADIA")

    def test_no_owner_is_worked_out_from_other_words(self):
        for words in ("Owns the Corpus Christi terminal and the general partner and 48.6% of the limited partner units of Cheniere Energy Partners",
                      "Develops the Rio Grande LNG terminal",
                      "Holds 25% of Sempra Infrastructure Partners since 12 November 2026",
                      "Sells RNG as fuel and produces dairy RNG, on its own and through joint ventures with bp and TotalEnergies",
                      "Sells gas to a subsidiary of Shell",
                      "Its BHE Renewables operates 10 geothermal plants, held by CE Generation, LLC",
                      "", None):
            self.assertIsNone(BL.owner_in(words), words)

    def test_a_round_is_read_only_from_a_cell_with_a_date(self):
        self.assertEqual(BL.round_in("Series B, USD 180 million, August 2026, led by Mitsubishi"), ("Series B", "USD 180 million", "2026-08"))
        self.assertEqual(BL.round_in("Strategic partnership with Energize Capital, May 2025"), ("Strategic partnership with Energize Capital", "not disclosed", "2025-05"))
        for no in ("not applicable (a subsidiary)", "not disclosed", "Not stated", "", "Series A, USD 5 million", {"missing": "not_disclosed"}, None):
            self.assertIsNone(BL.round_in(no), no)

    def test_a_readers_line_names_a_company_by_a_word_no_other_company_shares(self):
        shared = {"cheniere", "energy"}
        self.assertFalse(BL.names_company("Cheniere Energy Partners is called a subsidiary though it is listed", "Cheniere Energy, Inc.", shared))
        self.assertTrue(BL.names_company("Cheniere Energy Partners is called a subsidiary though it is listed", "Cheniere Energy Partners, L.P.", shared | {"partners"}))
        self.assertTrue(BL.names_company("Delfin shown as not disclosed though its release states USD 5 billion", "Delfin Midstream Inc."))
        self.assertFalse(BL.names_company("The LNG table lacks an owner column", "Golden Pass LNG"))

    def test_rows_that_name_one_company_are_one_company(self):
        def a_try(path, *names):
            return (path, {"incumbents": {"players": [{"name": n} for n in names]}}, "")

        def names(*tries):
            return [sorted(g["norms"].values()) for g in BL.groups_of(list(tries))]

        self.assertEqual(names(a_try("t1", "Golden Pass LNG Terminal"), a_try("t2", "Golden Pass LNG")), [["Golden Pass LNG", "Golden Pass LNG Terminal"]])
        self.assertEqual(names(a_try("t1", "California Bioenergy LLC (CalBio)"), a_try("t2", "CalBio")), [["CalBio", "California Bioenergy LLC (CalBio)"]])
        self.assertEqual(len(names(a_try("t1", "ERCOT (Electric Reliability Council of Texas)"), a_try("t2", "Electric Reliability Council of Texas, Inc. (ERCOT)"))), 1)
        self.assertEqual(len(names(a_try("t1", "Urenco USA"), a_try("t2", "Urenco"))), 2)      # a subsidiary is not its parent
        self.assertEqual(len(names(a_try("t1", "Cheniere Energy, Inc.", "Cheniere Energy Partners, L.P."))), 2)
        self.assertEqual(len(names(a_try("t1", "Sempra", "Sempra Infrastructure Partners, LP"), a_try("t2", "Sempra"))), 2)
        self.assertEqual(len(names(a_try("t1", "Pacific Gas and Electric Company (PG&E)"), a_try("t2", "PG&E Corporation"))), 2)      # nor is a parent its subsidiary


class TheNineLists(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lists = {k: CL.load(k) for k in BL.KEYS}
        cls.built = BL.build_all()

    def cells(self):
        for k, lst in self.lists.items():
            for c in lst["companies"]:
                for name in ("status", "owner", "round"):
                    if CL.filled(c[name]):
                        yield k, c["name"], name, c[name]
            for p in lst["plants"]:
                if CL.filled(p["owner"]):
                    yield k, p["plant"], "plant", p["owner"]

    def test_there_is_a_list_for_each_of_the_nine_niches_and_lng_is_first(self):
        self.assertEqual(BL.KEYS, ("lng", "queue", "ev", "rng", "geo", "tc", "curt", "pellets", "uranium"))
        self.assertTrue(all(self.lists.values()))
        self.assertEqual(sorted(os.path.basename(p) for p in glob.glob(os.path.join(CL.LISTS, "*.json"))), sorted([f"{k}.json" for k in BL.KEYS] + ["plants.json"]))

    def test_every_list_is_sound_against_the_documents_it_names(self):
        for k, lst in self.lists.items():
            self.assertEqual(CL.validate(lst, held=CL.held_in_repo), [], k)

    def test_the_lists_on_disk_are_what_the_builder_builds_today(self):
        for k in BL.KEYS:
            self.assertEqual(self.lists[k], json.loads(json.dumps(self.built[k])), k)

    def test_every_cell_was_read_in_a_stored_report_and_never_in_a_readers_verdict(self):
        n = 0
        for k, who, name, c in self.cells():
            n += 1
            self.assertRegex(c["from"], rf"^docs/state/c930/reports/{k}_try\d\.md$", (k, who, name))
            self.assertTrue(c["pages"], (k, who, name))
        self.assertEqual(n, 136 + 34 + 23 + 46)

    def test_what_the_lists_hold_and_what_they_lack(self):
        tot = {}
        for lst in self.lists.values():
            for a, b in CL.counts(lst).items():
                tot[a] = tot.get(a, 0) + b
        self.assertEqual({a: tot[a] for a in ("companies", "status", "owner", "owner_na", "round", "round_na", "plants", "plants_owned", "plants_named")},
                         {"companies": 151, "status": 136, "owner": 34, "owner_na": 58, "round": 23, "round_na": 88, "plants": 48, "plants_owned": 26, "plants_named": 20})
        self.assertEqual({a: tot[a] for a in ("gap_status", "gap_owner", "gap_round", "gap_plant", "missing")},
                         {"gap_status": 15, "gap_owner": 36, "gap_round": 40, "gap_plant": 22, "missing": 30})
        self.assertEqual({k: CL.counts(lst)["companies"] for k, lst in self.lists.items()},
                         {"lng": 24, "queue": 12, "ev": 15, "rng": 19, "geo": 21, "tc": 19, "curt": 19, "pellets": 3, "uranium": 19})

    def test_not_stated_and_not_disclosed_fill_no_cell(self):
        for k, who, name, c in self.cells():
            self.assertNotRegex(str(c["value"]), r"(?i)^not (?:stated|disclosed|applicable)", (k, who, name))
            if name == "round":
                self.assertRegex(c["date"], r"^\d{4}(-\d{2}(-\d{2})?)?$", (k, who))
                self.assertIn(c["class"], BL.money.NEW + BL.money.NOT_NEW, (k, who))

    def test_no_round_applies_for_every_subsidiary_and_listed_company(self):
        for k, lst in self.lists.items():
            for c in lst["companies"]:
                status = c["status"]["value"] if c["status"] else None
                if status in CL.NO_ROUND:
                    self.assertEqual(c["round"], {"applies": False, "why": CL.NO_ROUND[status]}, (k, c["name"]))
                else:
                    self.assertFalse(CL.not_applying(c["round"]), (k, c["name"]))

    def test_the_lng_terminals_and_their_owners(self):
        lng = self.lists["lng"]
        plants = {p["plant"]: p for p in lng["plants"]}
        owner = {n: (p["owner"]["value"], p["owner"]["role"]) for n, p in plants.items() if p["owner"]}
        self.assertEqual(owner["Sabine Pass terminal"], ("Cheniere Energy Partners, L.P.", "owner"))
        self.assertEqual(owner["Corpus Christi terminal"], ("Cheniere Energy, Inc.", "owner"))
        self.assertEqual(owner["Plaquemines"], ("Venture Global, Inc.", "owner"))
        self.assertEqual(owner["Elba Island Terminal"], ("Southern LNG Company, L.L.C.", "owner"))
        self.assertEqual(owner["Rio Grande LNG terminal"], ("NextDecade Corporation", "developer"))
        self.assertEqual(plants["Port Arthur LNG Phase 1"]["owner"]["from"], "docs/state/c930/reports/lng_try4.md")      # the last try left it out, and its reader said so
        self.assertIsNone(plants["Alaska LNG"]["owner"])
        self.assertIn("plant Alaska LNG: no stored try names it, so no held words say whose it is", lng["gaps"])
        self.assertIn("plant Rio Grande LNG terminal: lng_try5 says NextDecade Corporation develops it; who owns it is not held", lng["gaps"])
        self.assertEqual(len(plants), 19)

    def test_a_cell_its_own_trys_reader_called_wrong_is_emptied_and_the_reader_is_a_lead(self):
        lng = {c["name"]: c for c in self.lists["lng"]["companies"]}
        delfin = lng["Delfin Midstream Inc."]
        self.assertIsNone(delfin["round"])
        self.assertIn("round: lng_try5 gives one, and its reader writes: Delfin shown as not disclosed though its release states USD 5 billion", delfin["gaps"])
        self.assertTrue(any(l["says"].startswith("Delfin shown as not disclosed") for l in delfin["leads"]))
        self.assertNotIn("5 billion", json.dumps([delfin["status"], delfin["owner"], delfin["round"]]))      # the reader's figure fills nothing
        lou = lng["Louisiana LNG Infrastructure LLC"]
        self.assertIsNone(lou["owner"])
        self.assertTrue(any("omits Stonepeak and Williams" in g for g in lou["gaps"]))

    def test_cells_the_reports_do_hold(self):
        lng = {c["name"]: c for c in self.lists["lng"]["companies"]}
        self.assertEqual(lng["Cheniere Energy Partners, L.P."]["status"]["ticker"], "NYSE: CQP")
        self.assertEqual(lng["Golden Pass LNG"]["owner"]["value"], "QatarEnergy (70%) and ExxonMobil (30%)")
        self.assertEqual(lng["Southern LNG Company, L.L.C."]["round"], {"applies": False, "why": "subsidiary"})
        geo = {c["name"]: c for c in self.lists["geo"]["companies"]}
        r = geo["Quaise Energy"]["round"]
        self.assertEqual((r["kind"], r["amount"], r["date"], r["class"]), ("Series B", "USD 180 million", "2026-08-27", "equity round"))
        queue = {c["name"]: c for c in self.lists["queue"]["companies"]}
        self.assertEqual(queue["Piq Energy"]["round"]["date"], "2026-07")

    def test_the_companies_a_reader_of_the_last_try_named_as_missing_are_gaps_of_the_niche(self):
        for k, lst in self.lists.items():
            missing = [g for kind, g in CL.gaps(lst) if kind == "missing"]
            self.assertTrue(missing, k)
            self.assertTrue(all(g.startswith("missing company (a reader's lead): ") and g.endswith((" a)", " b)")) for g in missing), k)
        self.assertTrue(any("Alaska LNG is missing" in g for g in self.lists["lng"]["gaps"]))
        self.assertTrue(any("PowerGEM" in g for g in self.lists["queue"]["gaps"]))

    def test_the_gaps_document_is_the_lists_gaps(self):
        with open(BL.GAPS_DOC, encoding="utf-8") as f:
            self.assertEqual(f.read(), BL.gaps_doc(self.lists) + "\n")
        for k, lst in self.lists.items():
            for kind, g in CL.gaps(lst):
                self.assertIn(f"- {g}\n", open(BL.GAPS_DOC, encoding="utf-8").read(), (k, kind))
            break      # one niche read line by line is enough: the equality above holds the rest

    def test_the_plants_file_names_a_role_and_the_words_for_every_owner(self):
        with open(BL.PLANTS, encoding="utf-8") as f:
            plants = json.load(f)
        self.assertEqual(sorted(k for k in plants if not k.startswith("_")), sorted(BL.KEYS))
        for k in BL.KEYS:
            for p in plants[k]:
                self.assertTrue(p.get("counted"), p)
                if "owner" in p:
                    self.assertIn(p["role"], CL.ROLES, p)
                    self.assertTrue(p["said"] and p["from"].startswith("docs/state/c930/reports/"), p)
                else:
                    self.assertTrue(p["gap"], p)
        self.assertEqual([k for k in BL.KEYS if not plants[k]], ["queue", "ev", "tc"])

    def test_no_dash_the_repository_forbids(self):
        files = [os.path.join(ROOT, "warehouse", "thesis", "company_list.py"), os.path.join(ROOT, "warehouse", "thesis", "eval", "company_lists.py"), BL.GAPS_DOC, BL.PLANTS, __file__]
        files += [CL.path_of(k) for k in BL.KEYS]
        for p in files:
            with open(p, encoding="utf-8") as f:
                self.assertNotIn(chr(0x2014), f.read(), p)


class ForTheRun(unittest.TestCase):
    """The two pure helpers a run can call: the list as notes for the writer, and a finished report read against the list."""

    @classmethod
    def setUpClass(cls):
        cls.lng = CL.load("lng")
        with open(os.path.join(ROOT, "docs", "state", "c930", "reports", "lng_try5.md"), encoding="utf-8") as f:
            cls.report = ST.read(f.read())

    def test_the_writers_lines_say_what_is_held_and_what_is_not(self):
        lines = CL.lines_for_writer(self.lng).split("\n")
        self.assertEqual(len(lines), 1 + len(self.lng["companies"]) + len(self.lng["plants"]))
        self.assertIn("a cell marked not held is to be found, not assumed", lines[0])
        by = {l.split(" | ")[0]: l for l in lines[1:]}
        self.assertIn("Public (NYSE: CQP) | no owner applies | no round applies (listed)", by["- Cheniere Energy Partners, L.P."])
        self.assertIn("owner not held | latest round not held", by["- Delfin Midstream Inc."])
        self.assertIn("latest round: financing, USD 1.2 billion, 2026-05-15", by["- Caturus LLC"])
        self.assertIn("developer: NextDecade Corporation, owner not held", by["- plant Rio Grande LNG terminal"])
        self.assertTrue(by["- plant Alaska LNG"].endswith("owner not held"))
        self.assertIn("https://", by["- plant Sabine Pass terminal"])

    def test_a_finished_report_is_read_against_the_list(self):
        got = CL.check_report(self.report, self.lng)
        self.assertIn("Sempra Infrastructure Partners, LP", got["absent"])      # the reader of lng_try5 found it missing too
        self.assertIn(("Port Arthur LNG Phase 1", "Sempra Infrastructure Partners, LP"), got["plants"])
        self.assertNotIn("Cheniere Energy, Inc.", got["absent"])
        blank = copy.deepcopy(self.report)
        row = next(p for p in blank["incumbents"]["players"] if p["name"] == "Caturus LLC")
        row["status"], row["round"] = "Not stated", ""
        got = CL.check_report(blank, self.lng)
        self.assertIn(("Caturus LLC", "status", "Private"), got["blank"])
        self.assertIn(("Caturus LLC", "round", "financing, USD 1.2 billion, 2026-05-15"), got["blank"])

    def test_the_helpers_change_nothing(self):
        before = json.dumps(self.lng, sort_keys=True), json.dumps(self.report, sort_keys=True, default=str)
        CL.lines_for_writer(self.lng)
        CL.check_report(self.report, self.lng)
        self.assertEqual(before, (json.dumps(self.lng, sort_keys=True), json.dumps(self.report, sort_keys=True, default=str)))


if __name__ == "__main__":
    unittest.main()
