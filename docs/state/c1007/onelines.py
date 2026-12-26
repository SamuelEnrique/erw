"""One sentence, one figure, under every title. Applied after the helpers have finished; a line that changed since is only printed."""
import json
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from onetmpl import T
B = (os.environ.get("C1007_PAGES") or "C:/Users/lossa/Documents/erw-c1007/docs/state/c1007/pages").rstrip("/") + "/"
WRITE = "--write" in sys.argv[1:]
_was = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lines_f67.json")
WAS = json.load(open(_was, encoding="utf-8")) if os.path.exists(_was) else {}
# page: (how the line of 23:08 began, the one sentence)
L = {
    "ai_energy": ("A typical text question", "A typical text question to Google's Gemini assistant took 0.24 watt-hours of electricity in May 2025, by Google's own measurement."),
    "ask": ("Ask in your own words", "Ask in your own words, such as how much solar power California's grid turned away in 2024: the answer is 3.2 million megawatt-hours, and it comes with who published it."),
    "ask_ercot": ("The real-time wholesale price", "Ask for a figure such as this one: the real-time wholesale price of power in Texas averaged 3.7 cents a kilowatt-hour in October 2026."),
    "board": ("Day-ahead wholesale power averaged", "Day-ahead wholesale power in Southern California averaged USD 26.61 per megawatt-hour on 25 December 2026, 10.6 percent more than on the same day a year before."),
    "demand_consumption": ("Businesses in Nebraska", "Businesses in Nebraska bought 20.0 percent more electricity in the twelve months to October 2026 than in the twelve before, nearly five times the national rate."),
    "demand_country": ("The Southwest", "The Southwest, from Arizona to El Paso, used 17.1 percent more electricity in 2025 than in 2019, while New York used less."),
    "event_caiso_2020": ("California's grid operator", "On 18 August 2020 demand in California peaked 23.5 percent above earlier years, three days after the second evening of ordered blackouts."),
    "event_cold_2025": ('On 22 January 2025', 'On 22 January 2025 demand for power in Texas peaked 48 percent above the same weekday of the two years before.'),
    "event_cold_2026": ("Texas used 50 percent", "Texas used 50 percent more electricity on 25 January 2026 than on the same weekday of the two years before."),
    "event_covid": ("In the week of 17 May", "In the week of 17 May 2020 the Lower 48 used 10.6 percent less electricity than a year earlier, part of it perhaps the weather's doing."),
    "event_elliott": ("At the storm's worst moment", "At the storm's worst moment, in December 2022, 90,500 megawatts of power plants had failed or gave less than planned, about as much as Texas uses at its peak."),
    "event_ercot_2023": ('The real-time wholesale price', 'The real-time wholesale price of power in Texas reached USD 5.08 a kilowatt-hour on 6 September 2023, in an emergency that ended without blackouts.'),
    "event_heat_2025": ("New England used", "New England used 39.9 percent more electricity on 24 June 2025 than on the same weekday of the two years before, and was back to usual two days later."),
    "explore_interconnection": ('In 2021 developers asked', "Of the 106,000 MW of power plants and batteries that developers asked to connect to California's grid in 2021, almost none was running by November 2026."),
    "forecast": ('Tested afterwards on the days', "Tested afterwards on the days from 24 November to 23 December 2026, our next-day forecast of power demand in Texas missed by 4.68 percent on average, four times the grid operator's miss."),
    "home": ("The price of electricity for US homes", "The price of electricity for US homes rose 32.6 percent in the five years to October 2026, not adjusted for inflation."),
    "in_review": ("We are still checking", "We are still checking this page; the ones below are open to everyone."),
    "learn_bill": ("At September 2026", "At September 2026 wholesale prices, the electricity itself is 11.7 percent of a San Francisco home's power bill; the local wires cost three times as much."),
    "learn_problems": ('In October 2026 the real-time', 'Students work out figures such as this one: in October 2026 wholesale power in Texas averaged USD 40.81 a megawatt-hour more at seven in the evening than at eleven in the morning.'),
    "learn_set": ("On 19 November 2026", "Demand for power peaked at 53,325 megawatts in Texas on 19 November 2026; students read that day's curve and set California's beside it."),
    "not_found": ("The address may be", "The address may be mistyped, or the page may have moved; every page of the site is in the menu above."),
    "play_battery": ("On 10 August 2023", "On 10 August 2023, a hot day in Texas, a home battery trading at wholesale prices could have earned USD 60.97, had every price been known in advance."),
    "play_ev": ("At average US prices", "At average US prices on 9 November 2026, charging a small electric SUV for a year cost USD 1,375 less than filling its gasoline twin; the car itself costs more."),
    "tour": ('Natural gas gave US power plants', 'The tour runs from what makes US electricity, 41 percent of it natural gas in the twelve months to October 2026, to prices, demand and what is being built.'),
    "event_uri": ('From 15 February 2021 blackouts', 'From 15 February 2021 blackouts were ordered in Texas, and for about 86 hours wholesale power stood near its ceiling of nine dollars a kilowatt-hour.'),
    "queues": ('Of the requests to connect', 'Seven in ten of the power plants and batteries that asked to join the US grid from 2000 to 2020 had dropped out by the end of 2025, and fewer than one in five were built.'),
    "queues_places": ('Of 998 requests', "Of 998 requests to connect a power plant or battery to Bonneville Power's lines in the Northwest, 97 had been built by the end of 2025 and six in ten had dropped out."),
    "map_queues": ('Of 361 requests', "Of 361 requests made in 2021 to connect a power plant or battery to California's grid, two had been built by November 2026 and seven in ten had dropped out."),
    "storage": ('In November 2026 the large batteries', 'In November 2026 the large batteries on the US grid could deliver 58,038 MW together, over a hundred times as much as ten years before.'),
    "storage_owners": ("In September 2026 EIA's list", "In September 2026 EIA's list had the large US batteries under 662 company names, none with even four percent of the megawatts, though one owner can stand behind many names."),
    "demo_battery": ('With every price known in advance', 'With every price known in advance, a hundred-megawatt four-hour battery could have made USD 8.04 million in Texas in the year to October 2026, too little to repay what it cost.'),
    "map": ('About 295,000 MW', 'About 295,000 MW of US power plants and batteries were planned or being built in November 2026, one new megawatt for every five already built.'),
    "terms": ('The Energy Research Warehouse is a Stanford', 'The Energy Research Warehouse is a Stanford student research project: nothing here is investment advice, figures may contain errors, and each source keeps its own license.'),
}
# figures a shorter line needs and the old one did not print
MORE = {"board": [{"text": "10.6", "date": "25 December 2026", "file": "site/data/board.json", "expr": "next(r for r in d['rows'] if r['id'] == 'caiso-th-sp15-gen-apnd-da')['moves']['y']['pct']", "raw": 10.62, "date_expr": "next(r for r in d['rows'] if r['id'] == 'caiso-th-sp15-gen-apnd-da')['last']['t']", "how": "The same tile's change over a year: USD 26.61 against 24.06 on 25 December 2025. Both days are Christmas Day; 2025's was a Thursday, 2026's a Friday."}]}
for page, (began, new) in L.items():
    path = B + page + ".json"
    try:
        p = json.load(open(path, encoding="utf-8"))
    except FileNotFoundError:
        print(f"{page}: no file yet")
        continue
    old = p["line"]["new"]
    sentences = len(re.findall(r"[.!?](?:\s|$)", old))
    if old == new:
        continue
    if not old.startswith(began) or old != WAS.get(page, old):  # a helper changed it after I shortened it: theirs stands
        print(f"{page}: CHANGED SINCE ({sentences} sentences): {old}\n      mine: {new}")
        continue
    nums = {re.sub(r"[^\d.]", "", x).strip(".") for x in re.findall(r"\d[\d,.]*", new)}
    figs = [g for g in p["line"].get("figures", []) if str(g["text"]) in new or any(re.sub(r"[^\d.]", "", x).strip(".") in nums for x in re.findall(r"\d[\d,.]*", str(g["text"])))]
    figs += [g for g in MORE.get(page, []) if g["text"] not in [x["text"] for x in figs]]
    gone = [g["text"] for g in p["line"].get("figures", []) if g not in figs]
    lost = [g["text"] for g in figs if str(g["text"]) not in new]
    print(f"{page}: figures out {gone}; not word for word {lost}")
    if WRITE:
        p["line"]["new"], p["line"]["figures"] = new, figs
        if p["line"].get("template"):
            p["line"]["template"] = T[page]
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(p, indent=1, ensure_ascii=False) + "\n")
