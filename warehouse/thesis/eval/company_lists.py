"""Chain 950 (session 28002): the company list of each niche (warehouse/thesis/company_list.py, mend 1 of the diagnosis
of 17 December), filled from what the store already holds and from nowhere else.

Energy Research Warehouse (ERW). No model call, no network. The held documents are chain 930's stored reports
(docs/state/c930/reports/<key>_try<N>.md): each company row there was written from pages a run or a writer read, and
cites them. For every niche this script reads every try's Companies table and Capital table and builds one list:

  a company     every company a try's table names, under the name the newest try gave it
  status        the newest try's status cell that is one of the list's statuses ("Not stated" fills nothing), with the
                row's first cells as the document's words and the pages the row cites
  owner         only where the row's own words say it by a form the script knows ("a subsidiary of ...", "owned by ...",
                "Joint venture of ...", "its owners are ...", "its sole member is ..."): the words after the form, as
                they stand. No owner is worked out from anything else
  round         the newest try's "Latest round" cell that carries a date: its words as they stand, its kind, amount and
                month read off them, the day and the pages from the Capital row of the same company and month when one
                stands, and the kind's class by the rule for the money section (money.class_of)
  no round      "no round applies" for a Public, Subsidiary, Nonprofit, State-owned or Government company
  plants        warehouse/thesis/lists/companies/plants.json, written by hand: each plant a report counts, and the words
                of a held report that name its owner. The validator opens the report and checks the words stand there

A cell is emptied, and listed as a gap with the reader's words as a lead, when a reader of the very try the cell comes
from wrote that the company's status, owner or round is wrong or blank (chain 945's coded faults OWNER and ROUND, in
docs/state/c950/company_faults_c945.json). A reader's own correction is never written into a cell: no held page gives
it. The companies a reader of a niche's last try named as missing are listed as gaps of the niche, each a lead.

    python warehouse/thesis/eval/company_lists.py                # the table of what each list holds and lacks
    python warehouse/thesis/eval/company_lists.py --write        # write the nine lists and docs/state/c950/company_gaps.md
    python warehouse/thesis/eval/company_lists.py --check        # validate the lists on disk against the held documents

Exit 0; 1 when a list does not validate.
"""

import argparse
import glob
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
REPORTS = os.path.join(REPO, "docs", "state", "c930", "reports")
FAULTS = os.path.join(REPO, "docs", "state", "c950", "company_faults_c945.json")
GAPS_DOC = os.path.join(REPO, "docs", "state", "c950", "company_gaps.md")
BUILT = "2026-12-18"
KEYS = ("lng", "queue", "ev", "rng", "geo", "tc", "curt", "pellets", "uranium")      # LNG first: the niche to run first on 1 January
NUMBER = {"lng": "01", "queue": "02", "ev": "03", "rng": "04", "geo": "05", "tc": "06", "curt": "07", "pellets": "08", "uranium": "09"}


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


stored = _load("erw_thesis_stored_c", os.path.join(HERE, "stored.py"))
money = _load("erw_thesis_money_c", os.path.join(HERE, "..", "money.py"))
cl = _load("erw_thesis_company_list_c", os.path.join(HERE, "..", "company_list.py"))
PLANTS = os.path.join(cl.LISTS, "plants.json")

# the forms by which a row says who owns the company; what follows the form, to the clause's end, is the owner's cell
_OWNER_FORMS = [re.compile(p, re.I) for p in (
    r"\b(?:a |an |the )?(?:wholly[- ]owned |indirect |direct |indirectly |majority[- ]owned |operating )*(?:subsidiary|unit|affiliate|division|portfolio company|business) of (?:the )?(?P<o>.+)$",
    r"\b(?:wholly |majority[- ]|jointly |indirectly |privately )?owned by (?:the )?(?P<o>.+)$",
    r"\bjoint venture (?:of|between) (?P<o>.+)$",
    r"\bits (?:owners|partners|members|shareholders) are (?P<o>.+)$",
    r"\bits (?:owner|parent|sole member|majority shareholder|majority owner|controlling shareholder) is (?P<o>.+)$",
    r"\b(?:acquired|bought|purchased|taken private) by (?P<o>.+)$")]
_WRONG = re.compile(r"\bwrong\b|\bthough\b|\bshould (?:read|be|say)\b|\bmis\w+|\bstale\b|\bgiven as\b|\bcalled\b|\blisted as\b|\bblank\b|\bno status\b|\bnot stated\b|\bomits?\b|"
                    r"\bmissing from\b|\bunderstated\b|\boverstated\b|\bnot (?:a|an|the)\b|\bout of date\b|\bno longer\b|\bfalse\b|\bcontradict", re.I)
