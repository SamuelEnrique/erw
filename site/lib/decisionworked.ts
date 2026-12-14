// Energy Research Warehouse (ERW) site, chain 820, session 15003 (part B): the three worked decision records of
// /internal/decisions, made from real rows with no figure typed by hand.
//
//   1. a 100 MW, 2-hour battery at two Texas hubs, after tax: the revenues and the CO2 each moves come from
//      site/data/decisions/worked.json (warehouse/derived/decision_records.py, the battery model run at each hub); the
//      after-tax figures from the battery tab's own model (lib/battery/aftertax.ts), at stated tax inputs, the same for
//      both hubs;
//   2. a 300 MW flat load in Texas against the same load in California: the cost of power from the datacenter page's
//      model (lib/datacenter.ts, imported unchanged: monthsOf, lastTwelve, span) over each grid's main region, bought in
//      real time; the CO2 from the balancing authority's hourly average rate over the same months (worked.json); the wait
//      as data/datacenter/how_soon.json holds it;
//   3. a 50 MW load in California run only in hours of curtailment against the same energy taken flat (worked.json).
//
// The year files of the datacenter model are imported by name here, so they travel with this route's server bundle
// (next.config.ts, which lists data/datacenter for /cost-of-power alone, is frozen until 20 December 2026). The years
// named are those of the last twelve complete months on 10 December 2026; when a newer year file exists, record 2 still
// reads the last twelve complete months held in these files and says which months they are.
import "server-only";
import worked from "@/data/decisions/worked.json";
import workedMarginal from "@/data/decisions/worked_marginal.json";
import howSoon from "@/data/datacenter/how_soon.json";
import ercot2025 from "@/data/datacenter/ercot_2025.json";
import ercot2026 from "@/data/datacenter/ercot_2026.json";
import caiso2025 from "@/data/datacenter/caiso_2025.json";
import caiso2026 from "@/data/datacenter/caiso_2026.json";
import { INDEX } from "@/lib/datacenterdata";
import { lastTwelve, monthsOf, span, type YearFile } from "@/lib/datacenter";
import { afterTax, FEDERAL_RATE, type TaxInputs } from "@/lib/battery/aftertax";
import { defaultsOf } from "@/lib/battery/finance";
import { COSTS } from "@/lib/batterystack";
import type { DecisionRecord, Option } from "@/lib/decisionrecord";
import { tableReads } from "@/lib/decisiontables";

type Facts = { publishers: string; license: string; status: string; retrieved: string };
type BatteryOption = { hub: string; months: string[]; days: number[]; revenue_usd_per_mw_year: number; days_carbon: number; days_out_list: string[]; t_avoided_per_mw: number; t_avoided_counting_left_per_mw?: number; mwh_left_per_mw?: number };
type FlexOption = { label: string; mw: number; hours: number; cost_usd: number; t_co2: number; usd_per_mwh: number; kg_per_mwh: number };
type PlantFigures = { technology: string; size_mw: number; heat_rate_btu_per_kwh: number; vom_usd_per_mwh: number; fom_usd_per_kw_year: number; overnight_usd_per_kw: number; overnight_tx_usd_per_kw: number };
type FleetRate = { heat_rate_btu_per_kwh: number; what: string; source: string; url: string; retrieved: string };
type GasPlant = PlantFigures & { dollars: string; source: string; url: string; retrieved: string; why: string; tx_source: string; beside: PlantFigures; fleet?: FleetRate };
/** chain 870, session 17030 (Samuel's part D of 11 December 2026): record 4's turbine burns at the heat rate the reader
 * chooses, EIA's tested fleet rate (the default) or the AEO2026 new unit; only the heat rate changes with it. */
