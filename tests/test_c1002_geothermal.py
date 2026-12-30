"""Chain 1002 (session 44013): the composed pages of the geothermal thesis, held to its text as test_c1002_thesis_look.py holds the
first report's. Run it after every import of a new version (docs/state/c1002/tools/geo_import.mjs): it names each word of the
pages the new text no longer bears."""
import json
import re
import shutil
import subprocess
import unittest

from tests.test_c1002_thesis_look import FIG, MARK, SITE, read, strings

ROOT = SITE.parent
AT = SITE / "data" / "thesis"
MD = json.loads(read(AT / "next-generation-geothermal.json"))["md"]
DATA = json.loads(read(AT / "next-generation-geothermal.data.json"))
PAGES = {k: v for k, v in json.loads(read(AT / "next-generation-geothermal.pages.json")).items() if k != "about"}
# figures no line of the thesis holds as they stand, each with how it is worked out
WORKED = {"7,000": 7000, "446": 396 + 50, "14": 14, "160": 160, "148": round(15 * 365.25 / 37), "7.9": 7.9397, "2.3": 2.2982, "5.2": 5.2042,
          "693.0": 99000 * 7000 / 1e6, "178.7": 99000 * 7000 / 1e6 - 514.3, "552": 1054 - 36 - 466, "1.33": (7.2e9 / (658000 * 15) - 160) / 429.7,
          "43.1": (1528.8 - 1012.6) / (2210.9 - 1012.6), "3.24": 340 / 105, "1,483": 340000 / 229.3, "3,629": 3824.7 / 1.054, "6.9": 6.944, "445": (60.7 - 14) / 0.105,
          "116": 0.116 * 1000, "2004": next(q["year"] for q in DATA["additions_annual"] if q["year"] == 2004 and not q["added_nameplate_mw"]),
          "163.1": 141.1 + 22.0, "392": 200 * 9 / 5 + 32, "1,112": 600 * 9 / 5 + 32}
# words about the page's own drawing or rows
OWN = {"unknown.unit"}


def figures(s: str) -> set[str]:
    return {f.rstrip(",") for f in FIG.findall(re.sub(r"\b[TS]\d+\b", " ", MARK.sub(" ", s)))}


def rows_of_the_files():
    """the thesis's own data files, row by row: the marks of a row and its figures (version 3 left some figures of version 2 to the files)"""
    for k, table in DATA.items():
        if isinstance(table, list) and k not in ("sources_list", "rounds_investor"):
            for q in table:
                cells = [f"{v:,}" if isinstance(v, (int, float)) else str(v) for v in q.values()] + [str(v) for v in q.values()]
                yield set(re.findall(r"\b[STR]\d+\b", " ".join(cells))), {f for c in cells for f in figures(c)}


class TheWords(unittest.TestCase):
    def test_every_figure_is_the_thesis_s(self):
        known = figures(MD).union(*(fs for _, fs in rows_of_the_files()))
        self.assertEqual([f"{at}: {f}" for at, s in strings(PAGES) for f in sorted(figures(s)) if f not in known and f not in WORKED and at not in OWN and not re.search(r"\.(from|to|at)$", at)], [])

    def test_every_mark_has_its_line(self):
        lines = set(re.findall(r"^- \*\*([STR]\d+)\*\* ", MD, re.M)) | {"a"} | {q["id"] for q in DATA["sources_list"]}
        used = {i for _, s in strings(PAGES) for m in MARK.findall(s) for i in m.split(", ")}
        self.assertEqual(sorted(used - lines), [])
        self.assertGreater(len(used), 50)

    def test_a_marked_figure_stands_in_a_line_with_its_mark(self):
        body, lines = MD.split("## References")[0], [({"a", "T1", "T2", "T4"}, figures(q), True) for q in MD.split("## Appendix")[1].split("\n")]
        # a page's own "Sources: S201, S38." line speaks for the rows of its tables that carry no mark
        ids_of = lambda q: {i for m in MARK.findall(q) for i in m.split(", ")} | {i for l in re.findall(r"(?m)^Sources: (.+)$", q) for i in re.findall(r"[ST]\d+", l)}
        for part in re.split(r"(?m)^(?=## )", body):
            for q in part.split("\n"):
                if q.strip():
                    lines.append((ids_of(q) or (ids_of(part) if q.startswith("|") else set()), figures(q), chr(0x2020) in q))
        lines += [(ids, fs, True) for ids, fs in rows_of_the_files()]
        weak = []
        for at, s in strings(PAGES):
            last = 0
            for m in MARK.finditer(s):
                ids, claim = set(m.group(1).split(", ")), s[last:m.start()]
                last = m.end()
                for f in figures(claim) - set(WORKED):
                    if re.fullmatch(r"20[0123]\d|[1-9]|[12]\d|3[01]", f):
                        continue
                    if not any(f in fs and (ids & marks or ("a" in ids and ours)) for marks, fs, ours in lines):
                        weak.append(f"{at}: {f} [{', '.join(sorted(ids))}]")
        self.assertEqual(weak, [])