_ABOUT = {"status": re.compile(r"\bstatus\b|\bticker\b|\blisted\b|\bpublic\b|\bprivate\b|\bsubsidiary\b|\bnonprofit\b|\bwrong name\b|\brow is wrong\b|\brenamed\b|\btrading as\b|"
                               r"\bdelisted\b|\bjoint venture\b|\bcalled\b|\blisted as\b", re.I),
          "owner": re.compile(r"\bown(?:er|ers|ed|s|ership)?\b|\bparent\b|\bstakes?\b|\bshares?\b|\bjoint venture\b|\bomits?\b|\bmisses\b|\bpartners?\b|\bbackers?\b|\bholds?\b|\bsubsidiary\b|"
                              r"\bacquired\b|\bbought\b|\bsold\b", re.I)}
_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def tries(key, folder=REPORTS):
    """A niche's stored tries, oldest first: (path in the repository, parsed report, raw text)."""
    out = []
    for p in sorted(glob.glob(os.path.join(folder, f"{key}_try?.md"))):
        text = open(p, encoding="utf-8").read()
        out.append((os.path.relpath(p, REPO).replace("\\", "/"), stored.read(text), text))
    return out


def urls_of(rep, ids):
    by = {s["id"]: s.get("url") for s in rep.get("sources") or []}
    return [by[i] for i in ids or [] if by.get(i)]


_ACTS = re.compile(r"\b(?:owns?|holds?|develops?|operates?|buys?|sells?|plans?|built|builds?|building|signed|agreed|supplies|whose|which|"
                   r"its (?:partner|customer|buyer|supplier|contractor|lender|investor)s?)\b", re.I)


def owner_in(value):
    """The owner as a row's own words give it: (the owner's words, the clause that holds them), or None. The form must
    speak of the company itself: a clause that has already said what the company does, or that has named another
    company before the form ("BHE GT&S, an indirect wholly owned subsidiary of ..."), gives no owner by it. A clause
    that shares the company out by percentages ("... owns 75% and ... owns 25%") is the owner's cell whole."""
    for clause in re.split(r";\s*", value or ""):
        for n, rx in enumerate(_OWNER_FORMS):
            m = rx.search(clause)
            if not m:
                continue
            before = clause[:m.start()]
            if n in (0, 1, 5) and (_ACTS.search(before) or re.search(r"[A-Z][\w&.]*,\s*$", before)):
                continue
            o = re.split(r",? (?:in which|which|whose|that|running|formed to|exclusive licensee|planning|with an? |and (?:holds|has|is|was|owns|operates|develops|plans|sells|buys)\b)",
                         m.group("o"))[0].strip(" .")
            if o.count(")") > o.count("("):
                o = o.rstrip(")")
            if re.search(r"[A-Z]", o):
                return o, clause.strip()
        if len(re.findall(r"\d+(?:\.\d+)?%", clause)) >= 2 and re.search(r"\bowns?\b|\bowned \d", clause, re.I) and not re.match(r"\s*(?:Owns|Holds)\b", clause):
            return clause.strip(" ."), clause.strip()
    return None


def round_in(cell):
    """A "Latest round" cell read as (kind, amount, date), the date YYYY-MM or YYYY; None when it carries no date."""
    if not isinstance(cell, str) or not cell.strip() or re.match(r"not (?:applicable|stated|disclosed)", cell.strip(), re.I):
        return None
    parts = [p.strip() for p in cell.split(", ")]
    m = re.search(r"\b(" + "|".join(_MONTHS) + r") (\d{4})\b", cell)
    y = re.search(r"(?:^|, )(\d{4})(?:,|$)", cell)
    if not m and not y:
        return None
    date = f"{m.group(2)}-{_MONTHS.index(m.group(1)) + 1:02d}" if m else y.group(1)
    amount = next((p for p in parts if re.search(r"\bUSD\b", p) and re.search(r"\d", p)), None) or "not disclosed"
    return parts[0], amount, date


def faults_for(key, faults):
    return [f for f in faults if f["verdict"].startswith(key + "_try")]


_COMMON = {"lng", "rng", "energy", "power", "infrastructure", "midstream", "global", "partners", "development", "terminal", "group", "holdings", "america", "americas",
           "international", "technologies", "renewables", "fuels", "bioenergy", "geothermal", "electric", "charging", "national", "services", "capital", "transit",
           "independent", "system", "operator", "interconnection", "corporation", "university", "industries", "platforms", "equity", "advisors", "expansion"}


