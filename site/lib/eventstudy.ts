// Session 47: the event study estimator, the TypeScript twin of warehouse/derived/event_study.py (docs/methods/
// event_study.md). The /events pages compute their "What the estimates say" block with it from event_window_daily at
// build time; scripts/check-values.mjs recomputes every number shown with it from Supabase; scripts/test-eventstudy.mjs
// holds it equal to the Python table and to a synthetic panel with a known effect. No imports: Node runs this file as it is.
//
// y_d = a + sum_k b_k 1[d = event day k] + day-of-week effects + year effects (sum to zero over the baseline years; the
// event year takes none) + e_d. A day's effect is its value less the baseline-only fit's counterfactual, with standard
// error sqrt(s2 + x'Vx) (V the HC1 covariance of the baseline fit); the pooled effect is one window indicator, HC1.

export const SPEC = "dow_year_mean_v1";
export const SPEC_T = "dow_year_temp_v1";  // session 49: plus the grid's degree days at 65 F and their squares
export const Z = 1.959963984540054;
export const WINDOWS: Record<string, [string, string]> = {
  uri_2021: ["2021-02-07", "2021-02-24"],
  covid_2020: ["2020-03-01", "2020-05-31"],
  caiso_heat_2020: ["2020-08-10", "2020-08-24"],
  elliott_2022: ["2022-12-19", "2022-12-29"],
  ercot_heat_2023: ["2023-08-01", "2023-09-10"],
  caiso_heat_2022: ["2022-08-31", "2022-09-09"],  // session 58
  cold_2025: ["2025-01-17", "2025-01-26"],  // session 64
  east_heat_2025: ["2025-06-20", "2025-06-28"],  // session 64
  cold_2026: ["2026-01-23", "2026-02-02"],  // session 308
};

// session 49: each weather station's grid (warehouse/connectors/noaa_isd.py STATIONS), and each estimated entity's grid
export const STATION_BA: Record<string, string> = {
  "noaa:DFW": "erco", "noaa:IAH": "erco", "noaa:SAC": "ciso", "noaa:LAX": "ciso", "noaa:PHL": "pjm", "noaa:ORD": "pjm",
  "noaa:MSP": "miso", "noaa:JFK": "nyis", "noaa:BOS": "isne", "noaa:OKC": "swpp",
};
export const ENTITY_BA = (entity: string): string => (entity === "ercot:HB_HUBAVG" ? "erco" : entity.replace(/^eia930:/, "").toLowerCase());

export type Est = { estimate: number; se: number; lo: number; hi: number };
export type DayEst = Est & { day: string; counterfactual: number };
export type Study = { days: DayEst[]; pooled: Est; counterfactualMean: number; n: number; nBase: number };

const dow = (d: string) => (new Date(`${d}T12:00:00Z`).getUTCDay() + 6) % 7; // Monday 0 ... Sunday 6

function design(dates: string[], event: boolean[], yearsBase: number[], pooled: boolean, Z?: number[][], trend = false): { X: number[][]; names: string[] } {
  const evYear = Number(dates[event.indexOf(true)].slice(0, 4));
  const names = ["intercept", ...(pooled ? ["pooled"] : []), ...[1, 2, 3, 4, 5, 6].map((k) => `dow${k}`),
    ...(trend ? ["trend"] : yearsBase.length >= 2 ? yearsBase.slice(0, -1).map((y) => `year${y}`) : []),
    ...(Z && Z.length ? Z[0].map((_, j) => `z${j}`) : [])];
  const last = yearsBase.at(-1);
  const X = dates.map((d, i) => {
    const yr = Number(d.slice(0, 4)), w = dow(d);
    const r = [1];
    if (pooled) r.push(event[i] ? 1 : 0);
    for (let k = 1; k <= 6; k++) r.push(w === k ? 1 : 0);
    if (trend) r.push(yr - evYear);
    else if (yearsBase.length >= 2) for (const y of yearsBase.slice(0, -1)) r.push(event[i] ? 0 : (yr === y ? 1 : 0) - (yr === last ? 1 : 0));
    if (Z) r.push(...Z[i]);
    return r;
  });
  return { X, names };
}

/** The columns kept, as Python's drop_empty: not all zero, and (session 49) not a linear combination of the columns kept
 * before them (greedy Gram-Schmidt in column order, relative tolerance 1e-9). */
