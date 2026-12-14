"""Chain 910 (session 23021): the ERCOT hub price answer's three refusals of the fifth twenty (each part of a period, a
rank, a count with no level) are raised before any table is read: they depend on the question alone. Found by their test.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_ercot_refuse_first.py
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research", "q_ercot_hub_price.py")
BLOCK = (
    '    # chain 910 (session 23021, the fifth twenty\'s e05 to e07): one period\'s figures are not a figure for each month, the second-highest\n'
    '    # price is not the highest, and a count of how often something happened needs a level in USD per MWh\n'
    '    each = re.search(r"\\b(?:each|every) (?:month|day|week|hour|quarter)\\b|\\bmonth by month\\b|\\bby month\\b|\\bmonthly\\b|\\bdaily\\b|\\bday by day\\b", ql)\n'
    '    if each:\n'
    '        raise NoData(f"the question asks for \\"{each.group(0)}\\"; this answer gives one period\'s figures (a month or a year), not a figure for each "\n'
    '                     "part of it")\n'
    '    rank = re.search(r"\\b(second|third|fourth|fifth|\\d+(?:st|nd|rd|th))[- ](?:highest|largest|dearest)\\b|\\btop (?:\\d+|two|three|five|ten)\\b", ql)\n'
    '    if rank:\n'
    '        raise NoData(f"the question asks for \\"{rank.group(0)}\\"; this answer holds a period\'s highest price and its time, and no other rank")\n'
    '    if re.search(r"\\b(how often|how many times)\\b", ql) and threshold_of(question) is None and not re.search(\n'
    '            r"below zero|negative|under zero|less than zero", ql):\n'
    '        raise NoData("the question counts how often something happened to the price and names no level in USD per MWh; this answer counts the "\n'
    '                     "intervals and hours above a level named in dollars, or below zero")\n'
)
HEAD = 'def compute(in_dir=None, question=None):\n    hub, named, month, year, lead = read_question(question)\n'
s = open(P, encoding="utf-8", newline="").read().replace("\r\n", "\n")
if s.count(BLOCK) != 1 or s.count(HEAD) != 1 or "def _not_read(" in s:
    raise SystemExit(f"not written: the block is there {s.count(BLOCK)} times, the head {s.count(HEAD)} times")
s = s.replace(BLOCK, "")
helper = ('def _not_read(question):\n'
          '    """NoData for what the question asks and this answer does not give, read from the question alone, before any table."""\n'
          '    ql = (question or "").lower()\n' + BLOCK + '\n\n')
s = s.replace(HEAD, helper + 'def compute(in_dir=None, question=None):\n    _not_read(question)\n    hub, named, month, year, lead = read_question(question)\n')
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("written")
