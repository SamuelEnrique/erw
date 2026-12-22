#!/usr/bin/env python3
"""The three Christmas stills of 22 December in the template of the posted videos (motion/src/Post.tsx: the kicker, a plain title,
the rule at 884, the source line under it), with the map's legend row above the rule and its unit first. No words but those.
HTML photographed by headless Chrome at scale 2; no bundle, no install. Usage: draw.py <fontsource folder> <chrome.exe> <out> <temp>"""
import json, os, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); OLD = os.path.join(HERE, "..", "christmas"); fonts, chrome, out, tmp = [os.path.abspath(p) for p in sys.argv[1:5]]
J = lambda p: json.load(open(p, encoding="utf-8")); M, NUDGE = J(os.path.join(OLD, "regions_map.json")), J(os.path.join(OLD, "label_places.json"))
NUDGE["NE"]["at"], NUDGE["CAL"]["at"], NUDGE["TEN"]["at"] = [1024, 240], [68, 322], [697, 366]   # clear of the borders
SL, EV, GA = J(os.path.join(OLD, "late_morning.json"))["regions"], J(os.path.join(HERE, "evening.json")), J(os.path.join(HERE, "gas.json"))
C = {"fog": "#F7F3EA", "rule": "#E3DED1", "cap": "#6B675F", "ink": "#2E2D29", "card": "#8C1515"}; RAMP, NONE = ["#E3C5BF", "#BC6D69", "#8C1515"], "#D3CDBF"
half = lambda x: int(x * 2 + .5) / 2; H = {.5: "½ hour", 1.: "1 hour", 1.5: "1½ hours"}
def pct(D, cuts):
    """a region is drawn when its Christmases fall in at least two of three; else it has no clear sign and is grey"""
    o = {}
    for r, v in D.items():
        x = int(-v["median"] + .5); o[r] = (sum(x > c for c in cuts), f"{x}%") if v["lower"] * 3 >= v["n"] * 2 else (None, "varies")
    return o
def words(o):
    a = [[int(t[:-1]) for k, t in o.values() if k == i] for i in range(3)]; return [f"{min(x)} to {max(x)}" for x in a]
ev, ga = pct(EV, (8, 12)), pct(GA, (15, 20))
VIEWS = {
 "christmas_evening": dict(title="Christmas evening is<br>quieter than a Sunday", at=ev, unit="% less electricity used, 5 to 9 pm", words=words(ev),
   src="Source: EIA-930 hourly demand and NOAA temperatures, via ERW. Median of the Christmases of 2019 to 2025, local time, against December Sundays at the same temperature."),
 "christmas_gas": dict(title="On Christmas Day, gas<br>power plants slow down", at=ga, unit="% less than an average December day", words=words(ga),
   src="Source: EIA-930 hourly generation and NOAA temperatures, via ERW. Electricity made from gas, median of the Christmases of 2019 to 2025, against December days at the same temperature."),
 "christmas_sleeps_in": dict(title="On Christmas morning,<br>America sleeps in", at={r: ([.5, 1., 1.5].index(half(v["median_min"] / 60)), H[half(v["median_min"] / 60)]) for r, v in SL.items()}, unit="Hours later than a working day", words=["½", "1", "1½"],
   src="Source: EIA-930 hourly demand and NOAA temperatures, via ERW. When the morning climb in electricity use is half done. Median of the Christmases of 2019 to 2025, against working days at the same temperature, to the nearest half hour."),
}
def face(fam, folder, w): return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file:///{fonts.replace(os.sep, '/')}/{folder}/files/{folder}-latin-{w}-normal.woff2')}}"
FONT = face("S", "source-serif-4", 600) + face("P", "ibm-plex-sans", 400) + face("P", "ibm-plex-sans", 500)
def draw(vid):
    v = VIEWS[vid]; col = lambda r: NONE if v["at"][r][0] is None else RAMP[v["at"][r][0]]; W = 872; k = W / M["width"]
    g = "".join(f'<path d="{x["d"]}" fill="{col(r)}" stroke="{C["fog"]}" stroke-width="3" stroke-linejoin="round" fill-rule="evenodd"/>' for r, x in M["regions"].items())
    g += f'<path d="{M["states"]}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width=".8"/>'; t = ""
    for r, x in M["regions"].items():
        n = NUDGE.get(r, {}); px, py = n.get("at", x["at"]); line = n.get("line"); a = n.get("anchor", "middle"); ink = C["ink"] if line or v["at"][r][0] in (0, None) else "#fff"
        if line: t += f'<path d="M{line[0]},{line[1]}L{line[2]},{line[3]}" stroke="{C["ink"]}" stroke-width="1.6"/>'
        t += f'<text x="{px}" y="{py}" text-anchor="{a}" fill="{ink}" font-family="P" font-weight="400" font-size="{n.get("size", 22)}">{SL[r]["name"]}</text><text x="{px}" y="{py + 28}" text-anchor="{a}" fill="{ink}" font-family="P" font-weight="500" font-size="{n.get("num", 28)}">{v["at"][r][1]}</text>'
    tiles = list(zip(RAMP, v["words"])) + ([(NONE, v["none"])] if v.get("none") else [])
    leg = "".join(f'<span style="display:inline-flex;align-items:center;margin-left:22px"><i style="width:28px;height:28px;background:{c};margin-right:9px"></i>{w}</span>' for c, w in tiles)
    html = f"""<!doctype html><meta charset=utf-8><style>{FONT}*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1080px;background:{C['fog']};color:{C['ink']};font-family:P;position:relative;overflow:hidden}}div{{position:absolute}}</style>
<div style="left:72px;top:64px;line-height:1;display:flex;align-items:baseline;gap:10px"><span style="font:600 34px/1 S;color:{C['card']}">ERW</span><span style="font:400 32.5px/1 P;position:relative;top:-2.5px">Research</span></div>
<div style="left:72px;right:72px;top:126px;font:600 62px/1.1 S">{v['title']}</div>
<svg style="position:absolute;left:{(1080 - W) // 2}px;top:272px;overflow:visible" width="{W}" height="{M['height'] * k:.0f}" viewBox="0 0 {M['width']} {M['height']}">{g}{t}</svg>
<div style="left:72px;right:72px;top:836px;height:30px;font:400 23px/1 P;display:flex;align-items:center;white-space:nowrap"><span style="margin-right:6px">{v['unit']}</span>{leg}</div>
<div style="left:72px;right:72px;top:884px;height:2px;background:{C['rule']}"></div>
<div style="left:72px;right:72px;top:914px;font:400 21px/1.42 P;color:{C['cap']}">{v['src']}</div>"""
    p = os.path.join(tmp, vid + ".html"); open(p, "w", encoding="utf-8").write(html); png = os.path.join(out, vid + "_sq.png")
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars", "--force-device-scale-factor=2", "--window-size=1080,1080", f"--user-data-dir={os.path.join(tmp, 'chrome_' + vid)}",
                    "--virtual-time-budget=4000", f"--screenshot={png}", "file:///" + p.replace(os.sep, "/")], check=True, capture_output=True, timeout=60)
    return vid, os.path.getsize(png), v["words"], {r: x[1] for r, x in v["at"].items()}
os.makedirs(out, exist_ok=True)
with ThreadPoolExecutor(3) as ex:
    for z in ex.map(draw, VIEWS): print(*z)
