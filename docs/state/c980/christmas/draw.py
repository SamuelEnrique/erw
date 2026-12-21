#!/usr/bin/env python3
"""Chain 980 part A: the Christmas map stills in the approved post look (header, plain title, map, legend, rule, source),
drawn as one HTML page and photographed by headless Chrome at scale 2 (2160 x 2160). No Remotion bundle, no install.
Usage: draw.py <fontsource folder> <chrome.exe> <out folder> <temp folder>"""
import json, os, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); fonts, chrome, out, tmp = [os.path.abspath(p) for p in sys.argv[1:5]]
M = json.load(open(os.path.join(HERE, "regions_map.json"))); L = json.load(open(os.path.join(HERE, "late_morning.json")))["regions"]
C = {"fog": "#F7F3EA", "rule": "#E3DED1", "cap": "#6B675F", "ink": "#2E2D29", "card": "#8C1515"}
RAMP = ["#E3C5BF", "#BC6D69", "#8C1515"]
half = lambda x: int(x * 2 + 0.5) / 2                       # nearest half hour, a tie goes up
VIEWS = {
 "christmas_sleeps_in": dict(title="On Christmas morning,<br>America sleeps in", cls={r: half(v["median_min"] / 60) for r, v in L.items()}, steps=[0.5, 1.0, 1.5],
   legend="How much later electricity use climbs than on<br>a working day. A normal Sunday is about the same.", words=["½ hour", "1 hour", "1½ hours"], lab={0.5: "½ hour", 1.0: "1 hour", 1.5: "1½ hours"},
   src="Source: EIA-930 hourly demand and NOAA temperatures, via ERW (eia930_ba_demand_hourly, noaa_region_station_hourly). When the morning climb is half done, against working days just as warm or cold. Median of the Christmases of 2019 to 2025, to the nearest half hour; single years vary."),
}
VIEWS["christmas_like_sunday"] = dict(VIEWS["christmas_sleeps_in"], title="On Christmas, America<br>sleeps in like it’s Sunday")
# label places nudged by hand, in map units; an outside label gets a leader line
NUDGE = json.load(open(os.path.join(HERE, "label_places.json")))
def face(fam, folder, w): return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('file:///{fonts.replace(os.sep, '/')}/{folder}/files/{folder}-latin-{w}-normal.woff2')}}"
FONT = face("S", "source-serif-4", 600) + face("P", "ibm-plex-sans", 400) + face("P", "ibm-plex-sans", 500) + face("N", "ibm-plex-mono", 500)
os.makedirs(out, exist_ok=True)
for vid, v in VIEWS.items():
    ramp = v.get('ramp', RAMP); dark = [False, 'ramp' not in v, True]
    col = lambda r: ramp[v["steps"].index(v["cls"][r])]
    k = 936 / M["width"]
    g = "".join(f'<path d="{x["d"]}" fill="{col(r)}" stroke="{C["fog"]}" stroke-width="3" stroke-linejoin="round" fill-rule="evenodd"/>' for r, x in M["regions"].items())
    g += f'<path d="{M["states"]}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width=".8"/>'
    t = ""
    for r, x in M["regions"].items():
        n = NUDGE.get(r, {}); px, py = n.get("at", x["at"]); outside = n.get("line")
        ink = C["ink"] if outside or not dark[v["steps"].index(v["cls"][r])] else "#fff"; a = n.get("anchor", "middle")
        if outside: t += f'<path d="M{outside[0]},{outside[1]}L{outside[2]},{outside[3]}" stroke="{C["ink"]}" stroke-width="1.6"/>'
        t += f'<text x="{px}" y="{py}" text-anchor="{a}" fill="{ink}" font-family="P" font-weight="400" font-size="{n.get("size", 21)}">{L[r]["name"]}</text>'
        t += f'<text x="{px}" y="{py + 28}" text-anchor="{a}" fill="{ink}" font-family="P" font-weight="500" font-size="{n.get("num", 27)}">{v["labels"][r] if v.get("labels") else v["lab"][v["cls"][r]]}</text>'
    leg = "".join(f'<span style="display:inline-flex;align-items:center;margin-left:20px"><i style="width:30px;height:30px;background:{c};margin-right:10px"></i>{w}</span>' for c, w in zip(ramp, v["words"]))
    html = f"""<!doctype html><meta charset=utf-8><style>{FONT}*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1080px;background:{C['fog']};color:{C['ink']};font-family:P;position:relative;overflow:hidden}}div{{position:absolute}}</style>
<div style="left:72px;top:58px;line-height:1.2;display:flex;align-items:baseline;gap:10px"><span style="font:600 34px S;color:{C['card']}">ERW</span><span style="font:400 32.5px P;position:relative;top:-2.5px">Research</span></div>
<div style="left:72px;right:60px;top:118px;font:600 62px/1.1 S">{v['title']}</div>
<svg style="position:absolute;left:72px;top:268px;overflow:visible" width="936" height="{M['height'] * k:.0f}" viewBox="0 0 {M['width']} {M['height']}">{g}{t}</svg>
<div style="left:72px;top:868px;font:400 21px/1.35 P;color:{C['cap']}">{v['legend']}</div><div style="right:72px;top:880px;font:500 22px P;display:flex">{leg}</div>
<div style="left:72px;right:72px;top:944px;height:2px;background:{C['rule']}"></div>
<div style="left:72px;right:72px;top:958px;font:400 18.5px/1.4 P;color:{C['cap']}">{v['src']}</div>"""
    p = os.path.join(tmp, vid + ".html"); open(p, "w", encoding="utf-8").write(html); png = os.path.join(out, vid + "_sq.png")
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--hide-scrollbars", "--force-device-scale-factor=2", "--window-size=1080,1080",
                    f"--user-data-dir={os.path.join(tmp, 'chrome')}", "--virtual-time-budget=4000", f"--screenshot={png}", "file:///" + p.replace(os.sep, "/")], check=True, capture_output=True, timeout=60)
    print(vid, os.path.getsize(png), v["cls"])