export type HeatRate = "fleet" | "new";
type GasCo2 = { kg_per_mmbtu: number; lb_per_mmbtu: number; source: string; url: string; retrieved: string; basis: string };
type WorkedFile = {
  built: string;
  tables: Record<string, Facts>;
  records: [
    { kind: "battery"; question: string; mw: number; hours: number; strategy: string; rte: number; cycles: number; check: string; options: BatteryOption[]; tables: string[] },
    { kind: "load"; question: string; mw: number; intensity: { months: Record<string, Record<string, [number, number, number, string[], number?, number?]>> }; tables: string[] },
    { kind: "flexible"; question: string; hub: string; months: [string, string]; hours_window: number; hours_curtailed: number; hours_kept: number; hours_both_held: number; energy_mwh: number; rule: string; options: FlexOption[]; tables: string[] },
    { kind: "gas"; question: string; mw: number; plant: GasPlant; co2: GasCo2; henry_hub: { table: string; entity: string; unit: string; months: Record<string, [number, number]> }; tables: string[] },
  ];
};
export const WORKED = worked as unknown as WorkedFile;
export const WORKED_M = workedMarginal as unknown as WorkedFile;   // chain 840: the same records at the marginal rate
// chain 820, session 15005 (the laptop's row FW20): the worked records are a dated snapshot, so a period that names a
// page's twelve months says when, from the file's own build time ("10 December 2026")
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
export const builtDay = (iso: string): string => {
  const d = new Date(iso);
  return Number.isNaN(d.getTime()) ? "a date the file does not state" : `${d.getUTCDate()} ${MONTHS[d.getUTCMonth()]} ${d.getUTCFullYear()}`;
};
const FILES: Record<string, YearFile[]> = {
  ercot: [ercot2025, ercot2026] as unknown as YearFile[],
  caiso: [caiso2025, caiso2026] as unknown as YearFile[],
};

const tablesOf = tableReads;
const monthWords = (m: string) => new Date(`${m}-01T00:00:00Z`).toLocaleString("en-US", { month: "long", year: "numeric", timeZone: "UTC" });
const span2 = (a: string, b: string) => `${monthWords(a)} to ${monthWords(b)}`;
const plural = (n: number, one: string, many: string) => `${n.toLocaleString("en-US")} ${n === 1 ? one : many}`;
const money = (v: number) => `USD ${Math.round(v).toLocaleString("en-US")}`;

/** The tax inputs of record 1, the same for both hubs, each stated on the record. */
export const TAX: TaxInputs = {
  credit: { alternative: true, energyCommunity: false, domesticContent: false, constructionYear: 2026, eligiblePct: 100 },
  monetize: "claim", transferPrice: null, creditYear: 0, owner: "taxpayer", federalPct: FEDERAL_RATE, statePct: 0, stateBonus: false,
  recovery: 5, bonusPct: 100, augmentation: "capitalize", debt: "share", dscr: null, sculpt: true, merchantCountedPct: 0, maxDebtPct: null, sizeKw: 100000,
};
const TAX_WORDS = [
  "the investment credit of IRC 48E at 30 percent (prevailing wage and apprenticeship met), no energy community or domestic content adder, construction begun 2026, claimed by a tax-paying owner",
  "federal rate 21 percent; a state income tax rate of 0 (Texas levies no corporate income tax; its franchise, or margin, tax is not modeled)",
  "5-year MACRS with a 100 percent bonus allowance; debt as the tab's own share of capital cost",
];

