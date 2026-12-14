"""Chain 910, builder 3 (session 23012): what the brief asks a builder to prove of an answer module, points 1, 2, 3 and 8.

    <python> runs/c910/b3_prove.py queue_outcomes | caiso_curtailment_hours | spot_price_years

Three wordings through engine.answer with checks on (each picked by the module, the numbers equal, the Python file
reprinting them); the question of the thirty; the questions it must not answer; other things it reads from a question;
and the stored files of its EXAMPLE. What is kept is written under docs/state/c910/modules/<name>/ (a full path, never an
empty one); the files of the other answers go to a temporary folder of the system, removed at the end. Tables are read from the main copy's runs/c910/in, read-only. No model is called (RESEARCH_GENERAL=off).
"""
import json
import os
import sys
import tempfile

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
IN = r"C:\Users\lossa\Documents\erw\runs\c910\in"
sys.path.insert(0, os.path.join(WT, "warehouse", "analysis", "research"))
import engine  # noqa: E402

SPEC = {
    "queue_outcomes": {
        "thirty": "l06",
        "wordings": [
            "Of the projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew?",
            "What percent of the projects no longer active in ERCOT's interconnection queue are operating, and what percent withdrew?",
            "In Texas, what fraction of the interconnection queue requests that exited the queue were built, and what fraction were withdrawn?"],
        "refuse": [
            "Of the projects that have left NYISO's interconnection queue, what share reached operation and what share withdrew?",
            "Of the projects that have left MISO's interconnection queue, what share reached operation and what share withdrew?",
            "Of the projects that have left New England's interconnection queue, what share reached operation and what share withdrew?",
            "Of the projects that have left PJM's interconnection queue, what share reached operation and what share withdrew?",
            "Of the projects that have left Florida's interconnection queue, what share reached operation and what share withdrew?",
            "Of the projects that left ERCOT's interconnection queue in 2023, what share reached operation and what share withdrew?",
            "Of the hydro projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew?",
            "Of the projects that have left ERCOT's and CAISO's interconnection queues, what share reached operation and what share withdrew?",
            "What is the chance that a project in ERCOT's interconnection queue gets built, as a share?",
            "Of the projects that have left ERCOT's interconnection queue, what share reached operation, and how long did they wait?",
            "How many projects, and how many MW, are active in ERCOT's interconnection queue?",
            "How many MW of solar projects have withdrawn from CAISO's interconnection queue?",
            "How long did projects take from interconnection request to commercial operation in ERCOT?"],
        "also": [
            "Of the solar projects that have left ERCOT's interconnection queue, what share reached operation and what share withdrew?",
            "Of the battery projects that have left CAISO's interconnection queue, what share reached operation and what share withdrew?",
            "Of the projects that entered ERCOT's interconnection queue in 2018, what share reached operation and what share withdrew?",
            "Of the projects that have left the Southwest Power Pool's interconnection queue, what share reached operation and what share withdrew?",
            "Of the projects that have left the interconnection queues of the West, what share reached operation and what share withdrew?"]},
    "caiso_curtailment_hours": {
        "thirty": "b06",
        "wordings": [
            "In how many hours of 2025 was CAISO curtailing solar, and how many MWh did it curtail in those hours?",
            "How many hours in 2025 did CAISO curtail solar, and how much energy was curtailed in those hours?",
            "Count the hours of 2025 with solar curtailment in California, and the MWh curtailed in them."],
        "refuse": [
            "In how many hours of 2025 was SPP curtailing wind, and how many MWh did it curtail in those hours?",
            "In how many hours of 2025 was ERCOT curtailing solar, and how many MWh did it curtail in those hours?",
            "In how many hours of 2025 was New York curtailing wind, and how many MWh did it curtail in those hours?",
            "In how many hours of 2025 was MISO curtailing wind, and how many MWh did it curtail in those hours?",
            "In how many hours of 2026 was CAISO curtailing solar, and how many MWh did it curtail in those hours?",
            "In how many hours of 2018 was CAISO curtailing solar, and how many MWh did it curtail in those hours?",
            "In how many hours of December 2026 was CAISO curtailing solar?",
            "In how many hours of 2025 was CAISO curtailing solar for local congestion?",
            "In how many hours of 2025 was CAISO curtailing less than 100 MWh of solar?",
            "In how many hours of 2025 was CAISO curtailing solar while prices were negative?",
            "In how many hours of 2025 was CAISO curtailing solar, and what was the longest run of consecutive hours?",
            "In how many hours of 2024 and 2025 was CAISO curtailing solar?",
            "How much wind and solar did CAISO curtail in 2025, in MWh, against the year before?"],
        "also": [
            "In how many hours of 2025 was CAISO curtailing wind, and how many MWh did it curtail in those hours?",
            "In how many hours of 2025 was CAISO curtailing wind or solar, and how many MWh did it curtail in those hours?",
            "In how many hours of 2025 was CAISO curtailing more than 1,000 MWh of solar, and how many MWh did it curtail in those hours?",
            "In how many hours of 2025 was CAISO curtailing at least 2,000 MW of solar?",
            "In how many hours of 2026 so far was CAISO curtailing solar, and how many MWh did it curtail in those hours?",
            "In how many hours of November 2026 was CAISO curtailing solar, and how many MWh did it curtail in those hours?",
            "In how many hours of June 2025 was CAISO curtailing solar, and how many MWh did it curtail in those hours?",
            "In how many hours was CAISO curtailing solar, and how many MWh did it curtail in those hours?"]},
    "spot_price_years": {
        "thirty": "l04",
        "wordings": [
            "What did Henry Hub average in each of the last five whole years, and what was the largest change from one year to the next?",
            "Henry Hub natural gas spot price by year for the past five years: what was each year's average, and the biggest move between two years running?",
            "Year by year, what was the average Henry Hub spot price in each of the last 5 whole years, and which change from one year to the next was largest?"],
        "refuse": [
            "What did propane at Mont Belvieu average in each of the last five whole years?",
            "What did Henry Hub average in each of the last five whole years in real terms?",
            "What did Henry Hub average in each of the last twelve whole years?",
            "What did Henry Hub average each year since 1990?",
            "What did Henry Hub and WTI average in each of the last five whole years?",
            "What will Henry Hub average in each of the next five years?",
            "What did the day-ahead price in New York average in each of the last five whole years?",
            "What did Henry Hub average in each month of the last five years?",
            "What was the median Henry Hub spot price in each of the last five whole years?",
            "What was the spot price of Henry Hub natural gas on the latest trading day held, against a year before?",
            "What did Henry Hub average in 2025?",
            "What did WTI average over 2025 against 2024?"],
        "also": [
            "What did WTI average each year since 2019, and what was the largest change from one year to the next?",
            "What did Brent average in each of the last ten whole years?",
            "What did Henry Hub average by year from 2015 to 2020?",
            "What did West Texas Intermediate average year by year?",
            "What did Henry Hub average in each of the last two whole years?"]},
}