function dropEmpty(X: number[][], names: string[]): { X: number[][]; names: string[]; keep: number[] } {
  const keep: number[] = [], basis: number[][] = [];
  const dot = (a: number[], b: number[]) => a.reduce((s, v, i) => s + v * b[i], 0);
  for (let j = 0; j < names.length; j++) {
    const v = X.map((r) => r[j]);
    const norm = Math.sqrt(dot(v, v));
    if (norm === 0) continue;
    let r = v.slice();
    for (const q of basis) { const c = dot(q, r); r = r.map((x, i) => x - c * q[i]); }
    const rn = Math.sqrt(dot(r, r));
    if (rn > 1e-9 * norm) { keep.push(j); basis.push(r.map((x) => x / rn)); }
  }
  return { X: X.map((r) => keep.map((j) => r[j])), names: keep.map((j) => names[j]), keep };
}

/** The inverse of a symmetric positive definite matrix (Gauss-Jordan with partial pivoting). */
function inv(A: number[][]): number[][] {
  const n = A.length;
  const M = A.map((r, i) => [...r, ...Array.from({ length: n }, (_, j) => (i === j ? 1 : 0))]);
  for (let c = 0; c < n; c++) {
    let p = c;
    for (let r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r;
    [M[c], M[p]] = [M[p], M[c]];
    const d = M[c][c];
    if (Math.abs(d) < 1e-12) throw new Error("singular design");
    for (let j = 0; j < 2 * n; j++) M[c][j] /= d;
    for (let r = 0; r < n; r++) {
      if (r === c) continue;
      const f = M[r][c];
      if (f !== 0) for (let j = 0; j < 2 * n; j++) M[r][j] -= f * M[c][j];
    }
  }
  return M.map((r) => r.slice(n));
}

function olsHc1(X: number[][], y: number[]): { b: number[]; V: number[][]; s2: number } {
  const n = X.length, k = X[0].length;
  const xtx = Array.from({ length: k }, (_, i) => Array.from({ length: k }, (_, j) => X.reduce((a, r) => a + r[i] * r[j], 0)));
  const xi = inv(xtx);
  const xty = Array.from({ length: k }, (_, i) => X.reduce((a, r, t) => a + r[i] * y[t], 0));
  const b = xi.map((r) => r.reduce((a, v, j) => a + v * xty[j], 0));
  const e = X.map((r, t) => y[t] - r.reduce((a, v, j) => a + v * b[j], 0));
  const meat = Array.from({ length: k }, (_, i) => Array.from({ length: k }, (_, j) => X.reduce((a, r, t) => a + r[i] * r[j] * e[t] * e[t], 0)));
  const mul = (P: number[][], Q: number[][]) => P.map((r) => Q[0].map((_, j) => r.reduce((a, v, m) => a + v * Q[m][j], 0)));
  const V = mul(mul(xi, meat), xi).map((r) => r.map((v) => (v * n) / (n - k)));
  const s2 = e.reduce((a, v) => a + v * v, 0) / (n - k);
  return { b, V, s2 };
}

const est = (estimate: number, se: number): Est => ({ estimate, se, lo: estimate - Z * se, hi: estimate + Z * se });

/** Per-day and pooled effects of one series: dates are local days (YYYY-MM-DD), event marks the window days. */
export function estimate(dates: string[], y: number[], event: boolean[], Z?: number[][], trend = false): Study {
  const yearsBase = [...new Set(dates.filter((_, i) => !event[i]).map((d) => Number(d.slice(0, 4))))].sort((a, b) => a - b);
  const all = design(dates, event, yearsBase, false, Z, trend);
  const base = dropEmpty(all.X.filter((_, i) => !event[i]), all.names);
  const { b, V, s2 } = olsHc1(base.X, y.filter((_, i) => !event[i]));
  const days: DayEst[] = [];
  all.X.forEach((r, i) => {
    if (!event[i]) return;
    const x = base.keep.map((j) => r[j]);
    const cf = x.reduce((a, v, j) => a + v * b[j], 0);
    const q = x.reduce((a, v, j) => a + v * V[j].reduce((s, w, m) => s + w * x[m], 0), 0);
    days.push({ day: dates[i], counterfactual: cf, ...est(y[i] - cf, Math.sqrt(s2 + q)) });
  });
  const p = design(dates, event, yearsBase, true, Z, trend);
  const pd = dropEmpty(p.X, p.names);
  const fit = olsHc1(pd.X, y);
  const j = pd.names.indexOf("pooled");
  return {
    days, pooled: est(fit.b[j], Math.sqrt(fit.V[j][j])),
    counterfactualMean: days.reduce((a, d) => a + d.counterfactual, 0) / days.length, n: y.length, nBase: event.filter((e) => !e).length,
  };
}

/** A study from event_window_daily rows of one event, entity and variable (daily rows only). Session 49: with weather
 * (the grid's daily heating and cooling degree days, the mean over its stations, by local day), the temperature-controlled
 * study: the days with weather only, and hdd, hdd squared, cdd, cdd squared as columns. */
export function studyOf(event: string, rows: { ts_utc: string; value: number; freq?: string | null }[],
  weather?: Map<string, { hdd: number; cdd: number }>): Study {
  const [s, e] = WINDOWS[event];
  let r = rows.filter((x) => !x.freq || x.freq === "P1D").map((x) => ({ d: x.ts_utc.slice(0, 10), v: Number(x.value) })).sort((a, b) => (a.d < b.d ? -1 : 1));
  if (weather) r = r.filter((x) => weather.has(x.d));
  const Z = weather ? r.map((x) => { const w = weather.get(x.d)!; return [w.hdd, w.hdd * w.hdd, w.cdd, w.cdd * w.cdd]; }) : undefined;
  return estimate(r.map((x) => x.d), r.map((x) => x.v), r.map((x) => x.d >= s && x.d <= e), Z);
}

/** Decided by chain 795 on 29 November 2026 (docs/reviews/rulings-decided-2026-11-29.md; the events audit's finding 2,
 *  docs/reviews/events-model-audit-2026-11-26.md): the event days whose degree days lie outside every baseline day's, in
 *  the days the temperature-controlled study fits (a value and weather both held). Colder: more heating degree days than
 *  any baseline day. Hotter: more cooling degree days than any. Where there is one, the page gives no weather share. */
export type Outside = { colder: string[]; hotter: string[]; days: number; hdd: [number, number]; cdd: [number, number] };
export function outsideBaseline(event: string, rows: { ts_utc: string; value: number; freq?: string | null }[], weather: Map<string, { hdd: number; cdd: number }>): Outside {
  const [s, e] = WINDOWS[event];
  const ds = rows.filter((x) => !x.freq || x.freq === "P1D").map((x) => x.ts_utc.slice(0, 10)).filter((d) => weather.has(d)).sort();
  const ev = ds.filter((d) => d >= s && d <= e), base = ds.filter((d) => d < s || d > e);
  const top = (xs: string[], k: "hdd" | "cdd") => Math.max(...xs.map((d) => weather.get(d)![k]));
  const hb = top(base, "hdd"), cb = top(base, "cdd");
  return { colder: ev.filter((d) => weather.get(d)!.hdd > hb), hotter: ev.filter((d) => weather.get(d)!.cdd > cb), days: ev.length, hdd: [top(ev, "hdd"), hb], cdd: [top(ev, "cdd"), cb] };
}

/** Session 49: the grid's daily degree days from event_window_daily's station rows (hdd_65f, cdd_65f of the stations
 * whose ba is the grid's), the mean over its stations, as event_study.py's weather_of. */
export function gridWeather(rows: { ts_utc: string; value: number; variable: string; entity: string }[]): Map<string, { hdd: number; cdd: number }> {
  const acc = new Map<string, { h: number[]; c: number[] }>();
  for (const r of rows) {
    const d = r.ts_utc.slice(0, 10);
    const a = acc.get(d) ?? { h: [], c: [] };
    if (r.variable === "hdd_65f") a.h.push(Number(r.value));
    if (r.variable === "cdd_65f") a.c.push(Number(r.value));
    acc.set(d, a);
  }
  const mean = (x: number[]) => x.reduce((p, q) => p + q, 0) / x.length;
  const out = new Map<string, { hdd: number; cdd: number }>();
  for (const [d, a] of acc) if (a.h.length && a.c.length) out.set(d, { hdd: mean(a.h), cdd: mean(a.c) });
  return out;
}

/** Entry 122 of the rulings, decided by chain 795 on 29 November 2026 (docs/reviews/rulings-decided-2026-11-29.md): the
 *  15-minute intervals of 15 to 19 February 2021 (UTC days) in which HB_HUBAVG's real-time price stood at or above USD 8,900
 *  per MWh, counted in ercot_all_hub_prices_history (spp_rtm), which the site's database does not hold;
 *  tests/test_c795_uri_cap.py counts them again in that table where it is on the machine. The cap (USD 9,000 per MWh) and
 *  EIA's approximate 77 hours at or near it are EIA's, Today in Energy, 7 May 2021 (the page links it). */
export const URI_NEAR_CAP = { threshold: 8900, intervals: 345, hours: 86.25, byDay: { "2021-02-15": 15, "2021-02-16": 80, "2021-02-17": 94, "2021-02-18": 96, "2021-02-19": 60 } as Record<string, number>, cap: 9000, eiaHours: 77, eiaUrl: "https://www.eia.gov/todayinenergy/detail.php?id=47876" };
