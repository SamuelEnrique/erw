"""Chain 910 (session 23020): the second thirty's n02, taken by no answer: "What was the highest real-time price at
ERCOT's hub average in 2025, and on what day?" The ERCOT hub price answer already held the period's highest real-time
interval and its time, in its second paragraph, and was kept from every question with "highest" in it (chain 840, row
BW30: it gave a period's mean to a question about an extreme). It now reads the highest price asked: the highest
real-time 15-minute interval, and the highest day-ahead hour (a new number), each with its time; the lowest stays not taken.

    C:\\Users\\lossa\\Documents\\erw\\.venv\\Scripts\\python.exe runs\\c910\\patch_ercot_hub_highest.py

Each old text must be there exactly once; nothing is written otherwise.
"""
import os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "warehouse", "analysis", "research", "q_ercot_hub_price.py")
PAIRS = [
    ('    words = HUBS[hub][0] + ("" if named else " (no hub was named)")\n',
     '    words = HUBS[hub][0] + ("" if named else " (no hub was named)")\n'
     '    # chain 910 (session 23020, the second thirty\'s n02): the period\'s highest price, asked for, leads the card. A day asked for any\n'
     '    # other reason ("on which day was it lowest") is not found by this answer, and is refused by name\n'
     '    ql = (question or "").lower()\n'
     '    highest = bool(re.search(r"\\b(highest|maximum|max)\\b", ql))\n'
     '    if re.search(r"\\b(which|what) day\\b", ql) and not highest:\n'
     '        raise NoData("the question asks for a day; this answer gives a period\'s mean prices and the time of its highest price, and finds no other day")\n'),
    ('                  "negative": negative, "above": above,\n',
     '                  "negative": negative, "above": above, "highest": highest,\n'),
    ('    hi = max(r_, key=lambda x: x["usd_mwh"])\n',
     '    hi = max(r_, key=lambda x: x["usd_mwh"])\n'
     '    hd = max(d, key=lambda x: x["usd_mwh"])      # session 23020: the highest day-ahead hour, beside the highest real-time interval\n'),
    ('            "gap_usd": md - mr, "rtm_max_usd": hi["usd_mwh"], "rtm_max_interval_utc": hi["interval_start_utc"],\n',
     '            "gap_usd": md - mr, "rtm_max_usd": hi["usd_mwh"], "rtm_max_interval_utc": hi["interval_start_utc"],\n'
     '            "dam_max_usd": hd["usd_mwh"], "dam_max_hour_utc": hd["interval_start_utc"],\n'),
    ('    max_local = pd.Timestamp(n["rtm_max_interval_utc"]).tz_convert(TZ).strftime("%d %B %Y, %H:%M").lstrip("0")\n',
     '    max_local = pd.Timestamp(n["rtm_max_interval_utc"]).tz_convert(TZ).strftime("%d %B %Y, %H:%M").lstrip("0")\n'
     '    if meta.get("highest") and not meta.get("negative") and meta.get("above") is None:      # session 23020 (n02): the highest price asked for\n'
     '        dam_local = pd.Timestamp(n["dam_max_hour_utc"]).tz_convert(TZ).strftime("%d %B %Y, %H:%M").lstrip("0")\n'
     '        rt = f"the highest real-time price at {w} was USD {fmt(n[\'rtm_max_usd\'], 2)} per MWh, in the 15-minute interval beginning {max_local} Central"\n'
     '        da = f"the highest day-ahead price at {w} was USD {fmt(n[\'dam_max_usd\'], 2)} per MWh, in the hour beginning {dam_local} Central"\n'
     '        first, second = (da, rt) if meta["lead"] == "dam" else (rt, da)\n'
     '        sub = f"In {lab}, {first}; {second.replace(\' at \' + w, \'\', 1)}"\n'),
    ('print("rtm_max_usd=%%.3f" %% rt.max())\n', 'print("rtm_max_usd=%%.3f" %% rt.max())\nprint("dam_max_usd=%%.3f" %% da.max())\n'),
    ('AVOID = tuple(globals().get("AVOID", ())) + ("median", "percentile", "quartile")\n',
     'AVOID = tuple(globals().get("AVOID", ())) + ("median", "percentile", "quartile")\n'
     '# chain 910 (session 23020): the highest price and its day are read (compute, card); the lowest, a peak and a spike stay not taken\n'
     'AVOID = tuple(a for a in AVOID if a not in ("highest", "maximum", "which day", "what day"))\n'),
    ('    if meta["lead"] == "both":\n        raise NoData("the question does not say which figure to set side by side: the day-ahead mean, the real-time mean or the gap between them")\n',
     '    if meta.get("highest"):      # session 23020: the highest price of the period, the day-ahead hour when day-ahead alone is named\n'
     '        return (("dam_max_usd", f"Highest hourly day-ahead price of {lab}", "USD {} per MWh", 2) if dam else\n'
     '                ("rtm_max_usd", f"Highest 15-minute real-time price of {lab}", "USD {} per MWh", 2))\n'
     '    if meta["lead"] == "both":\n        raise NoData("the question does not say which figure to set side by side: the day-ahead mean, the real-time mean or the gap between them")\n'),
]
s = open(P, encoding="utf-8", newline="").read().replace("\r\n", "\n")
bad = [(o[:60], s.count(o)) for o, _ in PAIRS if s.count(o) != 1]
if bad:
    raise SystemExit(f"not written: {bad}")
for o, n in PAIRS:
    s = s.replace(o, n)
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("written:", len(PAIRS))
