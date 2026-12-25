# Chain 1007, helper A.  <venv python> docs/state/c1007/menus.py
# the menu's names as controls of shared.json, read from site/lib/pages.ts (today, place) and from the page files (new).
# Run again whenever another helper changes a menu name: it takes the old menu entries out and puts the new ones in.
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))).replace(os.sep, "/") + "/"
PAGES = ROOT + "docs/state/c1007/pages/"
TS = ROOT + "site/lib/pages.ts"

# address of the menu entry -> the page file whose menu.new is the settled one
FILE = {"/board": "board", "/prices": "prices", "/supply": "supply", "/severance": "severance", "/impact": "impact", "/cost-of-power/battery": "battery",
        "/cost-of-power/seller": "seller", "/cost-of-power": "cost_of_power", "/battery/customer": "battery_customer", "/grid": "grid_us48", "/conditions": "conditions",
        "/congestion": "congestion", "/demand": "demand", "/forecast": "forecast", "/industry": "industry", "/curtailment": "curtailment",
        "/curtailment/where-when": "curtailment_where_when", "/map": "map", "/datacenters": "datacenters", "/storage": "storage", "/companies": "companies",
        "/states": "states", "/queues/places": "queues_places", "/storage/places": "storage_places", "/research": "research", "/ask": "ask", "/events": "events",
        "/policy": "policy", "/ai-energy": "ai_energy", "/play/battery": "play_battery", "/tour": "tour", "/learn/bill": "learn_bill", "/learn/problems": "learn_problems",
        "/play/ev": "play_ev", "/data": "data", "/about": "about", "/terms": "terms"}
# pages no file covers: they stay shut, or are for our own people (left out)
MINE = {"/equities": ("Energy company shares", "The page stays shut. 'Equities' is a trader's word."),
        "/shoulder": ("The evening hours", "The page stays shut. 'Shoulder' means nothing outside a control room."),
        "/deals": ("Deals", "Kept. The page stays shut."),
        "/deals/capital": ("Money raised", "The page stays shut. 'Capital flows' reads as money crossing borders.")}
SKIP = {"/contracts", "/thesis", "/digest", "/roundup", "/subscribe"}
SUBS = {"Infrastructure Economics": ("Project costs and earnings", "It stands beside a group named Infrastructure and is read as the same thing. What it holds: what batteries and plants earn, what a datacenter pays."),
        "States and authorities": ("By state and place", "'Authorities' reads as governments; these are the bodies that balance a grid.")}


def entries():
    group = sub = None
    out = []
    lines = open(TS, encoding="utf-8").read().splitlines()
    for n, s in enumerate(lines, 1):
        m = re.match(r'^    label: "([^"]+)"', s)
        if m:
            group, sub = m.group(1), None
            continue
        m = re.match(r'^      label: "([^"]+)"', s)
        if m:
            sub = m.group(1)
            out.append(("sub", group, sub, None, n, None))
            continue
        m = re.match(r'^\s+\{ href: "([^"]+)", label: "([^"]+)", line: "', s)
        if m and group:
            menu = re.search(r', menu: "([^"]+)" \}', s)
            out.append(("page", group, sub if s.startswith("        {") else None, m.group(1), n, menu.group(1) if menu else m.group(2)))
    return out


def main():
    path = PAGES + "shared.json"
    p = json.load(open(path, encoding="utf-8"))
    p["controls"] = [c for c in p["controls"] if not c.get("where", "").startswith("the menu, ")]
    at = next(i for i, c in enumerate(p["controls"]) if c["today"].startswith("Economics, Grid,")) + 1
    new, waiting, moved = [], [], []
    for kind, group, sub, href, n, today in entries():
        if kind == "sub":
            if sub in SUBS:
                new.append({"where": f"the menu, {group}: the heading over its last names", "kind": "heading", "today": sub, "at": f"site/lib/pages.ts:{n}", "new": SUBS[sub][0], "why": SUBS[sub][1]})
            continue
        if href in SKIP:
            continue
        if href in MINE:
            name, why = MINE[href]
        else:
            f = PAGES + FILE[href] + ".json"
            if not os.path.exists(f):
                waiting.append(FILE[href])
                name, why = today, "Kept."
            else:
                q = json.load(open(f, encoding="utf-8"))
                name = q["menu"].get("new") or today
                why = "Kept." if name == today else f"As in {FILE[href]}.json, which says why."
        if name != today:
            moved.append(f"{today} -> {name}")
        new.append({"where": f"the menu, {group}" + (f", under {SUBS[sub][0]}" if sub in SUBS else ""), "kind": "link", "today": today, "at": f"site/lib/pages.ts:{n}", "new": name, "why": why})
    p["controls"][at:at] = new
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(p, indent=1, ensure_ascii=False) + "\n")
    print(f"menus: {len(new)} entries; new names: {'; '.join(moved)}; files not there yet: {', '.join(waiting)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