class TheDrawings(unittest.TestCase):
    def test_the_first_page_s_three_shares(self):
        """the first page's three bars and the text beside them, on the 27 companies in scope (version 7)"""
        count = {q["what"]: q["value"] for q in DATA["scope_counts"]}
        cap = [q for q in DATA["capital_category"] if q["in_scope_total_v5"] == "yes"]
        held = [q for q in DATA["contracts_buyers"] if q["in_niche_sum"] == "yes" and q["seller"] != "Zanskar"]
        money = count["private money of the companies in scope, all years"]
        year, fervo = sum(q["usd_million"] for q in cap), sum(q["usd_million"] for q in cap if q["who"].startswith("Fervo"))
        self.assertAlmostEqual(year, 3197.4, delta=0.06)
        self.assertAlmostEqual(fervo, 2594.9, delta=0.06)
        self.assertEqual((sum(q["mw"] for q in held), {q["seller"] for q in held}, money, count["of it Fervo Energy's"]), (1054, {"Fervo Energy"}, 1898, 1012.6))
        deck = " ".join(PAGES["niche"]["deck"])
        for f in (f"{100 * fervo / year:.1f}%", f"{count["Fervo Energy's share of it, on unrounded sums"]}%", f"{money:,.1f}", "1,054"):
            self.assertIn(f, deck)

    def test_the_boxes_and_the_years_make_the_same_sum(self):
        """the map: four boxes in scope and the money by year both make the whole; each year's column is the year in scope"""
        boxes, year = DATA["scope_boxes"], [q for q in DATA["scope_year"] if q["year"] != "all"]
        self.assertAlmostEqual(sum(q["first_tier_usd_million"] for q in boxes[:4]), 1898, delta=0.15)
        self.assertAlmostEqual(sum(q["in_scope_first_tier_usd_million"] for q in year), 1898, delta=0.15)
        self.assertEqual(sum(q["companies_in_scope"] for q in boxes[:4]), 27)
        for q in boxes[:4]:
            self.assertEqual(sum(len(q[k].split("; ")) for k in ("core_names", "not_proven_names") if q[k]), q["companies_in_scope"], q["segment"])
        self.assertEqual(len(boxes[4]["names_outside_every_count"].split("; ")), 11)

    def test_every_company_stands_once_everywhere(self):
        full, short = re.findall(r"(?m)^\*\*(.+?)\*\* \(.*\)\s*\n\*[A-Z][^*\n]*:\*", MD), list(PAGES["startups"]["why"])
        self.assertEqual((len(full), len(short)), (15, 24))
        no_card = {"Oriah Geothermal", "Exceed Geo Energy", "Invenergy Geothermal Development"}  # in scope, and the thesis has no card of theirs
        self.assertLess(no_card, set(short)); self.assertLess(set(full + short), {q["company"] for q in DATA["map_segments"]})
        short = [q for q in short if q not in no_card]
        for table in ("origins_place", "companies_table", "startups_card", "rounds_company"):
            self.assertEqual(sorted(full + short), sorted(q["company"] for q in DATA[table]), table)
        for name, *_ in PAGES["investors"]["rows"]:
            self.assertIn(name, {q["investor"] for q in DATA["investors_multi"]})
        says = PAGES["buyers"]["says"]  # the fourth line is empty: the contract it spoke of left the file
        self.assertEqual((len(says) - 1, says[3]), (len(DATA["contracts_buyers"]), ""))
        self.assertEqual(len(PAGES["exit"]["value"]["rows"]), len(DATA["fervo_value"]))
        self.assertEqual(len(PAGES["capital"]["stack"]["names"]), len(DATA["fervo_stack"]))
        self.assertEqual(sorted(i for _, rows in PAGES["cost"]["rows"] for i, *_ in rows if i < 100), list(range(len(DATA["cost_kw"]))))
        self.assertEqual([i for _, rows in PAGES["cost"]["rows"] for i, *_ in rows if i > 100], [15585])  # booked for the first block, USD 514.3 million over 33 MW
        self.assertAlmostEqual(514.3e6 / 33000, 15585, delta=2)
        self.assertEqual({k for k, *_ in PAGES["map"]["bar"]["parts"]}, {"Build and run the wells", "The rest of the chain"})
        self.assertNotIn("rounds_reported", DATA)

    def test_the_words_counted_from_the_files(self):
        place = [q["place_group"] for q in DATA["origins_place"] if q["status_v5"] in ("core", "in scope, not proven")]
        self.assertEqual((len(place), place.count("Texas"), place.count("one company in the state"), place.count("outside the US")), (24, 5, 5, 3))
        early = DATA["firstcheck_table"]
        self.assertEqual((len(early), set(PAGES["first"]["named"]) - {q["company"] for q in early}), (17, set()))
        self.assertEqual([k for k, v in PAGES["first"]["named"].items() if not v.startswith("No one")], ["Teverra", "Rodatherm Energy", "GA Drilling"])
        self.assertEqual((sum(q["private_money_usd_million"] > 0 for q in early), round(sum(q["private_money_usd_million"] for q in early), 1)), (7, 141.1))
        listed = [q for q in DATA["companies_table"] if q["status_v5"] in ("core", "in scope, not proven")]
        self.assertEqual((len(listed) + 3, sum(float(q["first_tier_usd_million"] or 0) > 0 for q in listed)), (27, 14))
        self.assertEqual(next(q["share_of_the_in_scope_first_tier_percent"] for q in DATA["scope_boxes"] if q["segment"] == "Build and run the wells"), 80.6)

    def test_the_return_and_the_cover(self):
        irr = {(q["case"][0] + q["case"][2:].split(", ")[-1][:10], q["years"], q["cost_usd_per_kw"]): q["internal_rate_of_return_percent"] for q in DATA["unit_model"]}
        self.assertEqual((irr[("1no credit", 15, 7000)], irr[("1production", 15, 7000)], irr[("1production", 15, 5500)]), (4, 7.7, 12.1))
        self.assertEqual(len(DATA["unit_model"]), 24)
        for c, *_ in PAGES["return"]["rows"]:
            self.assertEqual(len([q for q in DATA["unit_model"] if q["case"].startswith(c)]), 4, c)
        sale, run, credit = PAGES["return"]["year"]["sums"]
        self.assertIn(f"USD {sale}† per kW a year", MD); self.assertIn(f"USD {run} per kW a year", MD); self.assertIn(f"USD {credit}† per kW a year", MD); self.assertIn(f"USD {sale - run}†", MD)
        self.assertEqual((DATA["unit_cover"][0]["cover_in_year_1"], DATA["unit_cover"][0]["cover_in_year_15_if_revenue_falls_2_percent_a_year"], DATA["unit_cover"][1]["rate_percent"]), (1.47, 1.02, 6.944))
        self.assertEqual((len(PAGES["return"]["loan"]["rows"]), len(PAGES["compare"]["sales"]["names"])), (len(PAGES["return"]["loan"]["cover"]), 5 + 4))
        # the value of Fervo for each contracted kilowatt, as the thesis works it: shares, less cash, plus debt and project interests
        cash, debt, preferred, mw = PAGES["compare"]["sales"]["net"]
        self.assertAlmostEqual((DATA["fervo_value"][-1]["value_usd_million"] - cash + debt + preferred) / mw, 3.63, delta=0.005)

    @unittest.skipUnless(shutil.which("node"), "no node on this machine")
    def test_the_sum_a_reader_can_change_is_the_thesis_s(self):
        """site/lib/thesis/kilowatt.ts, run on all 24 cases of the thesis's own file"""
        src = """import { REVENUE, back, costFor, flows, yearly } from "./site/lib/thesis/kilowatt.ts";
const cases = JSON.parse(process.argv[1]), base = { revenue: REVENUE, run: 160, fall: 0, credit: "none", again: 0 };
console.log(JSON.stringify([cases.map((c) => yearly(flows({ ...base, cost: c.cost_usd_per_kw, years: c.years, ...(/production/.test(c.case) ? { credit: "production" } : /investment/.test(c.case) ? { credit: "investment" } : c.case[0] === "2" ? { fall: 0.02 } : c.case[0] === "3" ? { again: 0.25 } : c.case[0] === "4" ? { run: 46.7 / 0.105 } : {}) }))),
  back(flows({ ...base, cost: 7000, years: 15 })), back(flows({ ...base, cost: 5500, years: 15 })), yearly(flows({ ...base, years: 15, cost: costFor(6.944, { ...base, cost: 1, years: 15 }) })),
  ["none", "production", "investment"].map((credit) => yearly(flows({ ...base, cost: 7000, years: 15, credit, revenue: 7.2e9 / (658000 * 15) })))]));"""
        q = subprocess.run(["node", "--experimental-strip-types", "--no-warnings", "--input-type=module", "-e", src, json.dumps(DATA["unit_model"])], capture_output=True, text=True, encoding="utf-8", cwd=ROOT)
        self.assertEqual(q.returncode, 0, q.stderr)
        got, first, target, loan, earlier = json.loads(q.stdout)
        # the first three blocks sell at the earlier contracts' price: USD 7.2 billion over 658 MW and 15 years
        # version 7 prints none of the three; the earlier contracts' price is still worked, as a check on the sum
        self.assertEqual([round(v, 1) for v in earlier], [2.6, 6.3, 7.9])  # as version 3's page Return printed them
        for g, c in zip(got, DATA["unit_model"]):
            self.assertAlmostEqual(g, c["internal_rate_of_return_percent"], delta=0.0501, msg=c)
        self.assertEqual((round(first, 1), round(target, 1), round(loan, 3)), (11.1, 8.7, 6.944))

    def test_the_heat_and_the_incumbent(self):
        heat = PAGES["first"]["heat"]
        self.assertEqual((len(heat["rock"]), len(heat["tools"])), (6, 13))
        for who, what, say, *_ in heat["rock"] + heat["tools"]:  # each temperature the drawing reads out of its words is in the thesis, in Celsius
            for f in re.findall(r"\d+", say):
                self.assertRegex(MD, rf"(?<!\d){f}(?:°C| to |, and | )", (who, what))
        self.assertEqual(len(PAGES["first"]["buys"]["rows"]), len(DATA["supplier_kinds"]))
        line = {q["line"]: q for q in DATA["ormat_fervo"]}
        for k, _, _, one, other in PAGES["compare"]["rows"]:
            if k == "revenue of the whole company":
                continue  # Ormat's guidance, in the thesis and not in the file of the two
            for said, kept in ((one, line[k]["fervo_energy"]), (other, line[k]["ormat_technologies"])):
                self.assertEqual("" if said.startswith("no page") else round(sum(float(v.replace(",", "")) for v in said.split(" and ")), 3), kept if kept == "" else {536.9: 537.0}.get(kept, float(kept)), k)  # 317.5 and 219.5, each rounded by itself
        self.assertAlmostEqual(line["value of all shares"]["fervo_energy"] / line["value of all shares"]["ormat_technologies"], 0.9, delta=0.005)

    def test_no_dash_of_that_kind(self):
        for p in [*AT.glob("next-generation-geothermal*"), *(SITE / "components" / "thesis" / "paper" / "geo").glob("*")]:
            self.assertNotIn(chr(0x2014), read(p), p.name)


if __name__ == "__main__":
    unittest.main()