def main(name):
    spec = SPEC[name]
    out = os.path.join(WT, "docs", "state", "c910", "modules", name)
    assert out and os.path.isabs(out)
    os.makedirs(out, exist_ok=True)
    # only the EXAMPLE's files are kept beside the report; every other answer's files go to a temporary folder of the system
    # (a full path, removed at the end), their numbers and the engine's log kept in three_wordings.json, engine_log.txt and this output
    tmp_holder = tempfile.TemporaryDirectory(prefix="erw_b3_prove_")
    tmp = tmp_holder.name
    assert os.path.isabs(tmp)
    log = []

    def keep(line):
        log.append(line)
    with open(os.path.join(WT, "warehouse", "analysis", "research", "thirty_c910.json"), encoding="utf-8") as f:
        thirty = {q["id"]: q for q in json.load(f)["questions"]}
    asked = thirty[spec["thirty"]]
    print(f"== {name}: the three wordings")
    cards = []
    for i, q in enumerate(spec["wordings"]):
        folder = out if i == 0 else os.path.join(tmp, f"wording{i + 1}")      # the first wording is the module's EXAMPLE: its files are the stored ones
        keep(f"--- wording {i + 1}: {q}")
        card = engine.answer(q, in_dir=IN, out_dir=folder, checks=True, log=keep)
        cards.append(card)
        rep = card.get("reproduced") or {}
        print(f"wording {i + 1}: {q}")
        print(f"   picked by: {card['id']} | python_all_matched: {rep.get('python_all_matched')} ({len(rep.get('python') or [])} numbers printed) | Stata: {rep.get('stata')}")
        print(f"   answers: {card.get('answers')}")
        print(f"   subtitle: {card.get('subtitle')}")
        if card["id"] == "research_refusal":
            print(f"   REFUSED: {card['refusal'][:400]}")
    same = all(c.get("numbers") == cards[0].get("numbers") for c in cards)
    ok = all(c["id"] == name and (c.get("reproduced") or {}).get("python_all_matched") for c in cards) and same
    print(f"three wordings: all picked by {name}: {all(c['id'] == name for c in cards)}; numbers equal: {same}; every Python file matched: "
          f"{all((c.get('reproduced') or {}).get('python_all_matched') for c in cards)}; RESULT {'PASS' if ok else 'FAIL'}")
    not_printed = sorted(k for k, v in (cards[0].get("numbers") or {}).items()
                         if isinstance(v, (int, float)) and k not in {x["key"] for x in (cards[0].get("reproduced") or {}).get("python", [])})
    print(f"numbers of the card that are figures and that the Python file did not print: {not_printed}")
    with open(os.path.join(out, "three_wordings.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump([{"question": q, "picked": c["id"], "numbers": c.get("numbers"), "subtitle": c.get("subtitle"), "answers": c.get("answers"),
                    "python_all_matched": (c.get("reproduced") or {}).get("python_all_matched"), "stata": (c.get("reproduced") or {}).get("stata")}
                   for q, c in zip(spec["wordings"], cards)], f, indent=1, ensure_ascii=False, default=str)
        f.write("\n")
    print(f"\n== the question of the thirty, {spec['thirty']} (expected: {asked['expect']}): {asked['question']}")
    print(f"   it is wording 1 as typed: {asked['question'] == spec['wordings'][0]}; EXAMPLE is the same: {engine.load('q_' + name).EXAMPLE == asked['question']}")
    print(f"   why: {cards[0].get('why')}")
    print(f"   source: {cards[0].get('source_line')}")
    print(f"   chart: {json.dumps(cards[0].get('chart'), ensure_ascii=False)[:700]}")
    print(f"   callouts: {json.dumps(cards[0].get('callouts'), ensure_ascii=False)}")
    print(f"   numbers: {json.dumps(cards[0].get('numbers'), ensure_ascii=False, default=str)}")
    print("\n== questions it must not answer")
    for q in spec["refuse"]:
        m, why = engine.pick(q)
        keep(f"--- refusal: {q}")
        if m is None:
            print(f"REFUSED by the engine before any module ({why[0]}: {why[1] if why[0] != 'none' or why[1] else 'no module matches'}): {q}"[:420])
        elif m.NAME != name:
            print(f"LEFT to {m.NAME}: {q}")
        else:
            card = engine.answer(q, in_dir=IN, out_dir=os.path.join(tmp, "not_answered"), checks=False, log=keep)
            if card["id"] == "research_refusal":
                print(f"REFUSED by {name}: {q}\n      {card['refusal'].split(' The questions it answers today')[0]}")
            else:
                print(f"ANSWERED (it should not be): {q}\n      {card.get('subtitle')}")
    print("\n== what else it reads from a question")
    for i, q in enumerate(spec["also"]):
        keep(f"--- also: {q}")
        card = engine.answer(q, in_dir=IN, out_dir=os.path.join(tmp, f"also{i + 1}"), checks=True, log=keep)
        if card["id"] == "research_refusal":
            print(f"REFUSED: {q}\n      {card['refusal'].split(' The questions it answers today')[0]}")
        else:
            print(f"{card['id']} | matched {(card.get('reproduced') or {}).get('python_all_matched')}: {q}\n      {card.get('subtitle')}\n      answers: {card.get('answers')}")
    print("\n== the stored files of the EXAMPLE question:", sorted(x for x in os.listdir(out) if os.path.isfile(os.path.join(out, x))))
    with open(os.path.join(out, "engine_log.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(log) + "\n")
    tmp_holder.cleanup()


if __name__ == "__main__":
    main(sys.argv[1])
