"use client";
// Session 4213 (chain 239): the forecast tool on /impact, "Local impact" (tool 17). The inputs in a box on the left, in
// groups that open and close; every assumption shows its default in grey with its source in a hover tip and is edited
// in place; scenarios A and B side by side on the right, with a chart of the scenario in view by year (hover gives the
// values), its table by year, and the run's downloads. The arithmetic is lib/forecast.ts (docs/methods/forecast.md,
// internal); the fields, defaults' words and the address are lib/forecastui.ts. A change sends no request: the address
// is rewritten in place (ScenarioState), so a comparison can be shared as a link.
import { useState, type ReactNode } from "react";
import { ScenarioState, useScenarios } from "@/components/decisions/ScenarioBlock";
import { SeriesChart } from "@/components/tool/SeriesChart";
import { Tip } from "@/components/tool/ToolPage";
import { Num } from "@/components/Num";
import { TECHS, stateName } from "@/lib/impact";
import { compute, type Rules } from "@/lib/severance";
import { displayOf, inputsKey, jobsText, run, stat, unpack, usdText, wageShare, type Inputs, type Packed, type Params, type Result, type TechKey } from "@/lib/forecast";
import { FIELDS, GROUPS, STATE_LIST, clampTo, dropParam, queryWithProjects, resolve, salesBefore, stateOfIx, techOfIx, windPropertyTax, type Both, type FieldDef, type Values } from "@/lib/forecastui";
import type { Planned } from "@/lib/forecast";
import { csvOf, pythonOf, stataOf } from "@/lib/forecastfiles";
import { StateChart } from "./StateChart";
// chain 740: the datacenter, a fifth project type (lib/dcimpact.ts, lib/dcui.ts, ./Datacenter.tsx)
import { dcKey, dcRun, dcStat, type DcInputs, type DcParams, type DcResult } from "@/lib/dcimpact";
import { DC_NAMES, DC_UNREAD_EXEMPTION, dcResolve, isDcIx, type DcProject } from "@/lib/dcui";
import { dcCsv, dcPython, dcStata } from "@/lib/dcfiles";
import { DcGroups, DcOtherStates, DcYears, dcDisplay } from "./Datacenter";

/** A scenario: a plant (JEDI) or a datacenter */
type Scn = { dc: false; x: Inputs; r: Result } | { dc: true; x: DcInputs; r: DcResult };

type View = "a" | "b";
const box = "w-full border border-rule bg-white px-2 py-1 text-sm";

// ---- how figures are written ---------------------------------------------------------------------------------------
// the forms check-values reads too (lib/forecast.ts, displayOf)
const usd = usdText;
const jobs = jobsText;
const plain = (v: number, d = 2) => v.toLocaleString("en-US", { maximumFractionDigits: d });

/** The severance on a gas plant's in-state fuel: /severance's own rules and arithmetic (lib/severance.ts), its base
 *  rates and fees, for the three states it holds; null elsewhere. */
function severanceOf(rules: Rules) {
  return (state: string, volume: number, price: number): number | null => {
    const st = state.toUpperCase();
    if (!rules.states[st]?.products?.gas) return null;
    const r = compute(rules, { state: st, product: "gas", volume, price });
    return r.baseTotal + r.fees.reduce((a, f) => a + f.amount, 0);
  };
}

/** leftOut (chain 1010, IMP-08): the planned plants the list does not offer, offshore wind and gas plants with no
 *  combined cycle generator, so the box can say how many */
export function Forecast({ P, P2, dcList, jedi, start, rules, planned, leftOut = [] }: { P: Params; P2: DcParams; dcList: DcProject[]; jedi: Packed; start: Both; rules: unknown; planned: Planned[]; leftOut?: Planned[] }) {
  const ids = planned.map((p) => p.id);
  const dcIds = dcList.map((p) => p.id);
  return (
    <ScenarioState start={start as never} query={((s: Both) => queryWithProjects(s, ids, dcIds)) as never} drop={dropParam}>
      <Body P={P} P2={P2} dcList={dcList} jedi={jedi} rules={rules as Rules} planned={planned} leftOut={leftOut} />
    </ScenarioState>
  );
}
/** IMP-14: "Kings County", and nothing where EIA-860M gives no county (a plant at sea, or a blank cell) */
const countyWords = (county: string) => (county.trim() ? `${county.trim()} County` : "");
/** IMP-08: the words for the plants of the technology and state in view that the list leaves out */
function leftOutWords(tech: string, here: number, all: number): string {
  const everywhere = all > here ? ` (${plain(all, 0)} in all states)` : "";
  if (tech === "natural_gas") return `${plain(here, 0)} planned gas ${here === 1 ? "plant in this state has" : "plants in this state have"} no combined cycle generator and ${here === 1 ? "is" : "are"} left out${everywhere}: the model is of a combined cycle plant.`;
  return `${plain(here, 0)} planned offshore wind ${here === 1 ? "plant in this state is" : "plants in this state are"} left out${everywhere}: the model is of a wind plant on land.`;
}

function Body({ P, P2, dcList, jedi, rules, planned, leftOut }: { P: Params; P2: DcParams; dcList: DcProject[]; jedi: Packed; rules: Rules; planned: Planned[]; leftOut: Planned[] }) {
  const { s, update } = useScenarios<Values>();
  const sev = severanceOf(rules);
  const scn = (v: Values): Scn => {
    if (isDcIx(v.tech)) { const x = dcResolve(P2, v, stateOfIx(v.state)); return { dc: true, x, r: dcRun(x, P2) }; }
    const x = resolve(P, v);
    return { dc: false, x, r: run(x, unpack(jedi, x.tech, x.state), P, sev) };
  };
  const sc = { a: scn(s.a), b: scn(s.b) };
  const cur = sc[s.view];
  const plantNames = { a: sc.a.dc ? null : projectOf(planned, s.a, sc.a.x), b: sc.b.dc ? null : projectOf(planned, s.b, sc.b.x) };
  const dcNames = { a: sc.a.dc ? dcProjectOf(dcList, s.a, sc.a.x) : null, b: sc.b.dc ? dcProjectOf(dcList, s.b, sc.b.x) : null };
  return (
    <div className="grid gap-8 lg:grid-cols-[320px_minmax(0,1fr)]" data-forecast="1">
      <aside><Panel P={P} P2={P2} dcList={dcList} s={s} update={update} planned={planned} leftOut={leftOut} /></aside>
      <div className="min-w-0 space-y-8">
        <Compare sc={sc} P={P} P2={P2} names={plantNames} dcNames={dcNames} />
        {cur.dc ? <DcYears x={cur.x} r={cur.r} view={s.view} /> : <Years x={cur.x} r={cur.r} view={s.view} />}
        {cur.dc ? <DcOtherStates P2={P2} v={s[s.view]} x={cur.x} view={s.view} states={STATE_LIST.map(([k]) => k)} />
          : <OtherStates P={P} jedi={jedi} x={cur.x} v={s[s.view]} view={s.view} sev={sev} />}
        {sc.a.dc || sc.b.dc ? <DcDownloads P2={P2} sc={sc} /> : <Downloads P={P} x={{ a: sc.a.x as Inputs, b: sc.b.x as Inputs }} r={{ a: sc.a.r as Result, b: sc.b.r as Result }} jedi={jedi} />}
      </div>
    </div>
  );
}

