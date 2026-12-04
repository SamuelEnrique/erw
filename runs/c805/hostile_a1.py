"""Chain 805 (session 12410): window 3's hostile read A1, A7 (part), A3/A4 (wording), A12. Rule 5 of the general chat
says what "the last N days" and "last month" mean (complete local operating days, each ISO in its own zone, the dates
named); the starters that asked of a month name a closed month whole in its table; starter 6 asks for what it gets, a
wholesale price. Run from the repository root; then export the spec."""
from pathlib import Path


def edit(path, reps):
    p = Path(path)
    s = p.read_text(encoding="utf-8")
    for a, b in reps:
        assert s.count(a) == 1, (path, a[:80])
        s = s.replace(a, b)
    assert chr(0x2014) not in s
    p.write_text(s, encoding="utf-8")


edit("warehouse/chat/ask.py", [
    ("5. Times: series times are interval starts in UTC. Say which time zone you report. For an ISO's operating day, group or filter in its local time zone (tz), as the briefing says.",
     "5. Times: series times are interval starts in UTC. Say which time zone you report. For an ISO's operating day, group or filter in its local time zone (tz), as the briefing says. "
     "\"The last N days\", \"the past week\" and \"last month\" on a price, demand or generation table mean complete local operating days before today (the last complete local calendar month), "
     "in each ISO's own zone: America/Chicago for ERCOT, SPP and MISO, America/Los_Angeles for CAISO, America/New_York for PJM, NYISO and ISO-NE. Give that tz, and start and end as plain local dates. "
     "When two ISOs are compared, read each on its own local days. Name the first and last day in the answer (window 3's hostile read A1, 4 December 2026)."),
])

edit("site/lib/chat/starters.ts", [
    ("// asks of a table in the live set that is public, over a span the tables hold whole (a week to 2 December, a complete\n// month), so that the answer does not depend on which day a reader asks.",
     "// asks of a table in the live set that is public, over a span the tables hold whole (a week to 2 December, a complete\n// month), so that the answer does not depend on which day a reader asks.\n"
     "// Session 12410 (window 3's hostile read A1, A3, A4, A7, A12): a month is named, and closed and whole in its table\n"
     "// (November's hub prices end short of 30 November in cost_of_power_monthly, SPP's carbon intensity holds 739 of\n"
     "// October's 744 local hours); a span of days stays a moving one, because the price and demand tables hold only about a month (a fixed\n"
     "// week would leave the live set during the review), and rule 5 of the chat now reads it as complete local days, each\n"
     "// grid in its own zone, the dates named in the answer. Starter 6 asks for what it gets: a wholesale price, not a bill."),
    ('{ topic: "curtailment", question: "How much solar and wind power did CAISO curtail last month?" },',
     '{ topic: "curtailment", question: "How much solar and wind power did CAISO curtail in November 2026?" },'),
    ('{ topic: "datacenters", question: "What did power cost a datacenter running around the clock at ERCOT\'s hub average last month, in the real-time market?" },',
     '{ topic: "datacenters", question: "What was the average real-time energy price at ERCOT\'s hub average in October 2026, for a datacenter drawing power around the clock?" },'),
    ('{ topic: "emissions", question: "What was the carbon intensity of SPP\'s generation in the latest complete month, in kg of CO2 per MWh?" },',
     '{ topic: "emissions", question: "What was the carbon intensity of SPP\'s generation in September 2026, in kg of CO2 per MWh?" },'),
])
print("ok")
