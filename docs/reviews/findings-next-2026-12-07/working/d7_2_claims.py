"""D7, item 2: the claim arithmetic of the weekly hunt's 137 rows of 5 December 2026, re-done.

The run file's rows do not carry their yearly values (no 'years', no 'values' key: d7_a_keys.out). So two things are done:

Part A, all 96 rows with a claim, from the file's own fields only: the change is last minus first, the direction is
its sign, each test's pass or fail agrees with the numbers its own words print, 'passed' is all five, the reason names
the failing tests. A rounded number that cannot decide a test (a printed 0.0, a printed 50.0 percent) is counted apart.

Part B, the rows whose yearly values are on hand, in full: first, last, change, the typical move (1.4826 times the
median absolute change between neighbouring full years), the strength, the five tests, the straight-line trend p and
the step-or-trend flag, each with my own code written from the method note and the text of hunt.test_claim, and set
against the file. The yearly values come from (i) the two drafts' own CSVs in runs/hunt/2026-12-05/ and (ii) the series
I recomputed from the warehouse tables (d7_3a_series.csv, d7_3d_series.csv; each equals the file's first and last to
1e-9: d7_3a_stress.out, d7_3d_six.out).

Nothing of the engine is imported. The constants below (each pattern's floor of observations and printed decimals, the
90 percent rule, the floor of one typical move) are copied from warehouse/analysis/findings/hunt.py as text.
"""
import csv
import io
import json
import math
import re

from scipy.special import betainc

HUNTDIR = "C:/Users/Shared/Documents/erw/runs/hunt/2026-12-05/"
HERE = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
THIS = 2026
FULL_SHARE, FLOOR = 0.90, 1.0
#            pattern: (floor of observations, printed decimals)
P = {"spikes_against_median": (30000, 1), "spikes_against_median_grids": (8000, 1), "hours_above_1000": (8000, 1), "gas_sets_price": (8000, 1),
     "negative_prices": (8000, 2), "peak_hour_evening": (330, 1), "peak_hour_midday": (330, 1), "solar_capture_rate": (8000, 1), "evening_ramp": (8000, 0),
     "battery_evening_discharge": (8000, 1), "implied_heat_rate": (200, 2), "negative_hours_zones": (8000, 2), "da_rt_spread": (1000, 2), "scarcity_hours": (8000, 1),
     "curtailment_share": (8000, 2), "stress_day_imports": (330, 1), "demand_growth_weather_adjusted": (8000, 1), "peak_hour_carbon": (8000, 1),
     "wind_night_share": (330, 1), "record_days": (330, 0)}
NAMES = ["holds in more than one year", "survives a change of window", "sample large enough", "half the change remains without the first year",
         "at least one typical yearly move"]
d = json.load(io.open(HUNTDIR + "hunt.json", encoding="utf-8"))
rows = d["results"]
by_key = {r["key"]: r for r in rows}
print("rows", len(rows), "| with a claim", sum(1 for r in rows if "passed" in r), "| rows carrying 'years' or 'values':", sum(1 for r in rows if "years" in r or "values" in r))


def sgn(x):
    return (x > 0) - (x < 0)


def f(x, nd):
    return f"{x:,.0f}" if nd == 0 else f"{x:,.{nd}f}"


def numf(s):
    return float(s.replace(",", ""))


