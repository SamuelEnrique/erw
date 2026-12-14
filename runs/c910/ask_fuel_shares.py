"""Chain 910 (session 23015): questions asked of the new answer queue_fuel_shares and of its neighbours (no model).

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\ask_fuel_shares.py [out folder]

The first is the thirty's i03 as written; the next two are other wordings of it; the rest are near neighbours written
before the answer was run on any of them. With an out folder, each card's files are kept there under q01, q02, ...
"""
import os
import sys
import tempfile

os.environ["RESEARCH_GENERAL"] = "off"
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research"))
import engine  # noqa: E402

QUESTIONS = [
    # the thirty's i03, and two more wordings of it
    "What share of the MW in ERCOT's and CAISO's interconnection queues is battery storage, against solar and against gas?",
    "What percent of the capacity active in the interconnection queues of ERCOT and CAISO is battery storage, solar and gas?",
    "In ERCOT's interconnection queue and in CAISO's, what proportion of the MW is in battery storage projects, in solar projects and in gas projects?",
    # one grid; the example
    "What share of the MW active in ERCOT's interconnection queue is battery storage, solar and gas?",
    # near neighbours, written before any was asked
    "What share of the projects in CAISO's interconnection queue are battery storage?",
    "What share of the MW in the Southwest Power Pool's interconnection queue is wind, against solar?",
    "What share of the MW in ERCOT's interconnection queue is nuclear?",
    "What share of the MW in PJM's interconnection queue is battery storage?",
    "What share of the MW in ERCOT's interconnection queue is offshore wind?",
    "What share of the MW in ERCOT's interconnection queue was battery storage in 2023?",
    "What share of the battery projects that have left ERCOT's interconnection queue reached operation?",
    "What share of the MW in ERCOT's interconnection queue will be built?",
    "How many MW of battery storage are active in ERCOT's interconnection queue?",
    "What share of the MW in ERCOT's interconnection queue is renewable?",
    "What share of the MW withdrawn from CAISO's interconnection queue was solar?",
]
out_root = sys.argv[1] if len(sys.argv) > 1 else None
if out_root is not None and not out_root.strip():
    raise SystemExit("an empty out folder: nothing asked")
for i, q in enumerate(QUESTIONS, 1):
    if out_root:
        out = os.path.join(out_root, f"q{i:02d}")
        c = engine.answer(q, in_dir=r"C:\Users\lossa\Documents\erw\runs\c910\in", out_dir=out, checks=True, log=lambda *a: None)
    else:
        with tempfile.TemporaryDirectory() as out:
            c = engine.answer(q, in_dir=r"C:\Users\lossa\Documents\erw\runs\c910\in", out_dir=out, checks=True, log=lambda *a: None)
    rep = c.get("reproduced") or {}
    print(f"q{i:02d} {q}")
    print(f"    {c['id']} | reproduced {rep.get('python_all_matched')} ({len(rep.get('python') or [])} numbers) | Stata {rep.get('stata')}")
    if c["id"] == "research_refusal":
        print("    " + c["refusal"].split(" The questions it answers today:")[0][:420])
    else:
        print("    " + c["subtitle"])
        print("    WHY: " + c["why"])
        print("    ANSWERS: " + c["answers"])
