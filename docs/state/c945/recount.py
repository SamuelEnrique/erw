"""Chain 945, Part A: each shortlisted finding recounted from its own CSV in docs/state/c920/answers (branch
wip/c920-yearend), with the csv module alone. Usage: python recount.py <folder of the answers>. It reads; it writes
nothing but its own lines. Each line gives the recount, then what the review page says."""
import csv
import datetime as dt
import os
import sys

A = sys.argv[1]


def rows(q):
    with open(os.path.join(A, q + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def by(q):
    d = {}
    for r in rows(q):
        d.setdefault(r["role"], []).append((r["ts_utc"], float(r["value"]), r["entity"], r["label"], r["variable"]))
    return d


def S(d, k):
    return sum(x[1] for x in d[k])


def say(tag, got, page):
    print(f"{tag} | recount: {got} | page: {page}")


def main():
    # item 1, the reserve
    d = by("q141")
    w = sorted(d["all"])
    now = w[-1]
    lower = [x for x in w if x[1] < now[1]]
    top = max(w, key=lambda x: x[1])
    y26 = [x for x in w if x[0] >= "2026-01-01"]
    pk = max(y26, key=lambda x: x[1])
    since = min(y26, key=lambda x: x[0])
    say("1 reserve", f"{now[0][:10]} {now[1]/1000:.1f} m; weeks held {len(w)} from {w[0][0][:10]} at {w[0][1]/1000:.1f}; weeks lower "
        f"{len(lower)}; top {top[0][:10]} {top[1]/1000:.1f}; 2026 high {pk[0][:10]} {pk[1]/1000:.1f}; first week of 2026 {since[0][:10]} {since[1]/1000:.1f}; "
        f"drawn from the 2026 high {(pk[1]-now[1])/1000:.1f} ({100*(1-now[1]/pk[1]):.1f}%)",
        "267; none lower since Aug 1982; 727 in Jan 2010; 415 in March; 148 and 36%")
    # item 4, diesel and item 16, gasoline
    d = by("q50")
    yrs = sorted(k for k in d if k.startswith("dsl_"))
    m = {k[4:]: S(d, k) / len(d[k]) for k in yrs}
    n = {k[4:]: len(d[k]) for k in yrs}
    best = sorted(m.items(), key=lambda x: -x[1])[:3]
    say("4 diesel", f"top years {[(a, round(b, 3), n[a]) for a, b in best]}; 2025 {m['2025']:.3f}; 2026 over 2025 {100*(m['2026']/m['2025']-1):.1f}%; last week {max(d['dsl_2026'])[0][:10]}",
        "5.21; +42%; 2022 5.01; 49 weeks")
    # item 2 and 63, the household price
    d = by("q13")
    st = sorted({k[:2] for k in d})
    ch, gap = {}, []
    for s in st:
        try:
            a, b = S(d, s + "_pq26") / S(d, s + "_q26"), S(d, s + "_pq25") / S(d, s + "_q25")
            if len(d[s + "_pq26"]) < 9 or len(d[s + "_pq25"]) < 9:
                gap.append(s)
                continue
            ch[s] = (100 * (a / b - 1), a / 10, b / 10)
        except KeyError:
            gap.append(s)
    us = ch.pop("US", None)
    say("2 price map", f"areas {len(ch)} (DC in: {'DC' in ch}); rose {sum(v[0] > 0 for v in ch.values())}; fell {[k for k, v in ch.items() if v[0] <= 0]}; "
        f"CT {ch['CT'][0]:.1f}%; OH {ch['OH'][0]:.1f}%; US {us}; without all months {gap}", "47 of 48 and DC; CT; US +6.1, 18.19 and 17.14")
    d = by("q14")
    k = {x: (S(d, x), len(d[x])) for x in d}
    say("2 price US", str(k)[:400], "18.19 against 17.14")
    # item 5, Easter
    d = by("q08")
    easter = {2019: "04-21", 2020: "04-12", 2021: "04-04", 2022: "04-17", 2023: "04-09", 2024: "03-31", 2025: "04-20"}
    out, yes = [], 0
    for y in range(2019, 2026):
        v = sorted((x[1], x[0][:10]) for x in d[f"y{y}"])
        e = next(i for i, x in enumerate(v) if x[1] == f"{y}-{easter[y]}") + 1
        c = next(i for i, x in enumerate(v) if x[1] == f"{y}-12-25") + 1
        yes += e == 1
        out.append((y, "easter rank", e, "christmas rank", c, "quietest", v[0][1], len(v)))
    say("5 easter", f"{yes} of 7; {out}", "5 of 7; Christmas 2025 23rd")
    # item 6, hours without power
    d = by("q110")
    us = S(d, "us25_w_cm") / S(d, "us25_w_cu") / 60
    uo = S(d, "us25_wo_cm") / S(d, "us25_wo_cu") / 60
    sts = {k[:2]: S(d, k) / S(d, k[:2] + "_cu") / 60 for k in d if len(k) == 5 and k.endswith("_cm") and k[:2] != "us"}
    ys = {y: (round(S(d, f"us{y}_w_cm") / S(d, f"us{y}_w_cu") / 60, 2), round(S(d, f"us{y}_wo_cm") / S(d, f"us{y}_wo_cu") / 60, 2)) for y in range(15, 26)}
    top = sorted(sts.items(), key=lambda x: -x[1])
    say("6 outage", f"US {us:.2f} with storms, {uo:.2f} without; top {[(a, round(b, 1)) for a, b in top[:3]]}; least {[(a, round(b, 1)) for a, b in top[-2:]]}; OH {sts.get('OH', 0):.1f}; years {ys}",
        "4.5; 2.1; WV 16.9, VA 12.7, OH 3.4, AZ 1.1; 3.5 in 2015, 11.0 in 2024")
    # item 7, the burden
    d = by("q130")
    b = {k: (100 * S(d, f"ami_{k}_ch") / S(d, f"ami_{k}_ih"), S(d, f"ami_{k}_ch") / S(d, f"ami_{k}_h"), S(d, f"ami_{k}_h") / 1e6)
         for k in ("0_30", "30_60", "60_80", "80_100", "100_150", "150_up")}
    sb = sorted(((100 * d[s + "_cost0"][0][1] / d[s + "_inc0"][0][1], s) for s in {k[:2] for k in d if k.endswith("_cost0")}), reverse=True)
    say("7 burden", f"{ {k: tuple(round(x, 2) for x in v) for k, v in b.items()} }; states high {sb[0]}, low {sb[-1]}", "16.1% and $1,999; 1.4% and $2,813; ME 26, WA 10")
    # item 8, the South and New England
    d = by("q221")
    south = "DE MD DC VA WV NC SC GA FL KY TN AL MS AR LA OK TX".split()
    ne = "CT ME MA NH RI VT".split()

    def bill(ss):
        spend = sales = cust = 0
        for s in ss:
            p = {x[0]: x[1] for x in d[s + "_p"]}
            q = {x[0]: x[1] for x in d[s + "_mwh"]}
            spend += sum(p[t] * q[t] for t in p)
            sales += sum(q.values())
            cust += S(d, s + "_cus") / len(d[s + "_cus"])
        return spend / cust, spend / sales / 10, sales / cust * 1000

    so, nw = bill(south), bill(ne)
    al, ma = bill(["AL"]), bill(["MA"])
    all24 = [S(d, r + "_all24") / (S(d, r + "_cus24") / 12) for r in ("south", "neng")]
    say("8 bills", f"South ${so[0]:.0f}, {so[1]:.1f}c, {so[2]:.0f} kWh; NE ${nw[0]:.0f}, {nw[1]:.1f}c, {nw[2]:.0f} kWh; use {so[2]/nw[2]:.2f}x; AL ${al[0]:.0f}; MA ${ma[0]:.0f}; "
        f"all energy 2024 South ${all24[0]:.0f}, NE ${all24[1]:.0f}", "1,952, 14.9; 2,133, 28.8; 1.8; AL 2,212; MA 2,173; 2,173 and 3,529")
    # item 14, what a home buys
    d = by("q318")
    kw, bl = {}, {}
    for y in range(2008, 2026):
        if f"s_US_{y}" in d and f"c_US_{y}" in d:
            c = S(d, f"c_US_{y}") / len(d[f"c_US_{y}"])
            kw[y] = 1000 * S(d, f"s_US_{y}") / c
            if f"p_US_{y}" in d:
                p = {x[0]: x[1] for x in d[f"p_US_{y}"]}
                bl[y] = sum(p[t] * v for t, v, *_ in d[f"s_US_{y}"]) / c
    less = 0
    sts = {k.split("_")[1] for k in d if k.startswith("s_")} - {"US"}
    for s in sts:
        u = [S(d, f"s_{s}_{y}") / (S(d, f"c_{s}_{y}") / 12) for y in (2015, 2025)]
        less += u[1] < u[0]
    say("14 home use", f"{ {y: round(v) for y, v in kw.items()} }; bill 2010 ${bl.get(2010, 0):.0f}, 2025 ${bl.get(2025, 0):.0f}; less than 2015 in {less} of {len(sts)}",
        "10,491 in 2025; 11,042; 11,500; 10,816; least 2023 10,263; 1,327 and 1,808; 39 of 51")
    # item 29, January's gas bill
    d = by("q290")
    g = {}
    for s in {k[3:] for k in d if k.startswith("gv_")}:
        try:
            v = {k: d[f"{k}_{s}"][0][1] for k in ("gp", "gv", "gn", "ep", "es", "ec")}
        except KeyError:
            continue
        g[s] = (v["gp"] * v["gv"] * 1000 / v["gn"], v["ep"] * v["es"] / v["ec"], v["gn"])
    us = g.pop("US", None)
    big = sorted(s for s in g if g[s][0] > g[s][1])
    say("29 January gas", f"US {us}; areas {len(g)}; gas bigger in {len(big)} (DC in: {'DC' in big}); OH {g['OH'][:2]}; MA {g['MA'][:2]}; TX {g['TX'][:2]}",
        "184 and 175, 74 m homes; 24 states and DC; OH 201, 195; MA 402, 223; TX 144, 170")
    # item 72, years of oil
    d = by("q386")
    yl = {y: d[f"r{y}"][0][1] / d[f"p{y}"][0][1] for y in range(1977, 2022) if f"r{y}" in d and f"p{y}" in d}
    pumped = sum(d[f"p{y}"][0][1] for y in range(1978, 2022) if f"p{y}" in d)
    say("72 oil years", f"1977 {yl[1977]:.1f}; 2021 {yl[2021]:.1f}; min {min(yl.values()):.1f}; max {max(yl.values()):.1f}; years {len(yl)}; pumped 1978 to 2021 {pumped/1e6:.1f} bn, {pumped/d['r1977'][0][1]:.2f}x",
        "11.1; 10.7; 9 to 15; 111.4 bn; 3.5x")
    # item 67, earthquakes
    d = by("q343")
    say("67 quakes", str({k: len(d[k]) for k in ("ok2015", "ok2025", "te2010", "te2015", "te2022", "te2025", "teytd2025", "teytd2026", "nm2015", "nm2025")}),
        "2,764; 28; 17; 456; 255; 206; 232; 12; 301")
    # item 145, China
    d = {}
    for r in rows("q1358"):
        d[(r["entity"], r["variable"], r["ts_utc"][:4])] = float(r["value"])
    g = {k[0]: v for k, v in d.items() if k[1] == "generation_twh" and k[2] == "2024"}
    h = {k[0]: v for k, v in d.items() if k[1] == "generation_twh" and k[2] == "2014"}
    cn, uu = "eia_intl:CHN:2", "eia_intl:USA:2"
    say("145 China", f"China 2014 {h.get(cn)}, 2024 {g.get(cn)}, added {g.get(cn, 0)-h.get(cn, 0):.0f}; US 2024 {g.get(uu)}, 2014 {h.get(uu)}", "4,375; US 4,393")
    # item 140, data centres against power (the January to August sums the CSV carries)
    d = {}
    for r in rows("q1246"):
        if r["variable"] == "value_put_in_place_jan_aug":
            d[(r["entity"].replace("census_c30:", ""), r["ts_utc"][:4])] = float(r["value"]) / 1e9
    o = {y: (d[("private:data_center", y)], d[("private:electric", y)] + d[("public:power", y)]) for y in ("2019", "2025", "2026")}
    say("140 data centres", str({y: (round(v[0], 1), round(v[1], 1), round(100 * v[0] / v[1], 1)) for y, v in o.items()}), "45.2 over 102.9 = 44 cents; 11 in 2019")
    # item 34, California's batteries from 7 to 8 pm
    d = by("q96")
    for y in ("25", "26"):
        bt, gs = {x[3]: x[1] for x in d["bat" + y]}, {x[3]: x[1] for x in d["gas" + y]}
        both = [k for k in bt if k in gs]
        say("34 batteries 20" + y, f"won {sum(bt[k] > gs[k] for k in both)} of {len(both)} days; mean {sum(bt[k] for k in both)/len(both)/1000:.1f} GW, gas {sum(gs[k] for k in both)/len(both)/1000:.1f}; last {max(both)}",
            "198 of 343 (7.7, 7.2); 130 of 345 (6.3, 8.0)")
    # item 43, wind and solar farms against nuclear
    d = by("q176")
    r = {y: (S(d, f"ws_{y}") / 1e6, S(d, f"n_{y}") / 1e6) for y in range(2001, 2027) if f"ws_{y}" in d and f"n_{y}" in d}
    say("43 wind sun", f"2016 {r[2016]}, 2025 {r[2025]}, 2026 {r[2026]}, ratio {r[2026][0]/r[2026][1]:.3f}; years farms led {[y for y, v in r.items() if v[0] > v[1]]}", "655 and 596; +10%; 2025 2% less; 192 in 2016")
    # item 31, coal units closed
    d = by("q28")
    t = {}
    for x in d["off26"]:
        t[x[3]] = t.get(x[3], 0) + x[1]
    say("31 coal", f"closed 2026 by fuel {t}, sum {sum(t.values()):.0f}; on {S(d, 'on26'):.0f}; newest {max(d['off26'])[0][:7]}, {max(d['on26'])[0][:7]}", "no coal; 2.2 GW, 98% gas; 47.0 GW")
    # item 36, Texas sun and coal
    d = by("q16")
    r = {y: (S(d, f"TX_{y}_solar") / 1e6, S(d, f"TX_{y}_coal") / 1e6) for y in range(2015, 2027) if f"TX_{y}_solar" in d}
    say("36 Texas sun", f"{ {y: tuple(round(z, 1) for z in v) for y, v in r.items()} }; 2026 {100*(r[2026][0]/r[2026][1]-1):.1f}%", "64.8 against 50.2, 29%")
    # item 48, LNG against homes (million cubic feet)
    d = by("q233")
    say("48 LNG", str({y: (round(S(d, f"l{y}") / 1e6, 2), round(S(d, f"h{y}") / 1e6, 2), round(S(d, f"l{y}") / S(d, f"h{y}"), 3)) for y in ("2016", "2024", "2025", "j2026")}),
        "5.51 against 4.84, 1.14 times, the first year above; 2024 0.995; January to July 2026 1.28")
    # item 13, business growth and the household price
    d = by("q219")
    z = {}
    for s in {k[:2] for k in d} - {"US"}:
        try:
            z[s] = (S(d, s + "_c26") / S(d, s + "_c21") - 1, S(d, s + "_p26") / len(d[s + "_p26"]) / 10, S(d, s + "_p21") / len(d[s + "_p21"]) / 10)
        except KeyError:
            print("13 without", s)
    o = sorted(z, key=lambda s: -z[s][0])
    grp = {"top10": o[:10], "mid": o[10:-10], "low10": o[-10:]}
    say("13 business", str({k: (len(v), "mean of the states' rises", round(sum(100 * (z[s][1] / z[s][2] - 1) for s in v) / len(v), 1), "rise of the mean price", round(100 * (sum(z[s][1] for s in v) / sum(z[s][2] for s in v) - 1), 1), round(sum(z[s][2] for s in v) / len(v), 1)) for k, v in grp.items()})
        + f"; VA {100*z['VA'][0]:.0f}%, price {100*(z['VA'][1]/z['VA'][2]-1):.0f}%", "29, 30, 49; 18.5 against 11.8; VA 54 and 42")
    # item 103, Lake Mead
    r = rows("q1021")
    v = sorted((x["ts_utc"][:10], float(x["value"]), x["role"], x["entity"]) for x in r)
    last = v[-1]
    print("103 Mead newest", last, "| rows", len(v), "| roles", sorted({x[2] for x in v})[:8])
    m = [x for x in v if x[3].endswith(":921") and "feet" in x[2]]
    print("103 same day lower:", [(a, b) for a, b, *_ in m if b < max(m)[1]], "newest same day", max(m)[:2])


if __name__ == "__main__":
    main()