/** The scenario's announced datacenter, when one is picked and it is still of the scenario's state */
function dcProjectOf(list: DcProject[], v: Values, x: DcInputs): DcProject | null {
  const p = Number.isFinite(v.dcproj) ? list[v.dcproj] : undefined;
  return p && p.state === x.state ? p : null;
}

// ---- the left box ----------------------------------------------------------------------------------------------------
/** The scenario's planned project, when one is picked and it is still of the scenario's technology and state */
function projectOf(planned: Planned[], v: Values, x: Inputs): Planned | null {
  const p = Number.isFinite(v.proj) ? planned[v.proj] : undefined;
  return p && p.tech === x.tech && p.state === x.state ? p : null;
}

function Panel({ P, P2, dcList, s, update, planned, leftOut }: { P: Params; P2: DcParams; dcList: DcProject[]; s: Both; update: (b: Both) => void; planned: Planned[]; leftOut: Planned[] }) {
  const v = s[s.view];
  const tech = techOfIx(v.tech), state = stateOfIx(v.state);
  const d = resolve(P, { tech: v.tech, state: v.state } as Values);  // the defaults for the technology and state in view
  const allBlank: Values = Object.fromEntries([...FIELDS.map((f) => f.key as string), ...DC_NAMES, "proj"].map((k) => [k, NaN]));
  // a new technology or state leaves the planned project, which belongs to the old ones; chain 740: a move between a
  // plant and a datacenter starts the scenario from its defaults (their fields mean different things)
  const set = (k: string, val: number) => {
    if (k === "tech" && isDcIx(val) !== isDcIx(v.tech)) { update({ ...s, [s.view]: { ...allBlank, tech: val, state: v.state } }); return; }
    update({ ...s, [s.view]: { ...v, [k]: val, ...(k === "tech" || k === "state" ? { proj: NaN, dcproj: NaN } : {}) } });
  };
  const mine = planned.map((p, i) => ({ p, i })).filter(({ p }) => p.tech === tech && p.state === state);
  // chain 1010, IMP-08: the plants of this technology the list leaves out, in this state and in all
  const outAll = leftOut.filter((p) => p.tech === tech).length, outHere = leftOut.filter((p) => p.tech === tech && p.state === state).length;
  const pick = (i: number) => {
    if (!Number.isFinite(i)) { update({ ...s, [s.view]: { ...v, proj: NaN } }); return; }
    const p = planned[i];
    const build = Number.isFinite(v.build) ? v.build : d.build;
    const start = p.year === null ? v.start : Math.max(2026, p.year - build);
    update({ ...s, [s.view]: { ...v, proj: i, mw: Math.round(p.mw * 1000) / 1000, start } });
  };
  const cur = Number.isFinite(v.proj) && planned[v.proj]?.tech === tech && planned[v.proj]?.state === state ? v.proj : NaN;
  const tab = (p: View) => (
    <button key={p} type="button" aria-pressed={s.view === p} data-view={p} onClick={() => update({ ...s, view: p })}
      style={s.view === p ? { color: "#fff" } : undefined}
      className={`px-4 py-1.5 text-sm ${p === "b" ? "border-l border-accent" : ""} ${s.view === p ? "bg-accent font-semibold" : "bg-white text-accent"}`}>
      Scenario {p.toUpperCase()}
    </button>
  );
  const blank: Values = allBlank;
  const dcView = isDcIx(v.tech);
  return (
    <div className="bg-paper px-4 py-4" data-assumptions={s.view}>
      <div className="mb-3 flex flex-wrap items-center gap-2">
        <div className="inline-grid grid-cols-2 border border-accent" role="group" aria-label="The scenario in view">{tab("a")}{tab("b")}</div>
      </div>
      <div className="mb-3 flex flex-wrap gap-2 text-xs">
        <button type="button" data-copy="1" className="border border-accent bg-white px-3 py-1 text-accent" onClick={() => update({ ...s, b: { ...s.a } })}>Copy A to B</button>
        <button type="button" data-reset-all="1" className="border border-accent bg-white px-3 py-1 text-accent"
          onClick={() => update({ ...s, [s.view]: { ...blank, tech: v.tech, state: v.state } })}>Reset all of {s.view.toUpperCase()}</button>
      </div>
      {dcView ? (
        <DcGroups P2={P2} v={v} state={state} dcList={dcList} set={set} update={(nv) => update({ ...s, [s.view]: nv })}
          techState={<>{FIELDS.filter((f) => f.key === "tech" || f.key === "state").map((f) => <One key={`${s.view}-${f.key}`} f={f} P={P} tech={tech} state={state} v={v} d={d} set={set} />)}</>} />
      ) : GROUPS.map((g) => {
        const fs = FIELDS.filter((f) => f.group === g.key && (!f.applies || f.applies(tech, state, P)));
        if (!fs.length) return null;
        const set_ = fs.filter((f) => f.key !== "tech" && f.key !== "state" && Number.isFinite(v[f.key])).length;
        return (
          <details key={g.key} className="border-t border-rule" data-group={g.key} open={g.open}>
            <summary className="cursor-pointer py-2 text-sm font-semibold">{g.title}{set_ ? <span className="ml-2 text-xs font-normal text-muted">{set_} changed</span> : null}</summary>
            <div className="space-y-3 pb-3">
              {fs.flatMap((f) => {
                const el = <One key={`${s.view}-${f.key}`} f={f} P={P} tech={tech} state={state} v={v} d={d} set={set} />;
                if (f.key !== "state") return [el];
                return [el, (
                  <div key={`${s.view}-proj`} className="text-sm" data-field="proj">
                    <div className="mb-1 font-semibold">Planned project</div>
                    <select className={box} value={Number.isFinite(cur) ? cur : ""} data-assumption="proj" aria-label="A planned project in this state" disabled={!mine.length}
                      onChange={(e) => pick(e.target.value === "" ? NaN : Number(e.target.value))}>
                      <option value="">{mine.length ? "None: the inputs below" : "None planned in EIA-860M"}</option>
                      {mine.map(({ p, i }) => <option key={p.id} value={i}>{p.name}, {plain(p.mw, 1)} MW{p.year ? `, ${p.year}` : ""}</option>)}
                    </select>
                    <p className="mt-1 text-xs leading-snug text-muted" data-default="proj">{Number.isFinite(cur) ? `${countyWords(planned[cur].county) ? `${countyWords(planned[cur].county)}. ` : ""}Sets the size and the first construction year.` : `${mine.length} planned in this state`}{Number.isFinite(cur) ? <span data-whole-state="proj"> {WHOLE_STATE}</span> : null}{outHere > 0 ? <span data-left-out-plants={outHere}> {leftOutWords(tech, outHere, outAll)}</span> : null}<Tip id="f-proj" label="the planned project">EIA-860M&apos;s planned generators of this technology in this state (the ERW&apos;s energy_projects, from eia860m_planned_generators), a plant&apos;s generators added; the year is its earliest planned operation date. Picking one sets the size and the first construction year; every other input stays the scenario&apos;s.</Tip></p>
                  </div>
                )];
              })}
            </div>
          </details>
        );
      })}
    </div>
  );
}