def names_company(about, name, shared=()):
    """Whether a reader's line names the company: a word of its name that no other company of the niche shares and that
    is not a word of the trade (LNG, Energy, Partners) stands in the line; for a name with no such word, the whole name
    stands there and no longer name that holds it does (Cheniere Energy, not Cheniere Energy Partners)."""
    keys = [k for k in money.keys_of(name) if k.lower() not in _COMMON and k.lower() not in shared]
    if keys:
        return any(re.search(rf"\b{re.escape(k)}\b", about) for k in keys)
    plain = re.sub(r"\s*\([^)]*\)", "", name)
    plain = re.sub(r",?\s+(?:Inc|LLC|L\.L\.C|L\.P|LP|Ltd|Corp|Corporation|SE|AG)\.?$", "", plain).strip()
    m = re.search(rf"\b{re.escape(plain)}\b(?!,? (?:Partners|Infrastructure|Energy Partners))", about)
    return bool(m)


def groups_of(ts):
    """The companies of a niche's tries, each the rows that name one company: rows whose names are the same once the
    form of company is left out, or of which one name begins the other or stands in the other's brackets, when no single
    try lists both (a try that lists Cheniere Energy and Cheniere Energy Partners means two companies)."""
    per_try = [{cl.norm(p["name"]) for p in rep["incumbents"]["players"]} for _, rep, _ in ts]

    def together(a, b):
        return any(a in t and b in t for t in per_try)

    def akin(a, b, name_a, name_b):
        ta, tb = a.split(), b.split()
        short, long_ = (ta, tb) if len(ta) <= len(tb) else (tb, ta)
        if short and long_[:len(short)] == short and all(w in _COMMON or w in ("jv", "sustainable") for w in long_[len(short):]):
            return True      # the longer name adds only words of the trade: Golden Pass LNG Terminal, not Urenco USA
        plain = {re.sub(r"\s*\([^)]*\)", "", n).strip().lower() for n in (name_a, name_b)}      # the short name in brackets is the other row's whole name: CalBio, and not PG&E for PG&E Corporation
        return any(x.strip().lower() in plain for n in (name_a, name_b) for x in re.findall(r"\(([^)]*)\)", n))

    groups = []      # each: {"norms": {norm: name}, "rows": [(path, rep, text, row)]}
    for path, rep, text in ts:
        for p in rep["incumbents"]["players"]:
            k = cl.norm(p["name"])
            g = next((g for g in groups if k in g["norms"]), None)
            if g is None:
                cands = [g for g in groups if any(akin(k, n, p["name"], nm) for n, nm in g["norms"].items()) and not any(together(k, n) for n in g["norms"])]
                g = cands[0] if len(cands) == 1 else None
            if g is None:
                g = {"norms": {}, "rows": []}
                groups.append(g)
            g["norms"][k] = p["name"]
            g["rows"].append((path, rep, text, p))
    return groups