# ---------------------------------------------------------------------------------------------------------------------
# Part A
# ---------------------------------------------------------------------------------------------------------------------
print("\nPART A. The 96 claims against their own printed numbers")
faults, undecided = [], []
checks = 0
for r in rows:
    if "passed" not in r:
        continue
    k = r["key"]
    floor, nd = P[r["pattern"]]
    s = sgn(r["change"])
    bad = []
    if abs(r["change"] - (r["last"] - r["first"])) > 1e-9:
        bad.append(f"change {r['change']} is not last minus first {r['last'] - r['first']}")
    if r["direction"] != ("up" if s > 0 else "down"):
        bad.append("direction against the change's sign")
    t = r["tests"]
    if [x["name"] for x in t] != NAMES:
        bad.append("the five tests' names or order")
    n_full = r["years_after"] + 1
    # test 1
    m = re.fullmatch(r"(\d+) of the (\d+) full years after (\d{4}) lie (above|below) \d{4}'s value", t[0]["words"])
    if not m:
        bad.append("test 1 words unread: " + t[0]["words"])
    else:
        h, a = int(m.group(1)), int(m.group(2))
        if (h, a, m.group(3)) != (r["years_held"], r["years_after"], r["first_year"]) or (m.group(4) == "above") != (s > 0):
            bad.append("test 1 words against years_held, years_after, first_year or direction")
        if t[0]["passed"] != (h >= 2):
            bad.append(f"test 1 passed {t[0]['passed']} with {h} years")
    # test 2
    m = re.fullmatch(r"from (\d{4}) to (\d{4}) the change is (-?[\d,.]+), from (\d{4}) to (\d{4}) it is (-?[\d,.]+)", t[1]["words"])
    m2 = re.fullmatch(r"only (\d+) full years are held; four are needed to move the window", t[1]["words"])
    if m:
        x, y = numf(m.group(3)), numf(m.group(6))
        if n_full < 4 or m.group(2) != r["last_year"] or m.group(4) != r["first_year"]:
            bad.append("test 2 words against the years")
        if x == 0 or y == 0:
            undecided.append((k, "test 2", t[1]["words"], t[1]["passed"]))
        elif t[1]["passed"] != (sgn(x) == s and sgn(y) == s):
            bad.append(f"test 2 passed {t[1]['passed']} with changes {x} and {y}, direction {r['direction']}")
    elif m2:
        if int(m2.group(1)) != n_full or n_full >= 4 or t[1]["passed"]:
            bad.append("test 2 'only N full years' against years_after or passed")
    else:
        bad.append("test 2 words unread: " + t[1]["words"])
    # test 3
    m = re.fullmatch(r"(\d{4}) holds ([\d,]+) and (\d{4}) holds ([\d,]+) observations; the floor is ([\d,]+)", t[2]["words"])
    if not m:
        bad.append("test 3 words unread: " + t[2]["words"])
    else:
        n0, n1, fl = numf(m.group(2)), numf(m.group(4)), numf(m.group(5))
        if fl != floor:
            bad.append(f"test 3 floor {fl} against the pattern's {floor}")
        if t[2]["passed"] != (min(n0, n1) >= fl):
            bad.append(f"test 3 passed {t[2]['passed']} with {n0}, {n1}, floor {fl}")
    # test 4
    m = re.fullmatch(r"from (\d{4}) to (\d{4}) the change is (-?[\d,.]+), (-?[\d,.]+) percent of the change from (\d{4})", t[3]["words"])
    m2 = re.fullmatch(r"only (\d+) full years are held; three are needed to leave the first out", t[3]["words"])
    if m:
        pc = numf(m.group(4))
        if n_full < 3:
            bad.append("test 4 has a percent with under three full years")
        if abs(pc - 50.0) < 0.05 + 1e-12:
            undecided.append((k, "test 4", t[3]["words"], t[3]["passed"]))
        elif t[3]["passed"] != (pc >= 50.0):
            bad.append(f"test 4 passed {t[3]['passed']} with {pc} percent")
        # the two tests print the same change from the second year
        m1 = re.fullmatch(r"from (\d{4}) to (\d{4}) the change is (-?[\d,.]+), .*", t[1]["words"])
        if m1 and m1.group(3) != m.group(3):
            bad.append("tests 2 and 4 print two different changes from the second year")
    elif m2:
        if int(m2.group(1)) != n_full or n_full >= 3 or t[3]["passed"]:
            bad.append("test 4 'only N full years' against years_after or passed")
    else:
        bad.append("test 4 words unread: " + t[3]["words"])
    # test 5
    m = re.fullmatch(r"the change is ([\d,.]+) typical yearly moves \((-?[\d,.]+) .* a year, the median move between full years\); the floor is 1", t[4]["words"])
    if not m:
        bad.append("test 5 words unread: " + t[4]["words"])
    else:
        st, mv = numf(m.group(1)), numf(m.group(2))
        if f(r["strength"], 2) != m.group(1):
            bad.append(f"test 5 prints {m.group(1)}, the strength is {r['strength']}")
        if t[4]["passed"] != (r["strength"] >= FLOOR):
            bad.append(f"test 5 passed {t[4]['passed']} with strength {r['strength']}")
        if r["strength"] > 0:
            implied = abs(r["change"]) / r["strength"]
            tol = 0.5 * 10 ** (-nd) + implied * (0.00005 / r["strength"]) + 1e-9
            if abs(implied - mv) > tol:
                bad.append(f"test 5 typical move printed {mv}, change over strength gives {implied:.6g}")
    if r["passed"] != all(x["passed"] for x in t):
        bad.append("passed is not all five tests")
    if not r["passed"]:
        want = "failed: " + "; ".join(x["name"] for x in t if not x["passed"])
        if r["reason"] != want:
            bad.append("the reason does not name the failing tests")
    if (r.get("p_trend") is None) != (n_full < 3) or (r.get("shape") is None) != (n_full < 4):
        bad.append("p_trend or shape held against the count of full years")
    checks += 1
    if bad:
        faults.append((k, bad))