function shownDefault(f: FieldDef, d: Inputs): string {
  const val = d[f.key];
  if (val === null) return "not given";
  if (f.key === "tech") return TECHS.find((t) => t.key === val)?.label ?? String(val);
  if (f.key === "state") return stateName(String(val));
  if (f.key === "iaval") return val ? "Yes" : "No";
  if (f.key === "capex") return `${plain(val as number, 0)}`;
  if (f.key === "start") return String(val);  // fault 6: a year, never "2,027"
  return plain(val as number, f.key === "cf" || f.key === "ilr" ? 4 : 2);
}

function One({ f, P, tech, state, v, d, set }: { f: FieldDef; P: Params; tech: TechKey; state: string; v: Values; d: Inputs; set: (k: string, val: number) => void }) {
  const k = f.key;
  const isSet = Number.isFinite(v[k]) && k !== "tech" && k !== "state";
  const label = <>{f.label}{f.unit ? <span className="font-normal">, {f.unit}</span> : null}</>;
  // chain 1010, IMP-07: a hover that types a publisher's figure links the document it was typed from
  const links = f.links ? f.links(tech, state, P) : [];
  const tip = <Tip id={`f-${k}`} label={f.label}>{f.source(tech, state, P)}{links.length ? <> Source: {links.map((l, i) => <span key={l.href}>{i ? "; " : ""}<a href={l.href} rel="noopener" className="underline" data-source-link={k}>{l.text}</a></span>)}.</> : null}</Tip>;
  let control: ReactNode;
  if (f.options) {
    const cur = k === "tech" || k === "state" ? v[k] : Number.isFinite(v[k]) ? v[k] : (d[k] ? 1 : 0);
    control = (
      <select className={box} value={cur} data-assumption={k} aria-label={f.label} onChange={(e) => set(k, Number(e.target.value))}>
        {f.options(P).map((o) => <option key={o.value} value={o.value}>{o.label}</option>)}
      </select>
    );
  } else {
    const shown = Number.isFinite(v[k]) ? v[k] : (d[k] as number | null);
    control = <NumberInput f={f} value={shown} onValue={(val) => set(k, val)} />;
  }
  return (
    <div className="text-sm" data-field={k}>
      <div className="mb-1 font-semibold">{label}</div>
      <div className="flex items-center gap-2">
        {control}
        {k !== "tech" && k !== "state" ? (
          <button type="button" data-reset={k} aria-label={`Reset ${f.label}`} disabled={!isSet}
            className="whitespace-nowrap border border-rule bg-white px-2 py-1 text-xs text-accent disabled:text-muted" onClick={() => set(k, NaN)}>Reset</button>
        ) : null}
      </div>
      {k !== "tech" && k !== "state" ? (
        <p className="mt-1 text-xs leading-snug text-muted" data-default={k}>Default {shownDefault(f, d)}{tip}</p>
      ) : <p className="mt-1 text-xs leading-snug text-muted" data-default={k}>{tip}</p>}
    </div>
  );
}

/** One number box: the text typed while it is typed; empty sets the field back to its default (NaN). */
function NumberInput({ f, value, onValue }: { f: FieldDef; value: number | null; onValue: (v: number) => void }) {
  const [text, setText] = useState<string | null>(null);
  const shown = text !== null ? text : value === null ? "" : String(Math.round(value * 10000) / 10000);
  return (
    <input type="number" inputMode="decimal" autoComplete="off" min={f.min} max={f.max} step={f.whole ? 1 : "any"} value={shown} className={box}
      data-assumption={f.key} aria-label={`${f.label}${f.unit ? `, ${f.unit}` : ""}`} placeholder={value === null ? "not given" : undefined}
      onChange={(e) => {
        setText(e.target.value);
        if (e.target.value === "") { onValue(NaN); return; }
        const n = Number(e.target.value);
        if (Number.isFinite(n)) onValue(clampTo(f, n));
      }}
      onBlur={() => setText(null)} />
  );
}

// ---- A and B side by side ------------------------------------------------------------------------------------------
type Line = { key: string; label: string; tip: string; tipFor?: (x: Record<View, Inputs>, P: Params) => string; figure: string; fmt: (v: number) => string; why?: (r: Result, x: Inputs) => string | null };
const LINES: Line[] = [
  // chain 1010, IMP-11: the two construction rows hold job-years, and their labels say so ("Construction jobs" until then)
  { key: "cjobs", label: "Construction job-years", tip: "Job-years over the build (one is a full-time job for a year): on site, in the state's supply chain and induced by the wages' spending. JEDI's per-MW construction figures, scaled by the spending.", figure: "c:jobs:total", fmt: jobs },
  { key: "ojobs", label: "Operating jobs, each year", tip: "Full-time jobs in each year the plant runs, all three effects. JEDI's per-MW operating figures; for solar, JEDI's 2010 operating costs give an upper reading, so the field Operating spending starts at EIA's later running cost without the land lease (its hover has the figures); at 100 the jobs are JEDI's own.", figure: "o:jobs:total", fmt: jobs },
  // the on-site jobs beside the three effects together (decided by chain 795 on 29 November 2026)
  { key: "cjobsite", label: "Construction job-years on site", tip: "Of the construction job-years, those on site: JEDI's on-site effect alone, without the supply chain and the induced jobs. Source: NLR's JEDI models.", figure: "c:jobs:onsite", fmt: jobs },
  { key: "ojobsite", label: "Operating jobs on site, each year", tip: "Of the operating jobs, those on site: JEDI's on-site effect alone. Source: NLR's JEDI models.", figure: "o:jobs:onsite", fmt: jobs },
  { key: "cearn", label: "Construction earnings", tip: "Wages, salaries and benefits of those jobs over the build, in 2025 dollars.", figure: "c:earnings:total", fmt: usd },
  { key: "oearn", label: "Operating earnings, each year", tip: "Wages, salaries and benefits of the operating jobs each year, in 2025 dollars.", figure: "o:earnings:total", fmt: usd },
  { key: "cout", label: "Construction output", tip: "The value of all the goods and services produced in the state because of the build: JEDI's widest measure, in 2025 dollars.", figure: "c:output:total", fmt: usd },
  { key: "oout", label: "Operating output, each year", tip: "The same measure for each year the plant runs.", figure: "o:output:total", fmt: usd },
  { key: "prop1", label: "Property tax, first operating year", tip: "From the state's statute where one is held, else the reader's own rate where typed; land is not included.",
    tipFor: (x, P) => (["a", "b"] as View[]).map((p) => {
      const rules = (P.property.states[x[p].state]?.rules ?? []).filter((r) => r.technologies.includes(x[p].tech) && r.tip);
      // fault 23: each rule's words open with its state's name, so the scenario's letter alone leads them
      return `${p.toUpperCase()}: ${rules.length ? rules.map((r) => r.tip).join(" ") : `${stateName(x[p].state)}: no statute is held for this technology; the reader's own rate, where typed.`}`;
    }).join(" "), figure: "y1:property", fmt: usd,
    why: (r) => (r.property.held ? null : r.property.note) },
  { key: "propl", label: "Property tax over the life", tip: "Every operating year added, in 2025 dollars.", figure: "sum:property", fmt: usd, why: (r) => (r.property.held ? null : r.property.note) },
  { key: "sales", label: "Sales and use tax", tip: "On the taxable share of the construction spending at the state and average local rate, spread over the build.", figure: "sum:sales", fmt: usd,
    why: (r) => (r.sales.held ? null : r.sales.note) },
  // the sales and use tax in its two parts (decided by chain 795 on 29 November 2026)
  { key: "salesst", label: "Sales and use tax, the state's part", tip: "Of the sales and use tax, the part at the state's own rate (the Tax Foundation's table, 2026), no more than the rate typed. Source: Tax Foundation, State and Local Sales Tax Rates, Midyear 2026.", figure: "split:state", fmt: usd,
    why: (r) => (r.sales.held ? null : r.sales.note) },
  { key: "saleslo", label: "Sales and use tax, at the average local rate", tip: "The rest of the sales and use tax: at the state's population-weighted average local rate, a statewide average and no county's own rate; the project's locality may charge another. Source: Tax Foundation, State and Local Sales Tax Rates, Midyear 2026.", figure: "split:local", fmt: usd,
    why: (r) => (r.sales.held ? null : r.sales.note) },
  { key: "income", label: "State income tax over the life", tip: "Each job taxed as one single filer on the average earnings, by the state's 2026 brackets, every year of the build and the operation.", figure: "sum:income", fmt: usd },
  { key: "sev", label: "Severance, each year", tip: "On the gas a gas plant burns that is produced in the state, by /severance's rules (Texas, Louisiana, New Mexico). New Mexico's ad valorem production tax is by district and no district is given here: it is counted at the statewide average the Legislative Finance Committee prints, 0.88 percent of value (Severance Taxes and the Permanent Fund, 6 October 2022, page 3); on /severance the district is the reader's to pick.", figure: "y1:severance", fmt: usd,
    why: (r) => (r.severance.held ? null : r.severance.note) },
  { key: "pvtax", label: "Taxes, present value", tip: "Property, sales, income and severance taxes, each year discounted to the first construction year at the scenario's real rate. A tax not held adds nothing; where nothing but zeros is left, the cell reads not held.", figure: "pv:taxes", fmt: usd,
    why: (r) => (r.pv.taxes === null ? "not held: every tax of this case is either not held or a true zero, so no sum is given" : null) },
  { key: "pvearn", label: "Earnings, present value", tip: "Every year's earnings discounted the same way.", figure: "pv:earnings", fmt: usd },
];