def build(key, faults, plants):
    """One niche's list from its stored tries."""
    ts = tries(key)
    fs = faults_for(key, faults)
    groups = groups_of(ts)
    words = [k.lower() for g in groups for k in {k for nm in g["norms"].values() for k in money.keys_of(nm)}]
    shared = {w for w in words if words.count(w) > 1} | {w.lower() for w in re.findall(r"[A-Za-z]+", ts[-1][1]["niche"])}
    capital = [(path, rep, x) for path, rep, _ in ts for x in rep["capital"]["rounds"]]
    companies, all_gaps = [], []
    for g in groups:
        seen = g["rows"]
        name = seen[-1][3]["name"]
        try_of = lambda path: os.path.basename(path)[:-3]
        mine = [f for f in fs if f["code"] in ("OWNER", "ROUND") and any(names_company(f["about"], nm, shared) for nm in g["norms"].values())]
        c = {"name": name, "status": None, "owner": None, "round": None, "gaps": [],
             "leads": [{"cell": "status or owner" if f["code"] == "OWNER" else "round", "reader": f["verdict"].replace("_verdict_", " "), "says": f["about"]} for f in mine]}

        def disputed(path, code, cell):
            """A reader of that very try wrote that this cell of the company is wrong or blank."""
            return next((f for f in mine if f["code"] == code and f["verdict"].startswith(try_of(path) + "_verdict_") and _WRONG.search(f["about"])
                         and (cell == "round" or _ABOUT[cell].search(f["about"]))), None)

        # status: the newest try that states one
        for path, rep, text, p in reversed(seen):
            if p.get("status") in cl.STATUSES:
                d = disputed(path, "OWNER", "status")
                if d:
                    c["gaps"].append(f"status: {try_of(path)} says {p['status']}, and its reader writes: {d['about']}")
                else:
                    cell = {"value": p["status"], "pages": urls_of(rep, p.get("sources")), "from": path, "said": f"| {p['name']} | {p.get('ticker') or ''} | {p['status']} |".replace("|  |", "| |")}
                    if p["status"] == "Public":
                        cell["ticker"] = p.get("ticker") or ""
                    c["status"] = cell if cell["pages"] and (p["status"] != "Public" or cell["ticker"]) else None
                    if c["status"] is None:
                        c["gaps"].append(f"status: {try_of(path)} says {p['status']} and cites no page for it" if not cell["pages"] else f"status: {try_of(path)} says Public and gives no ticker")
                break
        else:
            c["gaps"].append("status: no try states it")
        status = c["status"]["value"] if c["status"] else None
        # owner
        if status in cl.NO_OWNER:
            c["owner"] = {"applies": False, "why": cl.NO_OWNER[status]}
        else:
            for path, rep, text, p in reversed(seen):
                got = owner_in(p.get("value"))
                if got and got[0].lower() not in {nm.lower() for nm in g["norms"].values()}:      # a row never makes a company its own owner
                    d = disputed(path, "OWNER", "owner")
                    if d:
                        c["gaps"].append(f"owner: {try_of(path)} names one, and its reader writes: {d['about']}")
                    elif urls_of(rep, p.get("sources")):
                        c["owner"] = {"value": got[0], "pages": urls_of(rep, p.get("sources")), "from": path, "said": got[1]}
                    break
        # round
        if status in cl.NO_ROUND:
            c["round"] = {"applies": False, "why": cl.NO_ROUND[status]}
        else:
            for path, rep, text, p in reversed(seen):
                got = round_in(p.get("round"))
                if got:
                    d = disputed(path, "ROUND", "round")
                    if d:
                        c["gaps"].append(f"round: {try_of(path)} gives one, and its reader writes: {d['about']}")
                        break
                    kind, amount, date = got
                    pages = urls_of(rep, p.get("sources"))
                    for cpath, crep, x in reversed(capital):      # the Capital row of the same try, company and month: its day and its pages
                        if cpath == path and isinstance(x.get("date"), str) and x["date"].startswith(date) and any(re.search(rf"\b{re.escape(k)}\b", x.get("company", "")) for k in money.keys_of(name)):
                            date, pages = x["date"], urls_of(crep, x.get("sources")) or pages
                            break
                    if pages:
                        c["round"] = {"value": p["round"], "date": date, "kind": kind, "amount": amount, "class": money.class_of({"kind": kind}), "pages": pages, "from": path, "said": p["round"]}
                    break
            if c["round"] is None and not any(g.startswith("round:") for g in c["gaps"]):
                c["gaps"].append("round: no try gives a round with a date" if status == "Private" else "round: no try states the status, so whether a round applies is not known")
        if c["owner"] is None and not any(g.startswith("owner:") for g in c["gaps"]) and (status in ("Subsidiary", "State-owned") or (status in ("Private", None) and c["round"] is None)):
            c["gaps"].append("owner: no try's row names the owner in a form the list reads")
        companies.append(c)
        all_gaps += [f"{name}: {g}" for g in c["gaps"]]
    # plants
    names = {c["name"] for c in companies}
    out_plants = []
    for p in plants.get(key) or []:
        q = {"plant": p["plant"], "counted": p["counted"], "owner": None}
        if p.get("owner"):
            src = next((t for t in ts if t[0] == p["from"]), None)
            row = next((r for r in src[1]["incumbents"]["players"] if cl.norm(r["name"]) == cl.norm(p["owner"])), None) if src else None
            owner = next((n for n in names if cl.norm(n) == cl.norm(p["owner"])), p["owner"])
            pages = urls_of(src[1], p.get("sources") or (row.get("sources") if row else [])) if src else []
            q["owner"] = {"value": owner, "role": p["role"], "pages": pages, "from": p["from"], "said": p["said"]}
            if p["role"] != "owner":
                all_gaps.append(f"plant {p['plant']}: {os.path.basename(p['from'])[:-3]} says {owner} {'runs' if p['role'] == 'operator' else 'develops'} it; who owns it is not held")
        else:
            all_gaps.append(f"plant {p['plant']}: {p['gap']}")
        out_plants.append(q)
    # the companies a reader of the last judged try named as missing
    judged = sorted({f["verdict"].split("_verdict_")[0] for f in fs})
    for f in fs:
        if f["code"] == "PLAYERS" and judged and f["verdict"].startswith(judged[-1] + "_verdict_"):
            all_gaps.append(f"missing company (a reader's lead): {f['about']} ({f['verdict'].replace('_verdict_', ' ')})")
    return {"version": cl.VERSION, "key": key, "niche": ts[-1][1]["niche"], "geography": "United States", "built": BUILT,
            "built_from": [t[0] for t in ts] + ["docs/state/c950/company_faults_c945.json"], "companies": companies, "plants": out_plants, "gaps": all_gaps}


