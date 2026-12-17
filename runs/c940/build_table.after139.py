"""Chain 925, Part C (session 24106): large_load_utility_filings, one table from the readers, with its coverage sheet.

Rows come from two kinds of reader, named in each row's x_reader:
- runs/c925/large_load_rows.py, over the sentences runs/c925/sec_fetch.py kept (runs/c925/extract/): every parent's
  10-Qs, 10-Ks (20-F, 40-F) and earnings 8-K exhibits from 1 January 2024;
- chain 900's three readers, whose patterns were written for one company's slides or releases each:
  runs/c900/sec_pipe/exelon_pipeline.csv, fe_pipeline.csv (both slides) and nwe_requests.csv (releases). For those
  three parents their earnings 8-K exhibits are taken from chain 900's reader, and the generic reader's rows from the
  same exhibits are left out; their 10-Qs and 10-Ks are the generic reader's. FirstEnergy's "total" cells (contracted
  plus pipeline, as the deck prints them) are left out: a row is one stage. Figures in percent, dollars or counts
  of studies are not MW and are left out.
- (session 24115) chain 900's PG&E table, warehouse/output/analysis_internal/pge_data_center_pipeline.csv, which only
  the data machine holds (runs/c900/pge_slides.py): PG&E's slides print each stage's MW without a unit beside it, so
  the generic reader finds nothing in them. When the file is there, its rows are taken (the deck's stage label as the
  stage words; "Total" left out) and the generic reader's rows from the same slides are left out; PG&E's releases and
  periodic filings stay the generic reader's. When it is not there, the coverage sheet says so.
A parent whose documents name no data-center or large load with a figure is one row saying so (status "none named").
Nothing is summed. No request.

    python -I runs/c925/build_table.py [--dir runs/c925/extract] [--out DIR] [--pge PATH]
Writes, in DIR (default runs/c925/table/): large_load_utility_filings.csv, coverage.csv, not_taken.csv.
On the data machine, runs/c925/write_internal.sh builds, checks and copies the one table under the lock (row C925-2).
"""
import collections
import csv
import datetime as dt
import hashlib
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
C900 = os.path.join(ROOT, "runs", "c900", "sec_pipe")
sys.path.insert(0, HERE)
spec = importlib.util.spec_from_file_location("c925_rows", os.path.join(HERE, "large_load_rows.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
COLS = R.COLS[:-1] + ["x_reader", "x_found_again"]
BESPOKE = {"exelon": "exelon_pipeline.csv", "firstenergy": "fe_pipeline.csv", "northwestern": "nwe_requests.csv"}
NOT_STATED_MEASURES = re.compile(r"high probability", re.I)  # advanced design or agreements together: no one class


def read_csv(p):
    return [r for r in csv.DictReader(ln for ln in open(p, encoding="utf-8") if not ln.startswith("#"))]


def base_row(slug, par, filed, url, form="8-K"):
    p = par.get(slug, {})
    return dict(event_date=filed, event_type="filing", entity_ids="", source="sec:edgar", source_url=url, x_parent=p.get("parent", slug),
                x_parent_cik=p.get("parent_cik", ""), x_slug=slug, x_form=form, x_accession="", x_period="", x_text="table or slide",
                x_stage_basis="the reader's measure", x_service_date_words="", x_service_year="", x_qualifier="",
                x_whose="the company's (its own deck)", x_sentence_sha1="")


def accession_of(url):
    """session 26023 (mend 121, C940-240): a filing's accession number from the folder of its SEC address
    (".../edgar/data/<cik>/<18 digits>/<document>"), as 0001993004-25-000023; "" when the address has no such folder."""
    m = re.search(r"/edgar/data/\d+/(\d{18})/", url or "")
    return f"{m.group(1)[:10]}-{m.group(1)[10:12]}-{m.group(1)[12:]}" if m else ""


def stage_from(measure):
    if NOT_STATED_MEASURES.search(measure):
        return "not stated", ""
    cls, words, _ = R.stage_of("", measure, measure, "")
    return cls, words


def exelon_party(scope):
    """session 26023 (mend 122, C940-243): the company of an Exelon deck's column. ComEd is named; "Exelon" (or none) is
    the parent, written as the parent's name; any other column (Mid-Atlantic, its utilities together) is the parent with
    the column beside it, as FirstEnergy's state columns are written."""
    if scope == "ComEd":
        return "Commonwealth Edison Co", "named"
    if scope in ("", "Exelon"):
        return "Exelon Corp", "the parent"
    return f"Exelon Corp ({scope})", f"the parent (the deck's {scope} column)"


def exelon_rows(par):
    out, skipped = [], []
    for r in read_csv(os.path.join(C900, BESPOKE["exelon"])):
        if r["unit"] not in ("GW", "MW") or not r["value"]:
            if r["value"]:
                skipped.append(dict(slug="exelon", filed=r["deck_filed"], doc_url=r["source_url"], figure=f"{r['value']} {r['unit']}", why="not MW (chain 900's reader)"))
            continue
        cls, words = stage_from(r["measure"])
        if cls == "not stated" and re.search(r"\bphase 1\b", r["measure"], re.I):  # session 26023 (mend 60): the decks' footnote,
            cls, words = "in study", "phase 1"  # "initial design is complete and deposits are collected"
        v = float(r["value"])
        x = base_row("exelon", par, r["deck_filed"], r["source_url"])
        named = {"ComEd": "Commonwealth Edison Co"}.get(r["scope"], "")
        party, basis = exelon_party(r["scope"])  # mend 122
        x.update(parties=party, mw=f"{v * (1000 if r['unit'] == 'GW' else 1):g}", status=cls,
                 x_utility_basis=basis, x_state="IL" if named else "",
                 x_state_basis="the named company's one state in EIA-861" if named else "not stated",
                 x_grid="PJM", x_grid_basis="the parent's operating companies' one balancing authority in EIA-861",
                 x_value_as_written=r["value"], x_unit_as_written=r["unit"], x_qualifier=r["bound"], x_measure_words=r["measure"][:80],
                 x_stage_words=words, x_period=r["quarter_reported"], x_reader="runs/c900/sec_pipe/exelon_pipeline.py (chain 900)",
                 x_found_again="yes" if r["value"] in r["x_words"] else "no: figure")
        out.append(x)
    return out, skipped


def fe_rows(par):
    out, skipped = [], []
    for r in read_csv(os.path.join(C900, BESPOKE["firstenergy"])):
        if r["kind"] == "none" or not r["value"]:
            continue
        if r["measure"] == "total" or r["unit"] not in ("GW", "MW"):
            skipped.append(dict(slug="firstenergy", filed=r["deck_filed"], doc_url=r["source_url"], figure=f"{r['value']} {r['unit']}",
                                why="a total of two stages (the deck's)" if r["measure"] == "total" else "not MW (chain 900's reader)"))
            continue
        if "(as the deck of" in r["measure"]:  # mend 133 (C940-304): "(11,130 MW vs. 6,115 MW)", "80+ GW at 3/31/25 vs. 70+ GW at
            skipped.append(dict(slug="firstenergy", filed=r["deck_filed"], doc_url=r["source_url"], figure=f"{r['value']} {r['unit']}",  # 12/31/24":
                                why="an earlier value the filing compares with (chain 900's reader)"))  # the earlier value is not taken (rule 2)
            continue
        v = float(r["value"])
        x = base_row("firstenergy", par, r["deck_filed"], r["source_url"])
        if r["kind"] == "table":
            cls = {"contracted": "under agreement", "pipeline": "asked"}[r["measure"]]
            words = "Contracted" if r["measure"] == "contracted" else "Pipeline"
            st = r["scope"] if r["scope"] in R.STATES.values() else ""  # "FE" is the deck's company-wide column, not a state
            x.update(parties="FirstEnergy Corp" + (f" ({st})" if st else ""), x_utility_basis="the parent (the deck's state column)" if st else "the parent",
                     x_state=st, x_state_basis="the deck's state column" if st else "not stated", x_service_date_words=r["horizon"],
                     x_service_year=r["horizon"][:4], x_measure_words=f"cumulative data center demand, {r['measure']}", x_stage_words=words)
        else:
            cls, words = stage_from(r["measure"])
            x.update(parties="FirstEnergy Corp", x_utility_basis="the parent", x_state="", x_state_basis="not stated",
                     x_measure_words=r["measure"][:80], x_stage_words=words)
            m = re.search(r"\b(beyond )?(20\d\d)F\b", r["measure"])
            if m:  # session 26023 (mend 59): "beyond 2029F" names no year
                x.update(x_service_date_words=m.group(0), x_service_year="" if m.group(1) else m.group(2))
        x.update(mw=f"{v * (1000 if r['unit'] == 'GW' else 1):g}", status=cls, x_grid="PJM",
                 x_grid_basis="the parent's operating companies' one balancing authority in EIA-861",
                 x_value_as_written=r["value"], x_unit_as_written=r["unit"], x_qualifier=r["bound"], x_period=r["quarter_reported"],
                 x_reader="runs/c900/sec_pipe/fe_pipeline.py (chain 900)",
                 x_found_again=("yes" if (r["value"] in r["x_words"] or r["value"].replace(",", "") in r["x_words"].replace(",", "")) else "no: figure")
                 if r["x_words"] else "(table cell: chain 900's x_check " + (r["x_check"] or "blank") + ")")
        out.append(x)
    return out, skipped


PGE_TABLE = os.path.join(ROOT, "warehouse", "output", "analysis_internal", "pge_data_center_pipeline.csv")
PGE_STAGE = {"Intake & Preliminary Engineering": "asked", "Application & Preliminary Engineering": "asked",
             "Final Engineering": "in study", "Interconnection Construction Agreement": "under agreement",
             "Construction": "under agreement"}  # by the first stage the label names, as the generic list classes the words


def pge_rows(par, path):
    """PG&E's slides, as chain 900's table holds them: one row a stage, column date and deck (a deck prints the quarter
    before and the quarter, so a quarter can stand twice, as first printed and as restated)."""
    out, skipped = [], []
    if not os.path.exists(path):
        return out, skipped, False
    for r in read_csv(path):
        url = r["source_url"]
        if r["stage"] == "Total" or r["stage"] not in PGE_STAGE:
            skipped.append(dict(slug="pge", filed=r["deck_filed"], doc_url=url, figure=f"{r['mw']} MW ({r['stage']})",
                                why="a total of the stages (the deck's)" if r["stage"] == "Total" else "a stage label not in the list"))
            continue
        x = base_row("pge", par, r["deck_filed"], url)
        v = int(str(r["mw"]).replace(",", ""))
        x.update(parties="Pacific Gas & Electric Co.", mw=str(v), status=PGE_STAGE[r["stage"]], x_utility_basis="named",
                 x_state="CA", x_state_basis="the named company's one state in EIA-861", x_grid="CISO",
                 x_grid_basis="the named company's balancing authority in EIA-861", x_value_as_written=f"{v:,}", x_unit_as_written="MW",
                 x_measure_words="Data Center Pipeline, " + r["stage"], x_stage_words=r["stage"], x_stage_basis="the deck's stage label",
                 x_period=r["as_of"], x_reader="runs/c900/pge_slides.py (chain 900), warehouse/output/analysis_internal/pge_data_center_pipeline.csv",
                 x_found_again="yes" if (f"{v:,}" in r["x_words"] or str(v) in r["x_words"]) else "no: figure")
        if r.get("x_note"):
            x["x_found_again"] += " (" + r["x_note"][:90] + ")"
        out.append(x)
    return out, skipped, True


def pge900_of(path):
    """session 26023 (mend 119): each deck chain 900's PG&E table reads, with every value it gives, totals too."""
    out = {}
    if os.path.exists(path):
        for r in read_csv(path):
            out.setdefault(r["source_url"], set()).add(float(str(r["mw"]).replace(",", "")))
    return out


def pge_generic_kept(x, pge900):
    """session 26023 (mend 119): a generic row from a PG&E deck that chain 900's table reads is kept when that table
    gives no value equal to it in that deck and it does not continue the figure before it (the pipeline table's
    columns); the slide's other words are then the generic reader's ("Energized first 40 MW data center")."""
    return (x["source_url"] in pge900 and bool(x["mw"]) and float(x["mw"]) not in pge900[x["source_url"]]
            and not x["x_measure_words"].startswith("(continues the figure before it)"))


def not_taken_900(skipped, x, why):
    """session 26023 (mend 139, C940-379): a generic row left out because the figure is chain 900's readers' (or a PG&E
    deck's) is listed in not_taken.csv with that reason, once a document and figure; it had been left out with none."""
    d = dict(slug=x["x_slug"], filed=x["event_date"], doc_url=x["source_url"],
             figure=f"{x['x_value_as_written']} {x['x_unit_as_written']}", why=why)
    if d not in skipped:
        skipped.append(d)


def staged_copy(x):
    """session 26023 (mend 120): the stage a generic row dropped for chain 900's copy offers it: its status and stage
    words when the stage word is in the figure's own measure words, else None."""
    w = x.get("x_stage_words", "").strip().lower()
    m = x.get("x_measure_words", "")
    if x["status"] in ("not stated", "none named") or not w or m.startswith("(continues") or w not in m.lower():
        return None  # a copy that continues the figure before it takes that figure's words, not its own
    return x["status"], x["x_stage_words"]


def take_staged_copy(x, staged):
    """session 26023 (mend 120): a chain 900 row read not stated takes the stage of a staged generic copy of the same
    document and MW (one stage only; two copies that disagree give none)."""
    got = staged.get((x["source_url"], float(x["mw"]))) if x["status"] == "not stated" and x["mw"] else None
    if got and len(got) == 1:
        (x["status"], x["x_stage_words"]), = got
        x["x_stage_basis"] = "another sentence of the same document, as the generic reader reads it"
        return True
    return False


def nwe_rows(par, ops, ul):
    """NorthWestern's releases: chain 900's reader kept each figure's whole sentence; the generic reader reads those
    sentences, so the stage and date words are found the same way as every other parent's."""
    out, skipped, seen = [], [], set()
    src = read_csv(os.path.join(C900, BESPOKE["northwestern"]))
    st900 = {(r["release_filed"], r["x_words"], r["value"].replace(",", "")): r["stages"] for r in src}
    for r in src:
        if not r["x_words"] or (r["release_filed"], r["x_words"]) in seen:
            continue
        seen.add((r["release_filed"], r["x_words"]))
        rec = dict(slug="northwestern", form="8-K", accession="", filed=r["release_filed"], period="", doc_url=r["source_url"],
                   sentence=r["x_words"], context="")
        rs, sk = R.rows_of(rec, ops, ul, par)
        for x in rs:
            x["x_reader"] = "runs/c900/sec_pipe/nwe_requests.py's sentences, read by runs/c925/large_load_rows.py"
            k = (r["release_filed"], r["x_words"], x["x_value_as_written"].replace(",", ""))
            if x["status"] == "not stated" and st900.get(k):
                # chain 900 kept part of the sentence ("Quantica Infrastructure to evaluate ..."); its stage column read the whole
                x["status"], x["x_stage_words"] = stage_from(st900[k])
                x["x_stage_basis"] = "chain 900's reader, its stage column (the words are outside the part of the sentence it kept)"
        out += rs
        skipped += sk
    return out, skipped


def bespoke_mw():
    """{(url, MW)} of every figure chain 900's Exelon and FirstEnergy readers took, totals and percents included (a
    figure they read and left out on purpose stays out)."""
    out = set()
    for f in (BESPOKE["exelon"], BESPOKE["firstenergy"]):
        for r in read_csv(os.path.join(C900, f)):
            try:
                v = float(str(r["value"]).replace(",", ""))
            except ValueError:
                continue
            out.add((r["source_url"], v * (1000 if r["unit"] == "GW" else 1)))
            out.add((r["source_url"], v))  # a percent or count printed beside a MW figure of the same number
    return out


def fill_kind(x):
    """Chain 900's readers' rows take their load kind by the measure words they read; a "none named" row, which has no
    figure, takes none (mend 113)."""
    if not x.get("x_load_kind") and x["status"] != "none named":
        x["x_load_kind"] = R.load_kind("", x["x_measure_words"], x["x_measure_words"], "") + ", the reader's measure"


def drop_repeats(rows, skipped):
    """Session 26005: a figure a document repeats (same MW, stage, state, date words, period and reader) is one row; the
    repeats go to skipped. Session 26023 (mend 98): two figures whose kinds come from table labels right before them,
    with different first words ("Oil + Gas 101 4 GW", "Other 27 4 GW"), are two rows."""
    def first_label(x):
        lab = re.search(r"\(the label right before it: (\w+)", x.get("x_load_kind", ""))
        return lab.group(1).lower() if lab else ""

    def base(x):
        return (x["source_url"], x["mw"], x["status"], x.get("x_period", ""), x.get("x_reader", "")[:40])

    stated = collections.defaultdict(lambda: collections.defaultdict(list))  # mend 102: the states each figure is given
    for x in rows:
        if x.get("x_state", "") and x["status"] != "none named" and x["mw"]:
            stated[base(x)][x["x_state"]].append((x.get("x_service_date_words", ""), first_label(x)))

    def stated_labels(x):  # mend 107: date words agree when equal or one copy's are empty
        d = x.get("x_service_date_words", "")
        st = {k: {lab for dw, lab in v if not d or not dw or dw == d} for k, v in stated.get(base(x), {}).items()}
        st = {k: v for k, v in st.items() if v}
        return set().union(*st.values()) if len(st) == 1 else None
    staged = collections.defaultdict(list)  # mend 103: the generic reader's copies that give a stage
    for x in rows:
        if x.get("x_reader", "") == "runs/c925/large_load_rows.py" and x["status"] not in ("none named", "not stated") and x["mw"]:
            staged[(x["source_url"], x["mw"], x.get("x_period", ""))].append(x)

    def staged_copy(x):
        if x.get("x_reader", "") != "runs/c925/large_load_rows.py" or x["status"] != "not stated" or not x["mw"]:
            return False
        for y in staged.get((x["source_url"], x["mw"], x.get("x_period", "")), []):
            if all(not x.get(c, "") or x.get(c, "") == y.get(c, "") or not y.get(c, "") for c in ("x_state", "x_service_date_words")) \
                    and (not first_label(x) or first_label(x) == first_label(y)):
                return True
        return False

    seen_fig, kept = {}, []
    for x in rows:
        if staged_copy(x):
            skipped.append(dict(slug=x["x_slug"], filed=x["event_date"], doc_url=x["source_url"],
                                figure=f"{x['x_value_as_written']} {x['x_unit_as_written']}",
                                why="a repeat of the same figure in the same document (another copy gives its stage)"))
            continue
        k = (x["source_url"], x["mw"], x["status"], x.get("x_state", ""), x.get("x_service_date_words", ""), x.get("x_period", ""), x.get("x_reader", "")[:40])
        first = first_label(x)
        labs = seen_fig.get(k)
        sl = stated_labels(x) if not x.get("x_state", "") else None
        if sl is not None:  # mend 102: the copy that names no state
            labs = sl | (labs or set())
        if x["status"] != "none named" and x["mw"] and labs is not None and (not first or "" in labs or first in labs):
            skipped.append(dict(slug=x["x_slug"], filed=x["event_date"], doc_url=x["source_url"],
                                figure=f"{x['x_value_as_written']} {x['x_unit_as_written']}", why="a repeat of the same figure in the same document"))
            continue
        seen_fig.setdefault(k, set()).add(first)
        kept.append(x)
    return kept


def retrieved_line(d, pge_path, c900=C900):
    """Chain 940 (session 26023, mend 124, C940-256): the header's Retrieved line says when the documents were fetched
    (rule 5), not when the table was built: the range of fetched_utc over the manifest's documents read (status 200),
    and for chain 900's readers the time each of their tables' own header gives."""
    parts = []
    mp = os.path.join(d, "manifest.csv")
    if os.path.exists(mp):
        with open(mp, encoding="utf-8", newline="") as f:
            ok = [r["fetched_utc"] for r in csv.DictReader(f) if r.get("status") == "200" and r.get("fetched_utc")]
        if ok:
            parts.append(f"the {len(ok):,} SEC documents read were fetched {min(ok)} to {max(ok)} (UTC; each document's"
                         f" fetched_utc in {os.path.relpath(mp, ROOT).replace(os.sep, '/')})")
    for name, f in (("Exelon's decks", os.path.join(c900, "exelon_pipeline.csv")),
                    ("FirstEnergy's decks", os.path.join(c900, "fe_pipeline.csv")),
                    ("NorthWestern's releases", os.path.join(c900, "nwe_requests.csv")), ("PG&E's table", pge_path)):
        if not os.path.exists(f):
            continue
        head = ""
        for ln in open(f, encoding="utf-8"):
            if not ln.startswith("#"):
                break
            head += ln
        m = re.search(r"fetched (\d{4}-\d\d-\d\d \d\d:\d\d UTC)", head)
        if m:
            parts.append(f"{name} fetched {m.group(1)}")
        else:
            m = re.search(r"# Retrieved: (\S+) \(UTC\)", head)
            if m:
                parts.append(f"{name} retrieved {m.group(1)}")
    return "# Retrieved: " + ("; ".join(parts) if parts else "no fetch time found") + (" (chain 900's as each of its tables' own header gives)" if len(parts) > 1 else "") + "\n"


def main():
    a = sys.argv[1:]
    d = a[a.index("--dir") + 1] if "--dir" in a else os.path.join(HERE, "extract")
    outdir = a[a.index("--out") + 1] if "--out" in a else os.path.join(HERE, "table")
    pge_path = a[a.index("--pge") + 1] if "--pge" in a else PGE_TABLE
    note = a[a.index("--reader-note") + 1] if "--reader-note" in a else ""  # where the sentences came from, when not the fetch
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ops, ul, par = R.companies()
    generic, skipped, docs = R.build(d) if os.path.isdir(d) else ([], [], [])
    bespoke_urls = {r["source_url"] for f in BESPOKE.values() for r in read_csv(os.path.join(C900, f))}
    taken900 = bespoke_mw()  # session 26003: (url, MW) of each figure chain 900's deck readers took
    staged900 = {}  # session 26023 (mend 120): (url, MW) -> the stages the dropped generic copies give in their own words
    pge900 = pge900_of(pge_path)  # session 26023 (mend 119)
    rows = []
    for x in generic:
        if x["x_slug"] in BESPOKE and x["status"] == "none named":
            continue
        if x["x_slug"] in BESPOKE and x["source_url"] in bespoke_urls:
            if x["x_slug"] != "northwestern" and (x["source_url"], float(x["mw"])) in taken900 and staged_copy(x):
                staged900.setdefault((x["source_url"], float(x["mw"])), set()).add(staged_copy(x))  # mend 120
            if x["x_slug"] == "northwestern" or (x["source_url"], float(x["mw"])) in taken900:
                not_taken_900(skipped, x, "NorthWestern's releases are chain 900's reader's" if x["x_slug"] == "northwestern"
                              else "a figure chain 900's reader of this deck takes (its row)")  # mend 139
                continue  # session 24117: the figures chain 900's readers took are theirs
            note_900 = " (a figure of a deck chain 900's reader read but did not take)"
        else:
            note_900 = ""
        if x["x_slug"] == "pge" and os.path.exists(pge_path) and re.search(r"presentation", x["source_url"], re.I):
            if not pge_generic_kept(x, pge900):
                not_taken_900(skipped, x, ("a PG&E deck figure chain 900's table gives, or one continuing the figure before it"
                                           if x["source_url"] in pge900 else "a PG&E deck chain 900's table does not read"))  # mend 139
                continue  # PG&E's slides are chain 900's table's
            note_900 = " (a figure of a PG&E deck that chain 900's table does not give)"  # mend 119
        x["x_reader"] = "runs/c925/large_load_rows.py" + (" over " + note if note else "") + note_900
        rows.append(x)
    for f in (exelon_rows, fe_rows):
        rs, sk = f(par)
        own = {(x["source_url"], float(x["mw"])) for x in rs if x["mw"] and x["status"] != "not stated"}
        for x in rs:  # mend 120, where chain 900's reader gives that document and MW no stage of its own
            if x["mw"] and (x["source_url"], float(x["mw"])) not in own:
                take_staged_copy(x, staged900)
        rows += rs
        skipped += sk
    rs, sk = nwe_rows(par, ops, ul)
    rows += rs
    skipped += sk
    rs, sk, pge_held = pge_rows(par, pge_path)
    rows += rs
    skipped += sk
    for x in rows:
        fill_kind(x)
        if not x.get("x_accession"):
            x["x_accession"] = accession_of(x.get("source_url", ""))  # mend 121: chain 900's rows and NorthWestern's left it blank
        if not x.get("event_id"):
            x["event_id"] = "c925:" + hashlib.sha1("|".join([x["source_url"], x["x_measure_words"], x["x_value_as_written"], x.get("x_state", ""),
                                                              x.get("x_service_date_words", "")]).encode()).hexdigest()[:16]
    # session 26019: a deck that prints the quarter before and the quarter can give one stage the same figure in both
    # columns (PG&E's); the two rows differ only by x_period, which then joins the id of the later ones
    used = collections.Counter()
    for x in rows:
        used[x["event_id"]] += 1
        if used[x["event_id"]] > 1:
            x["event_id"] = "c925:" + hashlib.sha1("|".join([x["event_id"], x.get("x_period", ""), str(used[x["event_id"]])]).encode()).hexdigest()[:16]
    rows = drop_repeats(rows, skipped)
    # a "none named" row stands only where no reader found a row for the parent
    have = {x["x_slug"] for x in rows if x["status"] != "none named"}
    rows = [x for x in rows if x["status"] != "none named" or x["x_slug"] not in have]
    rows.sort(key=lambda r: (r["x_slug"], r["event_date"], r["source_url"], r["event_id"]))
    os.makedirs(outdir, exist_ok=True)
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    p = os.path.join(outdir, "large_load_utility_filings.csv")
    with open(p, "w", newline="", encoding="utf-8") as f:
        f.write("# Energy Research Warehouse (ERW): large_load_utility_filings, data-center and large load as investor-owned utility parents' SEC filings state it (INTERNAL: outside coverage, the live set and every release; read by no page)\n")
        f.write("# Shape: events (docs/datastandard.md); one row a MW or GW figure of load a filing states, or one row for a parent whose filings name none (status 'none named'). mw is the figure as written, GW times 1,000. status: asked, in study, under agreement, in service or not stated, by the word list of runs/c925/large_load_rows.py; x_stage_words are the filing's own words. Never summed across utilities, stages or filings.\n")
        f.write(retrieved_line(d, pge_path))
        f.write(f"# Built: {now} (UTC) by runs/c925/build_table.py (chain 925): runs/c925/large_load_rows.py over {os.path.relpath(d, ROOT)} (runs/c925/sec_fetch.py, through warehouse/connectors/sec_edgar.py's client) and chain 900's readers (runs/c900/sec_pipe/)\n")
        f.write("# Source: sec:edgar, each row's source_url. License: public (the SEC's Website Dissemination sentence, the license record's read of the publisher). Method: docs/methods/large_load_utility_filings.md (a draft, for after the freeze).\n")
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(outdir, "not_taken.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["slug", "filed", "doc_url", "figure", "why"], lineterminator="\n")
        w.writeheader()
        w.writerows(skipped)
    # the coverage sheet: every parent of the list, what was read, rows, or none
    cov = []
    wlp = os.path.join(HERE, "filings_worklist.csv")
    wl = R.read_csv(wlp) if os.path.exists(wlp) else []
    # chain 940 (session 26011): Part B's second work list and its note for each parent (what was checked, and why a
    # parent has no rows or was not read)
    wlb = os.path.join(ROOT, "runs", "c940", "partb", "worklist_b.csv")
    wl += R.read_csv(wlb) if os.path.exists(wlb) else []
    wld = os.path.join(ROOT, "runs", "c940", "partd", "worklist_d.csv")  # Part D: 2022 and 2023 (session 26018)
    wl += R.read_csv(wld) if os.path.exists(wld) else []
    nb = os.path.join(ROOT, "docs", "state", "c940", "partb_notes.csv")
    notes = {r["slug"]: r["note"] for r in R.read_csv(nb)} if os.path.exists(nb) else {}
    for u in R.read_csv(os.path.join(ROOT, "docs", "state", "c925", "utility_list.csv")):
        s = u["slug"]
        dd = [x for x in docs if x["slug"] == s and x.get("kind") != "index"]
        ok = [x for x in dd if x.get("status") == "200"]
        # mend 134 (C940-314): an 8-K whose index was not answered is a filing no document of which was read: a failed document
        ixf = [x for x in docs if x["slug"] == s and x.get("kind") == "index" and x.get("status") != "200"]
        qs = sorted({x["period"][:7] for x in ok if x["form"] in ("10-Q", "10-K", "20-F", "40-F") and x["period"]})
        rr = [x for x in rows if x["x_slug"] == s and x["status"] != "none named"]
        bespoke = BESPOKE.get(s, "") or (("runs/c900/pge_slides.py's table" + ("" if pge_held else " (not on this machine: PG&E's slides not read)"))
                                         if s == "pge" else "")
        held = BESPOKE.get(s) or (s == "pge" and pge_held)  # a reader of chain 900's whose rows are here
        state = ("rows" if rr else "none named") if (ok or (held and rr)) else ("rows from passages; documents not read" if rr else "not read")
        cov.append(dict(rank=u["rank"], slug=s, parent=u["parent"], cik=u["cik"], documents_read=len(ok), documents_failed=len(dd) - len(ok) + len(ixf),
                        periodic_periods_listed=";".join(listed := sorted({x["period"][:7] for x in wl if x["slug"] == s and x["kind"] == "periodic" and x["period"]})),
                        periodic_periods_read=";".join(qs), periodic_periods_not_read=";".join(q for q in listed if q not in qs), first_filed=min((x["filed"] for x in ok), default=""),
                        last_filed=max((x["filed"] for x in ok), default=""), rows=len(rr),
                        rows_by_status=";".join(f"{k} {sum(1 for x in rr if x['status'] == k)}" for k in ("asked", "in study", "under agreement", "in service", "not stated") if any(x["status"] == k for x in rr)),
                        chain900_reader=bespoke, state=state, note=notes.get(s, "")))
    with open(os.path.join(outdir, "coverage.csv"), "w", newline="", encoding="utf-8") as f:
        f.write(f"# Chain 925: what large_load_utility_filings read for each parent of docs/state/c925/utility_list.csv (built {now}). state: rows, none named (read, no data-center or large load with a figure), rows from passages (sentences quoted elsewhere, the documents not read whole), or not read.\n")
        w = csv.DictWriter(f, fieldnames=list(cov[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(cov)
    print(f"{p}: {len(rows)} rows ({sum(1 for x in rows if x['status'] == 'none named')} 'none named'); {len(skipped)} figures not taken; "
          f"coverage: {sum(1 for c in cov if c['state'] == 'rows')} parents with rows, {sum(1 for c in cov if c['state'] == 'none named')} none named, "
          f"{sum(1 for c in cov if c['state'].startswith('rows from passages'))} with rows from passages only, "
          f"{sum(1 for c in cov if c['state'] == 'not read')} not read")


if __name__ == "__main__":
    main()