/** Chain 1010, IMP-11: under a construction row's job-years, a build longer than a year said as jobs a year (the model
 *  spreads construction evenly over its years; a datacenter holds its workers on site in every construction year) */
const CONSTRUCTION_ROWS = new Set(["cjobs", "cjobsite"]);
function perYear(key: string, v: number, build: number): ReactNode {
  if (!CONSTRUCTION_ROWS.has(key) || !(build > 1) || !(v > 0)) return null;
  return <span className="block whitespace-normal text-xs italic text-muted" data-per-year={v / build} data-build-years={build}>about {jobs(v / build)} a year for {plain(build, 0)} years</span>;
}

/** Chain 1010, IMP-09: what share of a plant's earnings the income tax is worked on (lib/forecast.ts, wageShare). JEDI's
 *  earnings hold benefits; until a publisher's share of wages is typed (data/forecast/earnings_wages.json) the whole is taxed. */
function wagesWords(P: Params): string {
  const s = wageShare(P);
  return s < 1
    ? `The tax is worked on ${plain(s * 100, 1)} percent of the earnings, the share of wages and salaries in wages, salaries and benefits${P.wages?.source ? ` (${P.wages.source})` : ""}.`
    : "The earnings are wages, salaries and benefits, and the tax is worked on the whole of them; benefits are not all taxed as wages, so this is an upper reading.";
}

/** The income tax row's words for a state whose figure is not the table's (Arizona's standard deduction), each state once */
function incomeWords(states: string[], P: Params): string {
  return [...new Set(states)].map((s) => P.income.states[s]?.tip).filter(Boolean).map((t) => ` ${t}`).join("");
}

/** Chain 1010, IMP-01 (29 December 2026): under a picked plant's name. The plant is in a county, and every figure of the
 *  page is the state's: JEDI's effects are statewide, and the tax rates are the state's and its average local rate. */
const WHOLE_STATE = "All figures: the whole state, not the county.";

/** Chain 1010, IMP-05 (29 December 2026): a Virginia datacenter's operating jobs if half of the jobs on site are
 *  contractors (JLARC, Data Centers in Virginia 2024: about half of a datacenter's workers are), so that the state's
 *  ratios, which are per direct job, apply to half of them: half of the cell's figure. Null for any other scenario. */
function halfContractors(s: { dc: boolean; x: { state: string }; r: unknown }): number | null {
  if (!s.dc || s.x.state.toLowerCase() !== "va") return null;
  const r = s.r as DcResult;
  if (!r.ok || !r.chain.held) return null;
  const v = dcStat(r, "o:jobs:total");
  return v === null ? null : v / 2;
}

/** Chain 1010, IMP-02 and IMP-05: the words the operating jobs row's hover adds for a wind plant (the states whose
 *  property tax JEDI's wind model spends by default, counted from its own defaults) and for a Virginia datacenter */
function ojobsWords(vs: { p: View; dc: boolean; tech: string; state: string; half: number | null }[]): ReactNode {
  const wind = vs.filter((v) => !v.dc && v.tech === "land_based_wind");
  const w = wind.length ? windPropertyTax() : null;
  return (
    <>
      {w ? <span data-wind-property-tax={`${w.withTax}|${w.none}`}> For a wind plant: {w.words}{wind.map((v) => ` ${v.p.toUpperCase()}: ${windPropertyTax(v.state).here}`).join("")} The model&apos;s own words for a place where it holds no taxes per MW: &quot;{w.quote}&quot;. Source: <a href={w.url}>NLR, JEDI Land-based Wind Model, its default data</a>.</span> : null}
      {vs.map((v) => (v.half === null ? null : <span key={v.p} data-contractors-half={v.half}> {v.p.toUpperCase()}: {jobs(v.half)} if half of the jobs on site are contractors, as the state&apos;s auditor found.</span>))}
    </>
  );
}

function scenarioWords(x: Inputs): string {
  return `${TECHS.find((t) => t.key === x.tech)?.label}, ${stateName(x.state)}, ${plain(x.mw, 1)} MW`;
}

// ---- chain 740: the datacenter's cells of the A and B table ----------------------------------------------------------
/** Each plant line's figure for a datacenter (null: the line does not apply to a datacenter, said in the cell's hover) */
const DC_FIGURE: Record<string, string | null> = { cjobs: "c:jobs:total", ojobs: "o:jobs:total", cjobsite: "c:jobs:onsite", ojobsite: "o:jobs:onsite", cearn: "c:earnings:total", oearn: "o:earnings:total",
  cout: null, oout: null, prop1: "y1:property", propl: "sum:property", sales: "sum:sales", income: "sum:income", sev: null, pvtax: "pv:taxes", pvearn: "pv:earnings" };