def build_all():
    faults = json.load(open(FAULTS, encoding="utf-8"))
    plants = json.load(open(PLANTS, encoding="utf-8")) if os.path.exists(PLANTS) else {}
    return {k: build(k, faults, plants) for k in KEYS}


def table(lists):
    head = ["Niche", "Companies", "Status held", "Owner held", "No owner applies", "Round held", "No round applies", "Plants (owner held, developer or operator held)",
            "Gaps: status", "owner", "round", "plant", "Missing (readers' leads)", "Readers' leads on cells"]
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    tot = {}
    for k, lst in lists.items():
        n = cl.counts(lst)
        for a, b in n.items():
            tot[a] = tot.get(a, 0) + b
        lines.append(f"| {NUMBER[k]} {lst['niche']} | {n['companies']} | {n['status']} | {n['owner']} | {n['owner_na']} | {n['round']} | {n['round_na']} | {n['plants']} ({n['plants_owned']}, {n['plants_named']}) | "
                     f"{n['gap_status']} | {n['gap_owner']} | {n['gap_round']} | {n['gap_plant']} | {n['missing']} | {n['leads']} |")
    lines.append(f"| **All nine** | **{tot['companies']}** | **{tot['status']}** | **{tot['owner']}** | **{tot['owner_na']}** | **{tot['round']}** | **{tot['round_na']}** | **{tot['plants']} ({tot['plants_owned']}, {tot['plants_named']})** | "
                 f"**{tot['gap_status']}** | **{tot['gap_owner']}** | **{tot['gap_round']}** | **{tot['gap_plant']}** | **{tot['missing']}** | **{tot['leads']}** |")
    return "\n".join(lines)


def gaps_doc(lists):
    out = ["# The company lists' gaps, by niche (chain 950, session 28002)", "",
           "Written by `warehouse/thesis/eval/company_lists.py --write`. Each list is `warehouse/thesis/lists/companies/<key>.json`; its schema and",
           "validator are `warehouse/thesis/company_list.py`. A gap is a cell no held document fills: it is empty in the list, never guessed. A reader's",
           "line is a lead, a thing to look for on 1 January, and fills nothing.", "", table(lists), ""]
    for k, lst in lists.items():
        out += [f"## {NUMBER[k]} {lst['niche']} (`{k}.json`)", ""]
        gs = cl.gaps(lst)
        for kind, title in (("status", "Status not held"), ("owner", "Owner not held"), ("round", "Latest round not held"), ("plant", "A plant's owner not held (where a held report says who develops or runs it, the list holds that and says so)"),
                            ("missing", "Companies a reader of the last try named as missing (leads)")):
            mine = [g for kd, g in gs if kd == kind]
            if mine:
                out += [f"**{title} ({len(mine)}).**", ""] + [f"- {g}" for g in mine] + [""]
        if not gs:
            out += ["No gap.", ""]
        if not lst["plants"]:
            out += ["No plant is counted by name in this niche's stored reports.", ""]
    return "\n".join(out)


def check(lists):
    bad = 0
    for k, lst in lists.items():
        errors = cl.validate(lst, held=cl.held_in_repo)
        bad += len(errors)
        for e in errors:
            sys.stderr.write(f"{k}: {e}\n")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--write", action="store_true", help="write the nine lists and the gaps document")
    ap.add_argument("--check", action="store_true", help="validate the lists on disk, not the lists as built")
    args = ap.parse_args()
    lists = {k: cl.load(k) for k in KEYS} if args.check else build_all()
    if args.check and any(v is None for v in lists.values()):
        sys.stderr.write("a list is not on disk: " + ", ".join(k for k, v in lists.items() if v is None) + "\n")
        return 1
    bad = check(lists)
    sys.stdout.write(table(lists) + "\n")
    if bad:
        sys.stderr.write(f"{bad} thing(s) wrong; nothing written\n")
        return 1
    if args.write:
        for lst in lists.values():
            cl.save(lst)
        with open(GAPS_DOC, "w", encoding="utf-8", newline="\n") as f:
            f.write(gaps_doc(lists) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
