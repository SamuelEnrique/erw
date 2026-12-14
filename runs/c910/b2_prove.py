"""Builder 2 (session 23011): the proof run of one answer module. No model, no web request, tables read only.

    python runs/c910/b2_prove.py <name>            the three wordings, the refusals, the stored files
    python runs/c910/b2_prove.py <name> --pick     the picks only (no table opened)

Writes into docs/state/c910/modules/<name>/ : the EXAMPLE's card, CSV, Python file and do-file (written by the engine),
three_wordings.json, refusals.json and engine.log. The second and third wordings' files go under runs/c910/b2_out/.
"""
import json
import os
import sys

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
WT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"
sys.path.insert(0, os.path.join(WT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

CASES = {
    "battery_month_revenue": {
        "wordings": [
            "What did a 2-hour battery in ERCOT earn per MW in each of the last twelve months, and how far was the lowest month below the highest?",
            "Month by month over the past twelve months, what revenue per MW did a two-hour battery make in Texas, and what was the gap between the top and the bottom month?",
            "ERCOT 2-hour battery revenue by month for the last 12 months: which month was highest, which lowest, and the difference per MW?"],
        "refusals": [
            "What did a 2-hour battery in New York earn per MW in each of the last twelve months?",
            "What did a 2-hour battery in MISO earn per MW in each of the last twelve months?",
            "What did a 2-hour battery in SPP earn per MW in each of the last twelve months?",
            "What did a 6-hour battery in ERCOT earn per MW in each of the last twelve months?",
            "What did a 2-hour battery in ERCOT earn per kW in each of the last twelve months?",
            "What did a 2-hour battery in ERCOT earn per MW in each month of 2021?",
            "What did a 2-hour battery in CAISO earn per MW in each of the last 36 months?",
            "What did a 2-hour battery in ERCOT earn per MW in each of the last twenty months?",
            "What profit did a 2-hour battery in ERCOT make in each of the last twelve months?",
            "What did ERCOT's battery fleet earn in each of the last twelve months?",
            "What did a 2-hour battery in ERCOT earn from ancillary services in each of the last twelve months?",
            "What did a 2-hour battery in ERCOT earn per MW last month?",
            "What did a 2-hour battery in ERCOT and in CAISO earn per MW in each of the last twelve months?"],
        "also": [
            "What did a 4-hour battery in ERCOT earn per MW on the day-ahead schedule in each of the last twelve months?",
            "What did a 2-hour battery in CAISO earn per MW in each of the last twelve months, and how far was the lowest month below the highest?",
            "What did an 8-hour battery in California earn per MW with perfect foresight in each of the last six months?",
            "What did a 2-hour battery in ERCOT earn per MW in each of the last 36 months?"]},
    "ercot_as_price_year": {
        "wordings": [
            "What did regulation up pay on average in ERCOT in 2025 against 2024, in dollars per MW per hour?",
            "ERCOT regulation up clearing price: the 2025 average against the 2024 average, in USD per MW per hour?",
            "What was the average day-ahead price of Regulation Up in Texas in 2024 and in 2025?"],
        "refusals": [
            "What did regulation up pay on average in New York in 2025 against 2024?",
            "What did regulation up pay on average in MISO in 2025 against 2024?",
            "What did regulation up pay on average in CAISO in 2025 against 2024?",
            "What did regulation up pay on average in SPP in 2025 against 2024?",
            "What did regulation up pay on average in ERCOT in 2026 against 2025?",
            "What did ECRS pay on average in ERCOT in 2023 against 2022?",
            "What did regulation up pay on average in ERCOT in 2017?",
            "What did regulation up pay on average in ERCOT's real-time market in 2025 against 2024?",
            "How many MW of regulation up did ERCOT procure in 2025 against 2024?",
            "What was the highest hourly price of regulation up in ERCOT in 2025?",
            "What did regulation up and regulation down pay on average in ERCOT in 2025?",
            "What did ancillary services pay on average in ERCOT in 2025 against 2024?",
            "What did a battery earn from regulation up in ERCOT in 2025?",
            "What did regulation up pay on average in ERCOT in July 2025?"],
        "also": [
            "What did ECRS pay on average in ERCOT in 2025 against 2024?",
            "What did non-spin clear at on average in ERCOT in 2021?",
            "What does responsive reserve pay on average in ERCOT?",
            "What did regulation down cost on average in ERCOT in 2019 against 2025?"]},
    "battery_fleet_years": {
        "wordings": [
            "How many MW of battery storage were operating in the United States at the end of each of the last five years?",
            "At each of the past five year ends, how much battery storage capacity was operating in the US, in MW?",
            "Year by year, how many megawatts of batteries were in operation across the United States at the end of the last 5 years?"],
        "refusals": [
            "How many MW of battery storage were operating in New York at the end of each of the last five years?",
            "How many MW of battery storage were operating in MISO at the end of each of the last five years?",
            "How many MW of battery storage were operating in PJM at the end of each of the last five years?",
            "How many MW of battery storage were operating in Texas at the end of each of the last five years?",
            "How many MW of battery storage were operating in Arizona at the end of each of the last five years?",
            "How many MW of battery storage were operating in the United States at the end of each year from 2012 to 2016?",
            "How many MW of battery storage were operating in the United States at the end of each year from 2024 to 2026?",
            "How many MWh of battery storage were operating in the United States at the end of each of the last five years?",
            "How many MW of battery storage were added in the United States in each of the last five years?",
            "How many MW of battery storage were operating in each state at the end of each of the last five years?",
            "How many MW of battery storage were operating in the United States at the end of each of the last twenty years?",
            "How many MW of battery storage will be operating in the United States at the end of each year to 2030?",
            "How much battery storage capacity was operating in the United States at the end of 2025?",
            "How many MW of battery storage were operating in Texas in the latest month held?"],
        "also": [
            "How many MW of battery storage were operating in ERCOT at the end of each of the last five years?",
            "How many MW of battery storage were operating in CAISO at the end of each year since 2020?",
            "How many MW of battery storage were operating in SPP at the end of each of the last three years?",
            "How many MW of battery storage were operating in the United States at the end of each year from 2015 to 2019?"]},
}


def main():
    name = sys.argv[1]
    case = CASES[name]
    if "--pick" in sys.argv:
        for kind in ("wordings", "refusals", "also"):
            for q in case[kind]:
                m, why = engine.pick(q)
                print(f"{kind:9s} {(m.NAME if m else 'none (' + why[0] + ')'):28s} {q}")
        return 0
    out = os.path.join(WT, "docs", "state", "c910", "modules", name)
    scratch = os.path.join(WT, "runs", "c910", "b2_out", name)
    os.makedirs(out, exist_ok=True)
    log = []
    say = lambda *a: log.append(" ".join(str(x) for x in a))      # noqa: E731
    three, ok = [], True
    for i, q in enumerate(case["wordings"]):
        say(f"--- wording {i + 1}: {q}")
        card = engine.answer(q, in_dir=IN, out_dir=out if i == 0 else os.path.join(scratch, f"w{i + 1}"), checks=True, log=say)
        rep = card.get("reproduced") or {}
        three.append({"question": q, "picked": card.get("id"), "answers": card.get("answers"), "subtitle": card.get("subtitle"),
                      "numbers": card.get("numbers"), "python_all_matched": rep.get("python_all_matched"),
                      "python_numbers_printed": len(rep.get("python") or []), "stata": rep.get("stata"), "refusal": card.get("refusal", "")[:400]})
        ok = ok and card.get("id") == name and rep.get("python_all_matched") is True
    same = all(t["numbers"] == three[0]["numbers"] for t in three)
    figures = [k for k, v in (three[0]["numbers"] or {}).items() if v is not None]
    printed = {p["key"] for p in ((json.load(open(os.path.join(out, name + ".json"), encoding="utf-8")).get("reproduced") or {}).get("python") or [])} if ok else set()
    missing = [k for k in figures if k not in printed]
    with open(os.path.join(out, "three_wordings.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"module": name, "all_picked_by_the_module_and_reprinted": ok, "numbers_equal": same,
                   "numbers_the_python_file_did_not_print": missing, "wordings": three}, f, indent=1, ensure_ascii=False, default=str)
        f.write("\n")
    refs = []
    for kind in ("refusals", "also"):
        for j, q in enumerate(case[kind]):
            say(f"--- {kind} {j + 1}: {q}")
            m, why = engine.pick(q)
            card = engine.answer(q, in_dir=IN, out_dir=os.path.join(scratch, f"{kind}{j + 1}"), checks=True, log=say)
            refs.append({"kind": kind, "question": q, "pick": m.NAME if m else "none (" + why[0] + ")", "card": card.get("id"),
                         "refusal": (card.get("refusal") or "").split(" The questions it answers today")[0], "subtitle": card.get("subtitle"),
                         "answers": card.get("answers") if card.get("id") != "research_refusal" else None,
                         "python_all_matched": (card.get("reproduced") or {}).get("python_all_matched")})
    with open(os.path.join(out, "refusals.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(refs, f, indent=1, ensure_ascii=False, default=str)
        f.write("\n")
    with open(os.path.join(out, "engine.log"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(log) + "\n")
    print(f"{name}: three wordings picked and reprinted: {ok}; numbers equal: {same}; numbers the Python file did not print: {missing}")
    for t in three:
        print("  ", t["picked"], t["python_all_matched"], "|", t["subtitle"] or t["refusal"])
    for r in refs:
        print(f"  {r['kind']:8s} pick={r['pick']:28s} card={r['card']:24s} {r['question']}")
        print("           ", (r["refusal"] or r["subtitle"] or "")[:330], "| py", r["python_all_matched"])
    return 0 if ok and same and not missing else 1


if __name__ == "__main__":
    sys.exit(main())