/** The words added to a plant line's hover when a scenario is a datacenter */
const DC_TIP: Record<string, string> = {
  cjobs: "For a datacenter: the construction workers on site each construction year times the years (an announced peak held in every year, an upper reading), and in Virginia, Georgia and Minnesota the supply chain and induced ratios of the state's own published study (JLARC, 2024; the Carl Vinson Institute for Georgia's auditor and Minnesota's Legislative Budget Office, 2025); elsewhere on site only.",
  ojobs: "For a datacenter: the permanent jobs on site, and in Virginia, Georgia and Minnesota the supply chain and induced ratios of the state's own published study (JLARC, 2024; the Carl Vinson Institute for Georgia's auditor and Minnesota's Legislative Budget Office, 2025); elsewhere on site only.",
  cjobsite: "For a datacenter: the construction workers on site each construction year times the years (an announced peak held in every year, an upper reading), without any supply chain or induced jobs.",
  ojobsite: "For a datacenter: the permanent jobs on site, without any supply chain or induced jobs.",
  cearn: "For a datacenter: the construction workers times Census CBP's payroll per job of nonresidential building and specialty trades in the state.",
  oearn: "For a datacenter: the permanent jobs times Census CBP's payroll per job of NAICS 518210 in the state.",
  cout: "Not computed for a datacenter: no public model gives its output.", oout: "Not computed for a datacenter.",
  prop1: "For a datacenter: the building and the equipment at their cost, assessed by the state's rule where read, times the reader's rates.",
  propl: "For a datacenter: every operating year added, the equipment bought again every refresh cycle.",
  sales: "For a datacenter: paid, after the state's datacenter exemption where the project meets its thresholds; on the equipment (bought again every refresh cycle) and the building's taxable share where given.",
  pvtax: "For a datacenter: property, sales and use paid, income and electricity taxes, state and local together: the property tax is the locality's, the income tax the state's, and the sales tax both (the state's rate and the average local rate). It is tax revenue, not a net fiscal effect: no cost of the public services the project uses is netted.",
};
type DcLine = { key: string; label: string; tip: string; figure: string; why: (r: DcResult) => string | null };
const DC_LINES: DcLine[] = [
  { key: "dcbefore", label: "Sales and use tax before the exemption", tip: "A datacenter's equipment purchases (and the building's taxable share where given) at the state and average local rate, before any exemption, over the life.", figure: "sum:salesbefore", why: () => null },
  { key: "dcforgone", label: "Sales and use tax forgone by the exemption", tip: "The tax the state's datacenter exemption forgoes over the life, where the project meets the statute's thresholds: the statute's cost, stated as such.", figure: "sum:forgone",
    why: (r) => (r.exemption.held ? null : r.exemption.note) },
  { key: "dcpropb", label: "Property tax on the building, first operating year", tip: "The building and site at their cost, assessed by the state's rule where read, times the reader's rate, less any abatement.", figure: "y1:propb", why: (r) => (r.years.some((y) => y.propb !== null) ? null : "the building's rate is not given") },
  { key: "dcprope", label: "Property tax on the equipment, first operating year", tip: "The equipment at its cost (bought again every refresh cycle), assessed by the state's rule where read, times the reader's rate, less any abatement.", figure: "y1:prope", why: (r) => (r.years.some((y) => y.prope !== null) ? null : "the equipment's rate is not given") },
  { key: "dcelec", label: "Tax on the electricity bought, each year", tip: "By the state's tax per kWh where one is read (Virginia's consumption tax, Illinois' electricity excise tax, Ohio's kilowatt-hour tax), on the MWh the reader gives.", figure: "y1:elec", why: (r) => (r.elec.held ? null : r.elec.note) },
];
function dcWords(x: DcInputs): string { return `Datacenter, ${stateName(x.state)}, ${plain(x.mw, 1)} MW`; }
/** Session 10821 (window F's I2): the taxes a datacenter's total leaves out in this run. Session 11404 (chain 770's audit,
 *  finding 2): also the building's sales tax where its taxable share is not given, and the income tax of supply chain and
 *  induced jobs where no state study is held (every state but Virginia, Georgia and Minnesota). */
type LeftOut = { key: string; words: string };
function dcLeftOut(r: DcResult, x: DcInputs): LeftOut[] {
  const out: LeftOut[] = [];
  if (!r.years.some((y) => y.property !== null)) out.push({ key: "property", words: "property tax" });
  if (!r.elec.held) out.push({ key: "electricity", words: "electricity tax" });
  if (x.matshare === null) out.push({ key: "building_sales", words: "the building's sales tax" });
  if (!r.chain.held && r.sums.income > 0) out.push({ key: "chain", words: "supply chain and induced income tax" });
  return out;
}
const orList = (w: string[]) => (w.length < 2 ? w.join("") : `${w.slice(0, -1).join(", ")} or ${w[w.length - 1]}`);
/** the A and B lines whose datacenter figure is on site only where no state study is held */
const DC_ONSITE = new Set(["cjobs", "ojobs", "cearn", "oearn", "income", "pvearn"]);
function dcWhy(r: DcResult, key: string): string | null {
  if (key === "prop1" || key === "propl") return r.property.held ? null : r.property.note;
  if (key === "cout" || key === "oout") return "not computed for a datacenter";
  if (key === "salesst" || key === "saleslo") return "not computed for a datacenter: its sales and use tax is the one figure of the row above";
  if (key === "sev") return "a datacenter burns no gas";
  return null;
}

