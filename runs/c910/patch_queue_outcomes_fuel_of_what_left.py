"""Chain 910 (session 23015): a near neighbour of the new answer queue_fuel_shares caught the queue outcomes answer:
"What share of the MW withdrawn from CAISO's interconnection queue was solar?" (of what withdrew, the part that is
solar) was given "of the solar projects that left, the share that withdrew". The fuel as what the share IS, not as
whose share it is, is now refused by name.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_queue_outcomes_fuel_of_what_left.py

The old text must be there exactly once.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research", "q_queue_outcomes.py")
OLD = ('    fuels = [f for f, words in ASKED_FUEL.items() if any(w in q for w in words)]\n'
       '    if len(fuels) > 1:\n'
       '        raise NoData("the question names more than one fuel; this answer reads one, or all")\n'
       '    years = sorted(set(re.findall(r"\\b((?:19|20)\\d\\d)\\b", q)))\n')
NEW = ('    fuels = [f for f, words in ASKED_FUEL.items() if any(w in q for w in words)]\n'
       '    if len(fuels) > 1:\n'
       '        raise NoData("the question names more than one fuel; this answer reads one, or all")\n'
       '    # chain 910 (session 23015): "what share of the MW withdrawn from CAISO\'s queue was solar" asks what part of what left is one\n'
       '    # fuel; it was given, of the solar projects that left, the share that withdrew. The fuel as what the share is is refused\n'
       '    is_fuel = re.search(r" (?:is|was|are|were|came from|comes from|made up of) (?:in )?(?:the )?(batter\\w*|storage|solar|wind|natural gas|gas|nuclear) ", q)\n'
       '    if is_fuel:\n'
       '        raise NoData(f"the question asks what share of what left a queue is {is_fuel.group(1)}; this answer gives, of one fuel\'s projects that left "\n'
       '                     "(or of all), the share that reached operation and the share that withdrew, not one fuel\'s part of what left")\n'
       '    years = sorted(set(re.findall(r"\\b((?:19|20)\\d\\d)\\b", q)))\n')
s = open(P, encoding="utf-8", newline="").read().replace("\r\n", "\n")
if s.count(OLD) != 1:
    raise SystemExit(f"not written: the old text is there {s.count(OLD)} times")
open(P, "w", encoding="utf-8", newline="\n").write(s.replace(OLD, NEW))
print("written")