function batteryRecord(W: WorkedFile = WORKED): DecisionRecord {
  const r = W.records[0];
  const costs = COSTS[2];
  const a = defaultsOf(costs);
  const opt = (o: BatteryOption, label: string): Option => {
    const res = afterTax(a, o.revenue_usd_per_mw_year / 1000, { hours: r.hours }, TAX);
    const kw = r.mw * 1000;
    const days = o.days.reduce((s, d) => s + d, 0);
    return {
      label, place: `ERCOT, ${o.hub}`, mw: r.mw,
      assumptions: [
        `${r.hours}-hour battery; the battery model (perfect foresight, round trip ${r.rte} percent, ${r.cycles} cycle a day) at ${o.hub}'s real-time price and ERCOT's system-wide ancillary prices`,
        `capital cost USD ${costs.capex.toLocaleString("en-US")} per kW, fixed O&M USD ${costs.fom} per kW a year (${costs.source}); the tab's other defaults`,
        ...TAX_WORDS,
      ],
      usd: res ? res.npv * kw : null, usdWhy: res ? undefined : "the after-tax model is missing an input",
      t: o.t_avoided_per_mw * r.mw,
      tWhy: undefined,
      rows: [
        ["Revenue, the twelve months", `${money(o.revenue_usd_per_mw_year * r.mw)} over ${plural(days, "day", "days")} held`],
        ["After-tax cash to equity", res ? `year 1 ${money(res.years[0].equity * kw)} (with the bonus allowance's tax saving to a tax-paying owner), year 2 ${money(res.years[1].equity * kw)}; IRR ${res.irr === null ? "none" : `${res.irr.toFixed(2)} percent`}` : "not computed"],
        // session 15005 (FW10): the tons of both options are over the same days, those held at both hubs
        // session 15005 (the laptop's row FW21): the tons the other way, with the charge still stored at a day's end counted
        ...(o.t_avoided_counting_left_per_mw !== undefined
          ? [["CO2 if the charge left at a day's end were counted", `${Math.round(o.t_avoided_counting_left_per_mw * r.mw).toLocaleString("en-US")} t (${(o.mwh_left_per_mw ?? 0).toFixed(1)} MWh per MW left at the days' ends; the method note says why, by hub)`] as [string, string]]
          : []),
        ["CO2, days counted", `the ${plural(o.days_carbon, "day", "days")} held at both hubs${o.days_out_list.length ? `; left out of both, ${plural(o.days_out_list.length, "day", "days")} on which either hub's battery moved energy in an hour with no intensity: ${o.days_out_list.join(", ")}` : ""}`],
      ],
    };
  };
  const [x, y] = r.options;
  return {
    id: "worked-battery", made: WORKED.built, from: "worked", question: r.question,
    period: `${span2(x.months[0], x.months[x.months.length - 1])} (the battery tab's last twelve months when this record was built, ${builtDay(WORKED.built)})`,
    usdWords: `USD of after-tax net present value to equity, at the tab's hurdle rate of ${defaultsOf(COSTS[2]).hurdle} percent, from these twelve months' revenue (the tab's model); year 1 alone carries the bonus allowance's deduction, so no single year stands for the life`,
    tWords: "t CO2 avoided (discharge less charge, each hour at the average rate of ERCO, EIA's code for ERCOT's balancing authority; the charge still stored at a day's end left out, as the model's next day starts empty), not marginal",
    // session 15005 (FW13): the tab's other after-tax figures in one line, so a reader can set this record beside them
    usdOver: `over the life, ${a.life} years; on the tab's after-tax panel: claim the credit, turned into cash by the owner's own tax, a tax-paying owner, bonus 100 percent, state rate 0 (the tab's headline NPV is with no credit)`,
    tOver: "over the twelve months",
    // the laptop's row FW27 (a): the second counting (row FW21) travels with the citation line
    ...(x.t_avoided_counting_left_per_mw !== undefined && y.t_avoided_counting_left_per_mw !== undefined
      ? { tAlt: { a: x.t_avoided_counting_left_per_mw * r.mw, b: y.t_avoided_counting_left_per_mw * r.mw, words: "if the charge left at a day's end is counted" } }
      : {}),
    a: opt(x, `A, ${x.hub}`), b: opt(y, `B, ${y.hub}`), tables: tablesOf(r.tables),
  };
}

type Stated = { stated_by: string; figure: string; basis: string; statistic: string; covers: string; date: string; document: string; page?: string; url?: string };
/** Whether the waits file measures a stage for the grid (row FW30: only then is large_load_waits a table the record read). */
function measuredStages(grid: string): boolean {
  const g = (howSoon as unknown as { grids: Record<string, { stages?: unknown[] }> }).grids[grid];
  return !!g && Array.isArray(g.stages) && g.stages.length > 0;
}

function waitWords(grid: string): string {
  const g = (howSoon as unknown as { grids: Record<string, { state: string; stated?: Stated[] }> }).grids[grid];
  // the laptop's row FW30: each figure with its own document and page, as the waits file holds them
  if (!g) return "not held: the waits file measures no CAISO stage and states no CAISO figure";
  const measured = (g.stated ?? []).filter((s) => s.basis === "measured");
  // the filing's docket or project and item, which name the document at the commission; the whole title and the address
  // stay in the waits file (one record keeps to one screen at 1280 px)
  const cite = (s: Stated) => {
    const m = s.document.match(/(Project|Docket) No\. \d+[^,]*, item \d+/);
    const where = /Public Utility Commission of Texas|PUC /.test(s.document) ? "Public Utility Commission of Texas, " : "";
    return m ? `${where}${m[0]}` : s.document;
  };
  const said = measured.map((s) => `${s.stated_by}, ${s.figure} (${s.statistic}, ${s.covers}; ${cite(s)}${s.page ? `, page ${s.page}` : ""}, ${s.date})`).join("; ");
  return `${g.state}${said ? `; stated as measured: ${said}` : ""}`;
}

function loadRecord(W: WorkedFile = WORKED): DecisionRecord {
  const r = W.records[1];
  const RUN = { run: "flat", n: 0, pct: 0, shift: 0 } as const;
  const all = (grid: string) => monthsOf(FILES[grid], INDEX.grids[grid].main, "rt", RUN);
  // the same twelve months for both: the last twelve consecutive months complete at both grids
  const both = new Set(all("caiso").filter((m) => m.complete).map((m) => m.m));
  const common = lastTwelve(all("ercot").filter((m) => both.has(m.m)))?.map((m) => m.m) ?? [];
  const opt = (grid: string, label: string): Option & { months: string[] } => {
    const main = INDEX.grids[grid].main;
    const pick = new Set(common);
    const ms = common.length === 12 ? all(grid).filter((m) => pick.has(m.m)) : null;
    const inten = r.intensity.months[grid] ?? {};
    if (!ms) return { label, place: `${INDEX.grids[grid].name}, ${main}`, mw: r.mw, assumptions: [], usd: null, usdWhy: "no twelve complete months held", t: null, tWhy: "no twelve complete months held", months: [] };
    const sp = span(ms);
    // session 15005 (FW10): the tons over the hours both grids hold (fields 4 and 5 of each month), so A and B are
    // summed over the same hours; the hours either lacks are named
    let kg = 0, held = 0, due = 0;
    const miss: string[] = [];
    const lacking: string[] = [];
    for (const m of ms) {
      const v = inten[m.m];
      if (!v || v.length < 6) { lacking.push(m.m); continue; }
      kg += v[4] ?? 0; held += v[5] ?? 0; due += v[2]; miss.push(...v[3]);
    }
    const months = ms.map((m) => m.m);
    return {
      label, place: `${INDEX.grids[grid].name}, ${main}`, mw: r.mw, months,
      assumptions: [
        `a flat load of ${r.mw} MW in every hour, bought at the real-time price of ${main}, the datacenter page's main region for ${INDEX.grids[grid].name}`,
        `the datacenter page's own model over the last twelve consecutive months complete at both grids; delivery charges, demand charges and taxes are not in the price`,
        `CO2 at ${grid === "ercot" ? "ERCO" : "CISO"}'s hourly average rate (EIA-930), not marginal`,
      ],
      usd: sp.cost * r.mw,
      t: lacking.length ? null : (kg * r.mw) / 1000,
      tWhy: lacking.length ? `no intensity held for ${lacking.join(", ")}` : undefined,
      rows: [
        ["Price per MWh", sp.flat === null ? "not held" : `USD ${sp.flat.toFixed(2)} (${plural(sp.held, "hour", "hours")} held of ${sp.due.toLocaleString("en-US")})`],
        ["CO2, hours counted", lacking.length ? "the tons are not shown" : due - held ? `the ${held.toLocaleString("en-US")} hours of ${due.toLocaleString("en-US")} held at both grids; this grid lacks an hour on ${[...new Set(miss)].join(", ")}` : `all ${due.toLocaleString("en-US")} hours`],
        ["Wait to connect", waitWords(grid)],
      ],
    };
  };
  const a = opt("ercot", "A, Texas"), b = opt("caiso", "B, California");
  const same = a.months.join() === b.months.join();
  const per = (o: typeof a) => (o.months.length ? span2(o.months[0], o.months[o.months.length - 1]) : "no months");
  return {
    id: "worked-load", made: WORKED.built, from: "worked", question: r.question,
    period: same ? `${per(a)} (the last twelve months complete at both grids when this record was built, ${builtDay(WORKED.built)})` : `A: ${per(a)}; B: ${per(b)}`,
    usdWords: "USD paid for energy at the wholesale real-time price (the datacenter page's model); the dollars are wholesale energy alone: delivery and demand charges are in neither figure (the datacenter page holds Texas's; none is held for California)",
    tWords: "t CO2 at the balancing authority's hourly average rate (ERCO and CISO, EIA's codes for ERCOT's and CAISO's), not marginal",
    usdOver: "over the twelve months", tOver: "over the twelve months, the hours held at both grids",
    a, b, tables: tablesOf(r.tables),
  };
}

function flexRecord(W: WorkedFile = WORKED): DecisionRecord {
  const r = W.records[2];
  const [f, g] = r.options;
  const common = [`the real-time price of ${r.hub}, CAISO's main hub on the datacenter page`, "CO2 at CISO's hourly average rate (EIA-930), not marginal"];
  const n = (v: number) => v.toLocaleString("en-US");
  // the laptop's row FW24: (a) the flat load's price and CO2 are the means of the hours that hold both, said; (b) the
  // dollars are energy alone, and option A's larger load is not costed
  const opt = (o: FlexOption, label: string, how: string, more: [string, string][]): Option => ({
    label, place: `CAISO, ${r.hub}`, mw: o.mw, assumptions: [how, ...common], usd: o.cost_usd, t: o.t_co2,
    rows: [["Price per MWh", `USD ${o.usd_per_mwh.toFixed(2)}`], ["CO2 per MWh", `${o.kg_per_mwh.toFixed(1)} kg`], ["Hours run", `${n(o.hours)} of ${n(r.hours_window)}`], ...more],
  });
  const share = Math.round((100 * f.hours) / r.hours_window);
  return {
    id: "worked-flexible", made: WORKED.built, from: "worked", question: r.question,
    period: `${span2(r.months[0], r.months[1])} (the months CAISO's curtailment is held by the hour)`,
    usdWords: `USD paid for the same ${r.energy_mwh.toLocaleString("en-US")} MWh at the wholesale real-time price`,
    tWords: "t CO2 at the hourly average rate of CISO, EIA's code for CAISO's balancing authority, not marginal",
    usdOver: "over the period", tOver: "over the period",
    a: opt(f, "A, in curtailment hours", `${f.mw} MW in each of the ${plural(r.hours_curtailed, "hour", "hours")} CAISO curtailed at least ${f.mw} MWh of wind and solar (${plural(r.hours_kept, "hour", "hours")} with a price and an intensity held)`,
      [["Not in the dollars", `they are energy alone: option A needs ${f.mw} MW of load to take what ${g.mw.toFixed(1)} MW takes flat, running ${share} percent of the hours; the cost of that capacity is not here`]]),
    b: opt(g, "B, flat", `the same energy evenly over every hour, ${g.mw.toFixed(2)} MW`,
      [["Price and CO2, hours counted", `the means of the ${n(r.hours_both_held)} hours of ${n(r.hours_window)} that hold both a price and an intensity`]]),
    tables: tablesOf(r.tables),
  };
}

/** Chain 820, session 15005 (part D): the large load of record 2 in Texas, against its own gas plant on site. Every
 * input is published and named with its address (worked.json, record 4: EIA's AEO2026 table, EIA's CO2 coefficient,
 * Henry Hub from eia_fuel_spot_prices). Both sides over ERCOT's own last twelve complete months; the tons of both over
 * the hours ERCO's intensity is held, so they count the same hours. */
function gasRecord(W: WorkedFile = WORKED, rate: HeatRate = "fleet"): DecisionRecord {
  const r = W.records[3];
  const ld = W.records[1];
  const p = r.plant, c = r.co2;
  // chain 870 (part D): the fleet's tested rate where the file holds it (the default), else the new unit's, said so
  const fl = rate === "fleet" ? p.fleet : undefined;
  const heat = fl ? fl.heat_rate_btu_per_kwh : p.heat_rate_btu_per_kwh;
  const kgMwh = (heat / 1000) * c.kg_per_mmbtu;
  const heatWords = fl
    ? `${heat.toLocaleString("en-US")} Btu per kWh, ${fl.what} (${fl.source}, ${fl.url}, read ${fl.retrieved.slice(0, 10)}); the new unit's rate, ${p.heat_rate_btu_per_kwh.toLocaleString("en-US")}, is the other choice`
    : `${heat.toLocaleString("en-US")} Btu per kWh, EIA's new unit at full load (${p.source}); ${rate === "fleet" ? "the fleet's tested rate is not in this file" : `the fleet's tested rate, ${p.fleet ? p.fleet.heat_rate_btu_per_kwh.toLocaleString("en-US") : "not in this file"}, is the other choice`}`;
  const RUN = { run: "flat", n: 0, pct: 0, shift: 0 } as const;
  const main = INDEX.grids.ercot.main;
  const ms = lastTwelve(monthsOf(FILES.ercot, main, "rt", RUN)) ?? [];
  const months = ms.map((m) => m.m);
  const inten = ld.intensity.months.ercot ?? {};
  let kg = 0, held = 0, due = 0;
  const lacking: string[] = [];
  for (const m of ms) {
    const v = inten[m.m];
    if (!v) { lacking.push(m.m); continue; }
    kg += v[0]; held += v[1]; due += v[2];
  }
  const hh = months.map((m) => r.henry_hub.months[m]);
  const hhMissing = months.filter((_, i) => !hh[i]);
  const mmbtuPerMwh = heat / 1000;
  const mwh = ms.reduce((s, m) => s + m.due * r.mw, 0);
  const fuel = ms.reduce((s, m, i) => s + (hh[i] ? hh[i][0] * mmbtuPerMwh * m.due * r.mw : 0), 0);
  const vom = p.vom_usd_per_mwh * mwh, fom = p.fom_usd_per_kw_year * r.mw * 1000;
  const hhMean = hhMissing.length ? null : fuel / (mmbtuPerMwh * mwh);
  const tGasHeld = (r.mw * held * mmbtuPerMwh * c.kg_per_mmbtu) / 1000;
  const tGasYear = (mwh * mmbtuPerMwh * c.kg_per_mmbtu) / 1000;
  // the laptop's row FW23 (b): the table's combined cycle worked the same way, from the same months and coefficient
  const q = p.beside;
  const ccRate = q.heat_rate_btu_per_kwh / 1000;
  const ccUsd = hhMean === null ? null : fuel * (ccRate / mmbtuPerMwh) + q.vom_usd_per_mwh * mwh + q.fom_usd_per_kw_year * r.mw * 1000;
  const ccT = (r.mw * held * ccRate * c.kg_per_mmbtu) / 1000;
  const signed = (v: number, unit: "usd" | "t") => `${v < 0 ? "-" : "+"}${unit === "usd" ? "USD " : ""}${Math.round(Math.abs(v)).toLocaleString("en-US")}${unit === "t" ? " t" : ""}`;
  // FW23 (e): the same load in record 2, over the hours both grids hold (fields 4 and 5 of each month)
  let kg2 = 0, held2 = 0;
  for (const m of ms) { const v = inten[m.m]; if (v && v.length >= 6) { kg2 += v[4] ?? 0; held2 += v[5] ?? 0; } }
  const sp = ms.length === 12 ? span(ms) : null;
  const none = ms.length !== 12 ? "no twelve complete months held" : undefined;
  const per = months.length ? span2(months[0], months[months.length - 1]) : "no months";
  const a: Option = {
    label: "A, the grid", place: `ERCOT, ${main}`, mw: r.mw,
    assumptions: [
      `a flat load of ${r.mw} MW in every hour, bought at the real-time price of ${main}, the datacenter page's main region for ERCOT (the datacenter page's own model)`,
      "delivery charges, demand charges, taxes and the wait to connect are not in the price",
      "CO2 at ERCO's hourly average rate (EIA-930), not marginal",
    ],
    usd: sp ? sp.cost * r.mw : null, usdWhy: none,
    t: none || lacking.length ? null : (kg * r.mw) / 1000, tWhy: none ?? (lacking.length ? `no intensity held for ${lacking.join(", ")}` : undefined),
    rows: [
      ["Price per MWh", sp && sp.flat !== null ? `USD ${sp.flat.toFixed(2)} (${plural(sp.held, "hour", "hours")} held of ${sp.due.toLocaleString("en-US")})` : "not held"],
      ["CO2, hours counted", `the ${held.toLocaleString("en-US")} hours of ${due.toLocaleString("en-US")} for which ERCO's intensity is held`],
      ["The same load in record 2", `${Math.round((kg2 * r.mw) / 1000).toLocaleString("en-US")} t there, over the ${held2.toLocaleString("en-US")} hours California's intensity is also held, so that both grids count the same hours; here over ERCO's own`],
      ["Wait to connect", waitWords("ercot")],
    ],
  };
  const b: Option = {
    label: "B, a gas turbine on site", place: "on site, in Texas", mw: r.mw,
    assumptions: [
      `${p.technology}: heat rate ${heatWords}. EIA's figures for the new unit: variable O&M USD ${p.vom_usd_per_mwh.toFixed(2)} per MWh, fixed O&M USD ${p.fom_usd_per_kw_year.toFixed(2)} per kW a year, overnight capital USD ${p.overnight_usd_per_kw.toLocaleString("en-US")} per kW (${p.dollars}; ${p.source}, ${p.url}, read ${p.retrieved.slice(0, 10)})`,
      `run at ${r.mw} MW in every hour; no spare unit and no outage are counted, though a site would need both`,
      `gas at the Henry Hub spot price of each month (${r.henry_hub.table}, EIA); a Texas plant buys at its own hub and pays for delivery, neither of which is here`,
      `CO2 at ${c.kg_per_mmbtu} kg per MMBtu of gas burned (${c.source}, ${c.url}, read ${c.retrieved.slice(0, 10)}): ${c.basis}`,
    ],
    usd: none || hhMissing.length ? null : fuel + vom + fom, usdOver: "over the twelve months; the plant's capital not included",
    usdWhy: none ?? (hhMissing.length ? `no Henry Hub price held for ${hhMissing.join(", ")}` : undefined),
    t: none || lacking.length ? null : tGasHeld, tWhy: none ?? (lacking.length ? `no intensity held for ${lacking.join(", ")}` : undefined),
    rows: [
      ["Heat rate", `${heat.toLocaleString("en-US")} Btu per kWh (${fl ? "EIA's tested fleet rate, 2025" : "EIA AEO2026, a new unit"}): ${kgMwh.toFixed(1)} kg CO2 per MWh at ${c.kg_per_mmbtu} kg per MMBtu`],
      ["Fuel, the twelve months", hhMean === null ? "not held" : `${money(fuel)}: ${Math.round(mwh).toLocaleString("en-US")} MWh at ${mmbtuPerMwh.toFixed(3)} MMBtu per MWh and Henry Hub USD ${hhMean.toFixed(2)} per MMBtu on average`],
      ["O&M, the twelve months", `variable ${money(vom)}, fixed ${money(fom)} (${p.dollars})`],
      ["Capital, not in the dollars above", `overnight USD ${p.overnight_tx_usd_per_kw.toLocaleString("en-US")} per kW in Texas, ${money(p.overnight_tx_usd_per_kw * r.mw * 1000)} for ${r.mw} MW (${p.dollars}; ${p.tx_source}; the national figure of Table 3 is USD ${p.overnight_usd_per_kw.toLocaleString("en-US")} per kW), before interest during construction and before any spare unit`],
      ["CO2, hours counted", `the same ${held.toLocaleString("en-US")} hours as A; over every hour of the twelve months, ${Math.round(tGasYear).toLocaleString("en-US")} t`],
      ["Why this plant", p.why],
      ["The combined cycle, worked the same way", `${q.technology}, ${q.size_mw.toLocaleString("en-US")} MW a unit: ${q.heat_rate_btu_per_kwh.toLocaleString("en-US")} Btu per kWh, variable O&M USD ${q.vom_usd_per_mwh.toFixed(2)} per MWh, fixed USD ${q.fom_usd_per_kw_year.toFixed(2)} per kW a year, overnight USD ${q.overnight_tx_usd_per_kw.toLocaleString("en-US")} per kW in Texas (Table 4; USD ${q.overnight_usd_per_kw.toLocaleString("en-US")} in Table 3). In B's place, over the same months and hours: ${ccUsd === null ? "dollars not held" : `${money(ccUsd)}`} and ${Math.round(ccT).toLocaleString("en-US")} t CO2; less A: ${ccUsd === null || a.usd === null ? "dollars not held" : signed(ccUsd - a.usd, "usd")} and ${a.t === null ? "tons not held" : signed(ccT - a.t, "t")}`],
    ],
  };
  return {
    id: "worked-gas", made: WORKED.built, from: "worked", question: r.question,
    period: `${per} (ERCOT's last twelve complete months when this record was built, ${builtDay(WORKED.built)})`,
    usdWords: "USD of a year's energy: for the grid, the wholesale real-time price; for the plant, its fuel and O&M. The plant's capital is not in its figure (a row says what it is), and the grid's delivery and demand charges are not in its figure",
    tWords: "t CO2: the grid at the hourly average rate of ERCO, EIA's code for ERCOT's balancing authority (not marginal), the plant at EIA's coefficient for the gas it burns",
    usdOver: "over the twelve months", tOver: "over the twelve months, the hours ERCO's intensity is held",
    // the tables this record reads: ERCOT's main region's real-time prices as the datacenter index names them, the
    // intensity, the waits file and Henry Hub (record 2's list also holds CAISO's and other grids' tables)
    a, b, tables: tablesOf([...new Set([...(INDEX.grids.ercot.regions.find((x) => x.id === main)?.rt?.tables ?? []), "carbon_intensity_hourly", "large_load_statements", ...(measuredStages("ercot") ? ["large_load_waits"] : []), ...r.tables])]),
  };
}

/** The worked records, in the order of the chain's prompt (the fourth, the gas plant, from its part D). */
function averageRecords(rate: HeatRate = "fleet"): DecisionRecord[] {
  if (rate === "new") return [batteryRecord(), loadRecord(), flexRecord(), gasRecord(WORKED, "new")];
  return [batteryRecord(), loadRecord(), flexRecord(), gasRecord()];
}
export function workedRecords(rate: HeatRate = "fleet"): DecisionRecord[] {
  const avg = averageRecords(rate);
  // chain 840, session 15802: each record built again from worked_marginal.json (decision_records.py with EPA AVERT's
  // marginal rate for the hour of day and month in place of the average rate, over the same hours), and its tons set
  // beside the average figures as tm; the average figures, the dollars and the count are unchanged
  const mar = [batteryRecord(WORKED_M), loadRecord(WORKED_M), flexRecord(WORKED_M), gasRecord(WORKED_M, rate)];
  return avg.map((r, i) => {
    const m = mar[i];
    const at = "EPA AVERT's marginal rate (2023 fleet) for the hour of day and month, over the same hours";
    const words = ({
      "worked-battery": `t CO2 avoided at ${at} (avert:texas), the day-end rule as above`,
      "worked-load": `t CO2 at ${at} (avert:texas and avert:california)`,
      // chain 840 (part D3): the curtailed energy's own marginal rate is not held; the words say what the AVERT figure misses
      "worked-flexible": `t CO2 at ${at} (avert:california); AVERT gives a fossil rate in curtailment hours too, though option A's energy in those hours would otherwise have been spilled and the hour's own marginal rate is near zero, a rate no table held gives (docs/methods/avert_marginal.md)`,
      "worked-gas": `the grid at ${at} (avert:texas); the plant at its own rate, as above`,
    } as Record<string, string>)[r.id] ?? `t CO2 at ${at}`;
    return { ...r, tm: { a: m.a.t, b: m.b.t, aWhy: m.a.t === null ? m.a.tWhy : undefined, bWhy: m.b.t === null ? m.b.tWhy : undefined, words } };
  });
}

/** chain 870 (part D): the two heat rates record 4 offers, each with its source, read from the built file; the fleet's
 * first, the default. A choice the file does not hold is left out. */
export function heatRateChoices(): { key: HeatRate; label: string; source: string }[] {
  const p = WORKED.records[3].plant;
  const out: { key: HeatRate; label: string; source: string }[] = [];
  if (p.fleet) out.push({ key: "fleet", label: `EIA's tested fleet rate, ${p.fleet.heat_rate_btu_per_kwh.toLocaleString("en-US")} Btu per kWh`, source: `${p.fleet.what}; ${p.fleet.source}, ${p.fleet.url}` });
  out.push({ key: "new", label: `EIA AEO2026 new unit, ${p.heat_rate_btu_per_kwh.toLocaleString("en-US")} Btu per kWh`, source: `${p.technology} at full load; ${p.source}, ${p.url}` });
  return out;
}