function Compare({ sc, names, dcNames, P, P2 }: { sc: Record<View, Scn>; names: Record<View, Planned | null>; dcNames: Record<View, DcProject | null>; P: Params; P2: DcParams }) {
  const views: View[] = ["a", "b"];
  const anyDc = sc.a.dc || sc.b.dc;
  // the plant table as it stood for two plants; a datacenter's cells by its own figures (chain 740)
  const x = { a: sc.a.x, b: sc.b.x } as Record<View, Inputs>;
  const r = { a: sc.a.r, b: sc.b.r } as Record<View, Result>;
  const dcCellOf = (p: View, key: string, figure: string | null, cls: string) => {
    const s = sc[p];
    if (!s.dc) return null;
    if (!s.r.ok) return <td key={p} className={`${cls} italic text-muted`} data-cell={`${p}|${key}`}><span className="cursor-help border-b border-dotted border-muted" title={s.r.why}>no figure</span></td>;
    // session 10808: the tax forgone is a figure only where an exemption applies or the scenario turned it off; where no
    // exemption is read it is not held, and where one is read but the project falls short (or it is an approval) it is none
    if (key === "dcforgone" && !(s.r.exemption.eligible)) {
      // session 10821 (window F's I3): relief held as words only is not held, as a state with none read; "none" is kept
      // for a rule the project falls short of
      const words = !!P2.rules.states[s.x.state]?.sales_exemption?.discretionary;
      const word = s.r.exemption.held && !words ? "none" : "not held";
      return <td key={p} className={`${cls} italic text-muted`} data-cell={`${p}|${key}`}><span className="cursor-help border-b border-dotted border-muted" title={DC_UNREAD_EXEMPTION[s.x.state] ?? s.r.exemption.note}>{word}</span></td>;
    }
    const v = figure === null ? null : dcStat(s.r, figure);
    if (v === null) {
      const why = dcWhy(s.r, key) ?? DC_LINES.find((l) => l.key === key)?.why(s.r) ?? "not held";
      return <td key={p} className={`${cls} italic text-muted`} data-cell={`${p}|${key}`}><span className="cursor-help border-b border-dotted border-muted" title={why}>{key === "sev" ? "none" : "not held"}</span></td>;
    }
    const left = key === "pvtax" ? dcLeftOut(s.r, s.x) : [];
    const onsite = DC_ONSITE.has(key) && !s.r.chain.held && v !== 0;  // a state with no income tax: 0 whatever the effects
    // session 11404 (chain 770's audit, finding 1): where no exemption rule is held (none read, or held as words only), the
    // sales tax is before any exemption, and the cell says so rather than read as the tax paid
    // chain 1010, IMP-04: the total under it adds that same tax, so it carries the same words whenever the sales cell does
    const before = (key === "sales" || key === "pvtax") && (!s.r.exemption.held || !!P2.rules.states[s.x.state]?.sales_exemption?.discretionary);
    return <td key={p} className={cls} data-cell={`${p}|${key}`}><Num check={`${dcKey(s.x)}|${figure}`} raw={v}>{dcDisplay(figure!, v)}</Num>
      {perYear(key, v, s.x.build)}
      {left.length ? <span className="block whitespace-normal text-xs italic text-muted" data-left-out={left.map((l) => l.key).join(",")}>without {orList(left.map((l) => l.words))}</span> : null}
      {onsite ? <span className="block whitespace-normal text-xs italic text-muted" data-onsite-only="1" title={s.r.chain.note}>on site only</span> : null}
      {before ? <span className="block whitespace-normal text-xs italic text-muted" data-before-exemption="1" title={DC_UNREAD_EXEMPTION[s.x.state] ?? s.r.exemption.note}>before any exemption</span> : null}</td>;
  };
  const dcPropTip = (p: View) => { const s = sc[p]; return s.dc ? `${p.toUpperCase()}: ${P2.rules.states[s.x.state]?.property?.tip ?? `${stateName(s.x.state)}: no rule for a datacenter's property is read; the reader's own rates, where typed.`}` : null; };
  return (
    <section data-compare="1">
      <h2 className="mb-2 text-lg font-semibold">A and B</h2>
      <div>
        <table className="block w-full border-collapse text-left text-sm tabular-nums sm:table sm:table-fixed" data-compare-table="1">
          <caption className="sr-only">Scenarios A and B</caption>
          <thead className="block sm:table-header-group">
            <tr className="grid grid-cols-2 bg-accent align-top text-white sm:table-row">
              <th scope="col" className="col-span-2 px-3 py-1.5 font-normal sm:table-cell sm:w-[34%]">Figure</th>
              {views.map((p) => (
                <th key={p} scope="col" className="px-3 py-1.5 text-right font-normal sm:table-cell" data-head={p}>
                  <span className="font-semibold">{p.toUpperCase()}</span>
                  <span className="block text-xs opacity-90">{sc[p].dc ? dcWords(sc[p].x as DcInputs) : scenarioWords(x[p])}</span>
                  {names[p] ? <span className="block text-xs opacity-90" data-project={names[p]!.id}>{names[p]!.name}{countyWords(names[p]!.county) ? `, ${countyWords(names[p]!.county)}` : ""}<span className="block" data-whole-state="head">{WHOLE_STATE}</span></span> : null}
                  {dcNames[p] ? <span className="block text-xs opacity-90" data-project={dcNames[p]!.id}>{dcNames[p]!.name}{dcNames[p]!.where ? `, ${dcNames[p]!.where}` : ""}</span> : null}
                  <span className="block text-xs opacity-90">rate {plain(x[p].rate)}%, {x[p].start} to {x[p].start + x[p].build + x[p].life - 1}</span>
                </th>
              ))}
            </tr>
          </thead>
          <tbody className="block sm:table-row-group">
            {LINES.map((l) => (
              <tr key={l.key} className="grid grid-cols-2 border-b border-rule align-top sm:table-row" data-row={l.key}>
                <th scope="row" className="col-span-2 px-3 pb-0 pt-1.5 font-normal sm:table-cell sm:pb-1.5">{l.label}<Tip id={`l-${l.key}`} label={l.label}>{
                  !anyDc ? (l.tipFor ? `${l.tip} ${l.tipFor(x, P)}` : l.tip)
                    : `${l.tip}${l.key === "prop1" ? ` ${views.map((p) => dcPropTip(p) ?? (l.tipFor ? l.tipFor({ a: x[p], b: x[p] }, P).split(" B: ")[0].replace(/^A: /, `${p.toUpperCase()}: `) : "")).join(" ")}` : ""}${DC_TIP[l.key] ? ` ${DC_TIP[l.key]}` : ""}${l.key === "pvtax" ? views.map((p) => { const s = sc[p]; if (!s.dc || !s.r.ok) return ""; const left = dcLeftOut(s.r, s.x as DcInputs); return left.length ? ` ${p.toUpperCase()} leaves out ${left.map((l) => l.words).join(" and ")} (not held in this run).` : ""; }).join("") : ""}`
                }{l.key === "income" && views.some((p) => !sc[p].dc) ? <span data-wages-share={wageShare(P)}> {anyDc ? `For a plant: ${wagesWords(P).replace(/^T/, "t")}` : wagesWords(P)}</span> : null}{l.key === "income" ? incomeWords(views.map((p) => sc[p].x.state), P) : ""}{l.key === "ojobs" ? ojobsWords(views.map((p) => ({ p, dc: sc[p].dc, tech: x[p].tech, state: sc[p].x.state, half: halfContractors(sc[p]) }))) : null}</Tip></th>
                {views.map((p) => {
                  const res = r[p];
                  const cls = "px-3 py-1.5 text-right sm:table-cell";
                  if (sc[p].dc) return dcCellOf(p, l.key, DC_FIGURE[l.key] ?? null, cls);
                  if (!res.ok) return <td key={p} className={`${cls} italic text-muted`} data-cell={`${p}|${l.key}`}><span className="cursor-help border-b border-dotted border-muted" title={res.why}>no figure</span></td>;
                  const v = stat(res, l.figure);
                  const why = l.why?.(res, x[p]) ?? null;
                  // fault 11: a short word in the cell, the reason in its hover (a long reason widened the table past its column)
                  if (v === null) return <td key={p} className={`${cls} italic text-muted`} data-cell={`${p}|${l.key}`}><span className="cursor-help border-b border-dotted border-muted" title={why ?? "not held"}>{l.key === "sev" && x[p].tech !== "natural_gas" ? "none" : "not held"}</span></td>;
                  // chain 1010, IMP-03: a Texas plant's sales tax is before the state's exemption of generating equipment (no
                  // exempt share is held), and the cell and the total that adds it say so while the exemption field is at 0
                  const before = (l.key === "sales" || l.key === "pvtax") && v !== 0 ? salesBefore(x[p].tech, x[p].state, x[p].exempt) : null;
                  return <td key={p} className={cls} data-cell={`${p}|${l.key}`}><Num check={`${inputsKey(x[p])}|${l.figure}`} raw={v}>{displayOf(l.figure, v)}</Num>
                    {perYear(l.key, v, x[p].build)}
                    {before && l.key === "sales" ? <span className="block whitespace-normal text-xs italic text-muted" data-before-exemption="plant" title={before.tip}>{before.words}</span> : null}
                    {/* session 30033 (row C990-17): a plant's total said nothing of the tax it leaves out; the datacenter's cell did */}
                    {l.key === "pvtax" && !res.property.held ? <span className="block whitespace-normal text-xs italic text-muted" data-left-out="property" title="Property tax is not included: its rates are each locality's. Type the locality's own rate to add it.">without property tax</span> : null}
                    {before && l.key === "pvtax" ? <span className="block whitespace-normal text-xs italic text-muted" data-before-exemption="plant" title={before.tip}>{before.words}</span> : null}</td>;
                })}
              </tr>
            ))}
            {anyDc ? DC_LINES.map((l) => (
              <tr key={l.key} className="grid grid-cols-2 border-b border-rule align-top sm:table-row" data-row={l.key}>
                <th scope="row" className="col-span-2 px-3 pb-0 pt-1.5 font-normal sm:table-cell sm:pb-1.5">{l.label}<Tip id={`l-${l.key}`} label={l.label}>{`${l.tip}${l.key === "dcforgone" ? ` ${views.map((p) => { const s = sc[p]; return s.dc ? `${p.toUpperCase()}: ${P2.rules.states[s.x.state]?.sales_exemption?.tip ?? DC_UNREAD_EXEMPTION[s.x.state] ?? `${stateName(s.x.state)}: no datacenter exemption is read.`}` : ""; }).join(" ")}` : ""}`}</Tip></th>
                {views.map((p) => {
                  const cls = "px-3 py-1.5 text-right sm:table-cell";
                  if (sc[p].dc) return dcCellOf(p, l.key, l.figure, cls);
                  return <td key={p} className={`${cls} italic text-muted`} data-cell={`${p}|${l.key}`}><span className="cursor-help border-b border-dotted border-muted" title="a datacenter's line: this scenario is a plant">none</span></td>;
                })}
              </tr>
            )) : null}
          </tbody>
        </table>
      </div>
    </section>
  );
}

