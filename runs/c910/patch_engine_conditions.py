"""Chain 910 (session 23018): the fourth twenty of near neighbours (twenty_d_c910.json), aimed at the older answers: 13
answered, 8 of them with a condition of the question dropped. Five of the eight are conditions any card would drop, so
they join the engine's own list (CONDITION, chain 840's row BW58): a card that does read one names it in CONDITIONS_READ.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_engine_conditions.py

  p01  "during the solar hours" was given the whole year's figures (hub_price_year)                 hours of the day
  p03  "in the summer of 2025" was given the year 2025 (ercot_hub_price)                             a season
  p14  "on how many days ... above 100 dollars" was given the year's hours below zero (spp_hub_year) a count of days
  p15  "the largest industrial customers" was given all industrial customers (retail_power)         a size of customer
  p16  "have posted financial security" was given every active project (queue_mw)                   a stage of the queue

The old text must be there exactly once.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research", "engine.py")
OLD = ('                       r"at least \\d[\\d,]*|\\d[\\d,]* (?:mw|megawatts?) or (?:more|larger)|because of|due to|caused by|refuel\\w*)\\b")\n')
NEW = ('                       r"at least \\d[\\d,]*|\\d[\\d,]* (?:mw|megawatts?) or (?:more|larger)|because of|due to|caused by|refuel\\w*|"\n'
       '                       # chain 910 (session 23018, the fourth twenty): hours of the day, a season, a count of days, a size of customer or\n'
       '                       # project, a stage of the queue: each was dropped by an older card and the whole period or population given\n'
       '                       r"(?:solar|sunlight|daylight|daytime|evening|morning|afternoon|nighttime|overnight|midday) hours?|"\n'
       '                       r"summers?|winters?|springs?|autumns?|how many days|"\n'
       '                       r"(?:largest|biggest|smallest) (?:\\w+ ){0,2}(?:customers?|projects?|loads?|plants?|generators?|users?|buyers?)|"\n'
       '                       r"financial security|security deposit|site control)\\b")\n')
s = open(P, encoding="utf-8", newline="").read().replace("\r\n", "\n")
if s.count(OLD) != 1:
    raise SystemExit(f"not written: the old text is there {s.count(OLD)} times")
open(P, "w", encoding="utf-8", newline="\n").write(s.replace(OLD, NEW))
print("written")