print(f"claims checked {checks}; consistent on every check {checks - len(faults)}; with a fault {len(faults)}")
for k, bad in faults:
    print("  FAULT", k, bad)
print(f"tests the rounded words cannot decide (counted apart, not faults): {len(undecided)}")
for u in undecided:
    print("   ", u)

# ---------------------------------------------------------------------------------------------------------------------
# Part B: my own claim arithmetic
# ---------------------------------------------------------------------------------------------------------------------


def median(v):
    s = sorted(v)
    n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2


def trend_p(x, y):
    """Ordinary least squares of y on x; the two-sided p of the slope, Student's t on n - 2 degrees of freedom."""
    n = len(x)
    if n < 3:
        return None
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    b1 = sxy / sxx
    sse = sum((b - my - b1 * (a - mx)) ** 2 for a, b in zip(x, y))
    df = n - 2
    if sse <= 0:
        return 0.0
    tt = b1 / math.sqrt(sse / df / sxx)
    return float(betainc(df / 2.0, 0.5, df / (df + tt * tt)))


def shape(x, y):
    """One step (two levels, at least two years each side, the break that fits best) against a line, by BIC (3 against 2 parameters)."""
    n = len(y)
    if n < 4:
        return None
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    b1 = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sxx
    sse_line = sum((b - my - b1 * (a - mx)) ** 2 for a, b in zip(x, y))
    best = None
    for k in range(2, n - 1):
        m0, m1 = sum(y[:k]) / k, sum(y[k:]) / (n - k)
        s = sum((v - m0) ** 2 for v in y[:k]) + sum((v - m1) ** 2 for v in y[k:])
        if best is None or s < best[0]:
            best = (s, k, m0, m1)
    s, k, m0, m1 = best
    bic = lambda sse, p: n * math.log(max(sse, 1e-12) / n) + p * math.log(n)  # noqa: E731
    bs, bl = bic(s, 3), bic(sse_line, 2)
    return {"step_better": bs < bl, "break_year": str(x[k]), "before": m0, "after": m1, "bic_step": round(bs, 4), "bic_line": round(bl, 4)}


def claim(series, pattern):
    """series: {year (int): (value, n)}. The claim and its tests, or None."""
    floor, nd = P[pattern]
    most = max(n for _, n in series.values())
    full = [y for y in sorted(series) if y < THIS and series[y][1] >= FULL_SHARE * most]
    if len(full) < 2:
        return None, full
    v = [series[y][0] for y in full]
    change = v[-1] - v[0]
    if change == 0:
        return None, full
    s = sgn(change)
    held = sum(1 for a in v[1:] if sgn(a - v[0]) == s)
    t1 = held >= 2
    t2 = len(full) >= 4 and sgn(v[-1] - v[1]) == s and sgn(v[-2] - v[0]) == s
    t3 = min(series[full[0]][1], series[full[-1]][1]) >= floor
    moves = [abs(b - a) for a, b in zip(v, v[1:])]
    typical = 1.4826 * median(moves)
    strength = round(abs(change) / typical, 4) if typical > 0 else 0.0
    remains = (v[-1] - v[1]) / change if len(full) >= 3 else None
    t4 = remains is not None and remains >= 0.5
    t5 = strength >= FLOOR
    x = [float(y) for y in full]
    return {"first_year": str(full[0]), "last_year": str(full[-1]), "first": v[0], "last": v[-1], "change": change, "direction": "up" if s > 0 else "down",
            "years_held": held, "years_after": len(full) - 1, "tests": [t1, t2, t3, t4, t5], "passed": all([t1, t2, t3, t4, t5]), "typical": typical, "strength": strength,
            "remains": remains, "p_trend": trend_p(x, v), "shape": shape([int(a) for a in x], v), "from_second": v[-1] - v[1] if len(full) >= 2 else None,
            "to_before_last": v[-2] - v[0], "n0": series[full[0]][1], "n1": series[full[-1]][1]}, full


def close(a, b, tol=1e-9):
    if a is None or b is None:
        return a is None and b is None
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