// ---- the scenario in view, by year -----------------------------------------------------------------------------------
function Years({ x, r, view }: { x: Inputs; r: Result; view: View }) {
  const [open, setOpen] = useState(false);  // fault 18: the fold's state only; its rows are always drawn, so check-values reads them
  if (!r.ok) return <p className="text-sm text-muted">Scenario {view.toUpperCase()} has no figure: {r.why}.</p>;
  const cats = r.years.map((y) => ({ label: String(y.year), sub: y.phase === "construction" ? "build" : undefined }));
  const val = (f: (i: number) => number | null) => r.years.map((_, i) => f(i));
  // fault 9: a tax held for the scenario is 0 in the years it does not fall (sales after the build, property during it);
  // a tax not held at all is left out of the chart, not drawn as "not held" in every year; fault 17: a property tax held
  // for some years (an agreement, an exemption) is drawn for them
  const prop = val((i) => (r.years[i].phase === "construction" ? 0 : r.years[i].property)), sales = val((i) => r.years[i].sales ?? 0), inc = val((i) => r.years[i].income), sev = val((i) => r.years[i].severance ?? 0);
  const taxSeries = [
    ...(r.years.some((y) => y.property !== null) ? [{ name: "Property", color: "var(--color-year-1)", values: prop }] : []),
    ...(r.sales.held ? [{ name: "Sales and use", color: "var(--color-year-2)", values: sales }] : []),
    { name: "Income", color: "var(--color-year-3)", values: inc },
    ...(r.severance.held ? [{ name: "Severance", color: "var(--color-year-4)", values: sev }] : []),
  ];
  const short = (v: number) => usd(v).replace(/^USD /, "");  // fault 10: the chart writes its unit itself
  const say = (i: number) => { const y = r.years[i]; return `${y.year} (${y.phase}): property ${y.property === null ? "not held" : usd(y.property)}, sales ${y.sales === null ? "none" : usd(y.sales)}, income ${usd(y.income)}${x.tech === "natural_gas" ? `, severance ${y.severance === null ? "not held" : usd(y.severance)}` : ""}`; };
  const jobsSays = (i: number) => { const y = r.years[i]; return `${y.year} (${y.phase}): ${jobs(y.jobs.total)} jobs (on site ${jobs(y.jobs.onsite)}, supply chain ${jobs(y.jobs.supply_chain)}, induced ${jobs(y.jobs.induced)})`; };
  const key = inputsKey(x);
  // session 4220 (the county assessor's read): the year's MWh where a production tax rests on it, the taxable value
  // where a valuation or the reader's own rate taxes one
  const hasMwh = r.years.some((y) => y.mwh !== null) && r.property.production;  // fault 20: by the rule's kind, not its id
  const hasValue = r.years.some((y) => y.value !== null);
  return (
    <section data-years={view}>
      <h2 className="mb-2 text-lg font-semibold">Scenario {view.toUpperCase()} by year</h2>
      <div className="space-y-6">
        <SeriesChart id={`tax-${view}`} title="Taxes by year" unit="USD (2025)" kind="stacked" scale="linear" fmt={short}
          categories={cats} series={taxSeries} says={say}
          tip={<Tip id={`tax-${view}`} label="taxes by year">Each year&apos;s property, sales and use, income and (for a gas plant) severance taxes of the scenario in view, in 2025 dollars. A tax not held for this state and technology is left out.</Tip>} />
        <SeriesChart id={`jobs-${view}`} title="Jobs by year" unit="jobs" kind="stacked" scale="linear" fmt={(v) => jobs(v)}
          categories={cats}
          series={[
            { name: "On site", color: "var(--color-accent)", values: val((i) => r.years[i].jobs.onsite) },
            { name: "Supply chain", color: "var(--color-ink)", values: val((i) => r.years[i].jobs.supply_chain) },
            { name: "Induced", color: "var(--color-muted)", values: val((i) => r.years[i].jobs.induced) },
          ]}
          says={jobsSays}
          tip={<Tip id={`jobs-${view}`} label="jobs by year">Full-time jobs each year: the build&apos;s job-years spread evenly over its years, then each operating year&apos;s.</Tip>} />
        <details className="border-t border-rule" open={open} onToggle={(e) => setOpen((e.target as HTMLDetailsElement).open)} data-year-table={view}>
          <summary className="cursor-pointer py-2 text-sm font-semibold">Every year</summary>
          {(
            <div className="overflow-x-auto">
              <table className="w-full min-w-[640px] border-collapse text-left text-xs tabular-nums">
                <caption className="sr-only">Scenario {view.toUpperCase()} by year</caption>
                <thead><tr className="border-b border-rule">{["Year", "Phase", "Jobs", "Earnings", ...(hasMwh ? ["MWh"] : []), ...(hasValue ? ["Taxable value"] : []), "Property tax", "Sales tax", "Income tax", "Severance"].map((h) => <th key={h} scope="col" className="px-2 py-1 font-semibold">{h}</th>)}</tr></thead>
                <tbody>
                  {r.years.map((y) => (
                    <tr key={y.year} className="border-b border-rule">
                      <td className="px-2 py-1">{y.year}</td><td className="px-2 py-1">{y.phase}</td>
                      {(["jobs", "earnings", ...(hasMwh ? ["mwh"] : []), ...(hasValue ? ["value"] : []), "property", "sales", "income", "severance"] as const).map((sname) => {
                        const v = stat(r, `year:${y.year}:${sname}`);
                        return <td key={sname} className="px-2 py-1 text-right">{v === null ? <span className="text-muted">-</span> : <Num check={`${key}|year:${y.year}:${sname}`} raw={v}>{displayOf(`year:${y.year}:${sname}`, v)}</Num>}</td>;
                      })}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </details>
      </div>
    </section>
  );
}

// ---- the same project in other states (session 347's third question, kept) ---------------------------------------------
function OtherStates({ P, jedi, x, v, view, sev }: { P: Params; jedi: Packed; x: Inputs; v: Values; view: View; sev: (s: string, v: number, p: number) => number | null }) {
  // fault 14 (session 4222): the scenario in every state JEDI gives a figure for, from the scenario's values as the reader
  // set them and each state's own defaults for the rest (its capital cost, capacity factor, tax rates and exemptions); a
  // first version carried the scenario's own state's defaults everywhere (Minnesota's wind exemption gave every state none)
  const per = Object.keys(jedi).filter((k) => k.startsWith(`${x.tech}:`) && !k.endsWith(":us")).map((k) => {
    const st = k.split(":")[1];
    const ix = STATE_LIST.findIndex(([s]) => s === st);
    const res = run(resolve(P, { ...v, state: ix, proj: NaN }), unpack(jedi, x.tech, st), P, sev);
    return { k: st, name: stateName(st), ok: res.ok, c: res.construction.jobs, taxes: res.pv.taxes, prop: res.property.held };   // null: the taxes of the case are not held, as in the A and B table
  }).filter((v) => v.ok).sort((a, b) => b.c.total - a.c.total);
  if (per.length < 2) return null;
  const shown = per.filter((v, i) => i < 10 || i >= per.length - 5 || v.k === x.state);
  const rank = per.findIndex((v) => v.k === x.state) + 1;
  const taxSorted = [...per].sort((a, b) => (b.taxes ?? 0) - (a.taxes ?? 0));
  const byTax = taxSorted.filter((v, i) => i < 10 || i >= taxSorted.length - 5 || v.k === x.state);
  return (
    <section data-state-chart={view}>
      <h2 className="mb-2 text-lg font-semibold">Scenario {view.toUpperCase()} in other states<Tip id="states" label="other states">The scenario in each state: every input the scenario sets, and each state&apos;s own default for the rest (its capital cost, capacity factor, tax rates and exemptions), with that state&apos;s JEDI multipliers and JEDI&apos;s default cost there: construction job-years. {rank > 0 ? `${stateName(x.state)} is ${rank} of ${per.length}.` : ""} The ten states with the most, the scenario&apos;s own and the five with the fewest; the chart&apos;s table holds them.</Tip></h2>
      <StateChart id={`states-${view}`} unit="job-years" highlight={x.state}
        categories={shown.map((v) => v.name)} keys={shown.map((v) => v.k)}
        onsite={shown.map((v) => v.c.onsite)} supply={shown.map((v) => v.c.supply_chain)} induced={shown.map((v) => v.c.induced)} />
      <div className="mt-6" data-state-taxes={view}>
        <SeriesChart id={`state-taxes-${view}`} title="Taxes, present value, in other states" unit="USD (2025)" kind="stacked" scale="linear"
          fmt={(v) => usd(v).replace(/^USD /, "")}
          categories={byTax.map((v) => ({ label: v.name, sub: v.k === x.state ? "yours" : undefined }))}
          series={[{ name: "Taxes, present value", color: "var(--color-accent)", values: byTax.map((v) => v.taxes) }]}
          nullFigure="not held"
          saysOnCard
          says={(i) => `${byTax[i].name}: ${byTax[i].taxes === null ? "not held, every tax is either not held or a true zero" : usd(byTax[i].taxes!)}${byTax[i].prop ? " (a property tax statute is held)" : " (no property tax rule held: sales and income tax only)"}`}
          tip={<Tip id={`state-taxes-${view}`} label="taxes in other states">The scenario&apos;s property, sales and use, income and severance taxes in each state, discounted at its rate: every input the scenario sets, and each state&apos;s own rules, rates, exemptions and default cost for the rest. A state without a held property tax statute shows its sales and income taxes only, so the bars are not like for like there: the hover says which. A state where nothing but zeros is left reads not held and has no bar. The ten states with the most, the scenario&apos;s own and the five with the fewest.</Tip>} />
      </div>
    </section>
  );
}

// ---- the run's files -------------------------------------------------------------------------------------------------
function save(name: string, text: string, type: string) {
  const url = URL.createObjectURL(new Blob([text], { type }));
  const a = document.createElement("a");
  a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
/** Chain 740: the run's files when a scenario is a datacenter (lib/dcfiles.ts); a plant scenario's rows as the plant CSV writes them */
function DcDownloads({ P2, sc }: { P2: DcParams; sc: Record<View, Scn> }) {
  const btn = "border border-accent bg-white px-3 py-1 text-sm text-accent";
  const files = () => Object.fromEntries((["a", "b"] as View[]).map((p) => {
    const s = sc[p];
    if (s.dc) return [p, { dc: true as const, x: s.x, r: s.r }];
    const header = csvOf({ a: s.x, b: s.x }, { a: s.r, b: s.r }).split("\n");
    const cols = header.find((l) => l.startsWith("scenario,")) ?? "";
    return [p, { dc: false as const, inputs: s.x, csvRows: [cols, ...header.filter((l) => l.startsWith("A,")).map((l) => `${p.toUpperCase()}${l.slice(1)}`)] }];
  })) as Record<View, Parameters<typeof dcCsv>[0]["a"]>;
  return (
    <section data-downloads="1">
      <h2 className="mb-2 text-lg font-semibold">This run<Tip id="downloads" label="the run's files">The CSV holds both scenarios year by year (a plant scenario in the plant&apos;s columns). The Python script and the Stata do-file recompute each datacenter scenario from the inputs and parameters they carry, and check their totals against the tool&apos;s; a plant scenario&apos;s scripts are the plant download&apos;s, offered when both scenarios are plants.</Tip></h2>
      <div className="flex flex-wrap gap-2">
        <button type="button" className={btn} data-download="csv" onClick={() => save("erw_local_impact_run.csv", dcCsv(files()), "text/csv")}>CSV</button>
        <button type="button" className={btn} data-download="py" onClick={() => save("erw_local_impact_datacenter.py", dcPython(P2, files()), "text/x-python")}>Python</button>
        <button type="button" className={btn} data-download="do" onClick={() => save("erw_local_impact_datacenter.do", dcStata(P2, files()), "text/plain")}>Stata</button>
      </div>
    </section>
  );
}

function Downloads({ P, x, r, jedi }: { P: Params; x: Record<View, Inputs>; r: Record<View, Result>; jedi: Packed }) {
  const btn = "border border-accent bg-white px-3 py-1 text-sm text-accent";
  const rows = { a: unpack(jedi, x.a.tech, x.a.state), b: unpack(jedi, x.b.tech, x.b.state) };
  return (
    <section data-downloads="1">
      <h2 className="mb-2 text-lg font-semibold">This run<Tip id="downloads" label="the run's files">The CSV holds both scenarios year by year. The Python script and the Stata do-file recompute both from the inputs and parameters they carry, and check their totals against the CSV's.</Tip></h2>
      <div className="flex flex-wrap gap-2">
        <button type="button" className={btn} data-download="csv" onClick={() => save("erw_local_impact_run.csv", csvOf(x, r), "text/csv")}>CSV</button>
        <button type="button" className={btn} data-download="py" onClick={() => save("erw_local_impact_run.py", pythonOf(P, x, rows, r), "text/x-python")}>Python</button>
        <button type="button" className={btn} data-download="do" onClick={() => save("erw_local_impact_run.do", stataOf(P, x, rows, r), "text/plain")}>Stata</button>
      </div>
    </section>
  );
}