def compare(key, series, source):
    """Returns (same on everything, the list of differences)."""
    pattern = key.split("|", 1)[0]
    r = by_key[key]
    c, full = claim(series, pattern)
    diffs = []
    if c is None:
        if "passed" in r:
            diffs.append(("claim", "the file has a claim", "mine: no claim"))
        return c, full, diffs
    if "passed" not in r:
        diffs.append(("claim", "the file: " + str(r.get("reason")), "mine: a claim"))
        return c, full, diffs
    for kx in ("first_year", "last_year", "direction", "years_held", "years_after", "passed"):
        if c[kx] != r[kx]:
            diffs.append((kx, r[kx], c[kx]))
    for kx in ("first", "last", "change"):
        if not close(c[kx], r[kx]):
            diffs.append((kx, r[kx], c[kx]))
    if c["strength"] != r["strength"]:
        diffs.append(("strength", r["strength"], c["strength"]))
    for i, x in enumerate(r["tests"]):
        if x["passed"] != c["tests"][i]:
            diffs.append((f"test {i + 1} ({x['name']})", x["passed"], c["tests"][i]))
    if not close(c["p_trend"], r.get("p_trend"), 1e-8):
        diffs.append(("p_trend", r.get("p_trend"), c["p_trend"]))
    sh, mine = r.get("shape"), c["shape"]
    if (sh is None) != (mine is None):
        diffs.append(("shape", sh, mine))
    elif sh is not None:
        for kx in ("step_better", "break_year", "bic_step", "bic_line"):
            if sh[kx] != mine[kx]:
                diffs.append(("shape." + kx, sh[kx], mine[kx]))
        for kx in ("before", "after"):
            if not close(sh[kx], mine[kx]):
                diffs.append(("shape." + kx, sh[kx], mine[kx]))
    # the numbers the tests' words print, at the pattern's decimals
    floor, nd = P[pattern]
    t = r["tests"]
    if len(full) >= 4:
        want = f"from {full[1]} to {full[-1]} the change is {f(c['from_second'], nd)}, from {full[0]} to {full[-2]} it is {f(c['to_before_last'], nd)}"
        if t[1]["words"] != want:
            diffs.append(("test 2 words", t[1]["words"], want))
    if len(full) >= 3:
        want = f"from {full[1]} to {full[-1]} the change is {f(c['from_second'], nd)}, {f(c['remains'] * 100, 1)} percent of the change from {full[0]}"
        if t[3]["words"] != want:
            diffs.append(("test 4 words", t[3]["words"], want))
    want = f"{full[0]} holds {f(c['n0'], 0)} and {full[-1]} holds {f(c['n1'], 0)} observations; the floor is {f(floor, 0)}"
    if t[2]["words"] != want:
        diffs.append(("test 3 words", t[2]["words"], want))
    m = re.match(r"the change is ([\d,.]+) typical yearly moves \((-?[\d,.]+) ", t[4]["words"])
    if (m.group(1), m.group(2)) != (f(c["strength"], 2), f(c["typical"], nd)):
        diffs.append(("test 5 words", (m.group(1), m.group(2)), (f(c["strength"], 2), f(c["typical"], nd))))
    return c, full, diffs


def read_series(path):
    out = {}
    with io.open(path, encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            out.setdefault((row["pattern"], row["region"]), {})[int(row["year"])] = (float(row["value"]), float(row["n"]))
    return out


print("\nPART B. The claims with yearly values on hand, recomputed in full")
print("\nB1. The two drafts, from their own CSVs (runs/hunt/2026-12-05/<id>.csv: year, value, n_observations; the full_year flag is recomputed, not read)")
done = {}
for did, key in (("scan-hunt-b0e45172c6b7", "stress_day_imports|caiso"), ("scan-hunt-cff83bb684c8", "stress_day_imports|ercot")):
    with io.open(HUNTDIR + did + ".csv", encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    body = [ln for i, ln in enumerate(lines) if i >= 4 and ln]
    rd = list(csv.DictReader(body))
    series = {int(x["year"]): (float(x["value"]), float(x["n_observations"])) for x in rd}
    flags = {int(x["year"]): x["full_year"] for x in rd}
    c, full, diffs = compare(key, series, "draft csv")
    flag_ok = all((flags[y] == "1") == (y in full) for y in flags)
    print(f"\n  {key} ({did}.csv): full years {full}; the file's full_year flags agree with my rule: {flag_ok}")
    print(f"    first {c['first']!r} ({c['first_year']}), last {c['last']!r} ({c['last_year']}), change {c['change']!r}, direction {c['direction']}")
    print(f"    absolute changes between neighbouring full years: {[round(abs(b - a), 6) for a, b in zip([series[y][0] for y in full], [series[y][0] for y in full][1:])]}")
    print(f"    typical move {c['typical']!r}; strength {c['strength']}; years on its side {c['years_held']} of {c['years_after']}; "
          f"change from the second year {c['from_second']!r} ({c['remains'] * 100:.4f} percent); to the year before the last {c['to_before_last']!r}")
    print(f"    tests 1 to 5: {c['tests']}; passed {c['passed']}; p_trend {c['p_trend']!r}; shape {c['shape']}")
    print(f"    against hunt.json's row: {'the same on every field' if not diffs else diffs}")
    card = json.load(io.open(HUNTDIR + did + ".json", encoding="utf-8"))
    nm = card["numbers"]
    cd = []
    for a, b in (("first", c["first"]), ("last", c["last"]), ("change", c["change"]), ("typical_move", c["typical"]), ("strength", c["strength"]),
                 ("n_first", c["n0"]), ("n_last", c["n1"]), ("years_held", c["years_held"]), ("years_after", c["years_after"]), ("full_years", len(full))):
        if not close(float(nm[a]), float(b)):
            cd.append((a, nm[a], b))
    if [str(y) for y in full] != card["chart"]["x"] or any(abs(a - round(series[y][0], 6)) > 1e-9 for a, y in zip(card["chart"]["series"][0]["values"], full)):
        cd.append(("chart", card["chart"]["x"], full))
    st = card["statistics"]
    if not close(st["round"]["p_trend"], c["p_trend"], 1e-8) or st["shape"]["step_better"] != c["shape"]["step_better"] or st["shape"]["break_year"] != c["shape"]["break_year"]:
        cd.append(("statistics", st, c["shape"]))
    print(f"    against the card's numbers, chart and statistics ({did}.json): {'the same' if not cd else cd}")
    done[key] = not diffs

print("\nB2. The series recomputed from the tables (d7_3a_series.csv, d7_3d_series.csv)")
mine = {}
mine.update(read_series(HERE + "d7_3a_series.csv"))
mine.update(read_series(HERE + "d7_3d_series.csv"))
same = differ = noclaim_same = 0
listed = []
print("key | full years | file: passed, strength, p_trend, step | mine: passed, strength, p_trend, step | tests 1 to 5 mine | result")
for (pattern, region), series in sorted(mine.items()):
    key = f"{pattern}|{region}"
    if key not in by_key:
        print(key, "| not a key of the file")
        continue
    r = by_key[key]
    c, full, diffs = compare(key, series, "tables")
    if c is None and "passed" not in r:
        v = [series[y][0] for y in full]
        why = "fewer than two full years" if len(full) < 2 else f"no change: {full[0]} {v[0]!r}, {full[-1]} {v[-1]!r}"
        print(f"{key} | {len(full)} | no claim ({r['reason']}) | no claim ({why}) | | the same")
        noclaim_same += 1
        continue
    if diffs:
        differ += 1
        listed.append((key, diffs))
    else:
        same += 1
    fs = r.get("shape")
    print(f"{key} | {len(full)} | {r.get('passed')}, {r.get('strength')}, {r.get('p_trend')}, {fs['step_better'] if fs else None} | "
          f"{c['passed']}, {c['strength']}, {c['p_trend']}, {c['shape']['step_better'] if c['shape'] else None} | "
          f"{''.join('P' if x else 'F' for x in c['tests'])} | {'the same on every field' if not diffs else 'DIFFERS'}")
print(f"\nclaims recomputed in full from yearly values: {same + differ}; the same as the file on every field: {same}; differing: {differ}; "
      f"rows the file calls no claim and mine also: {noclaim_same}")
for key, diffs in listed:
    print("  DIFFERS", key)
    for name, theirs, ours in diffs:
        print(f"     {name}: file {theirs!r} | mine {ours!r}")
tested = sum(1 for r in rows if "passed" in r)
print(f"of the file's {tested} claims, yearly values were on hand for {same + differ}; for the other {tested - same - differ} only Part A's check was possible")
have = {f"{p}|{rg}" for (p, rg) in mine}
print("passing claims recomputed in full:", sum(1 for r in rows if r.get("passed") and r["key"] in have), "of", sum(1 for r in rows if r.get("passed")))
print("by pattern, recomputed in full:", {p: sum(1 for kk in have if kk.split('|')[0] == p and 'passed' in by_key.get(kk, {})) for p in sorted({kk.split('|')[0] for kk in have})})
