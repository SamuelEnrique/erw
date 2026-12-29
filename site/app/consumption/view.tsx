import { Term } from "@/components/Term";
import { Cite } from "@/components/Cite";
import { NoData } from "@/components/NoData";
import { Num } from "@/components/Num";
import { Section } from "@/components/Section";
import { series, type SeriesRow } from "@/lib/data";
import { count, price } from "@/lib/format";
import { STATES } from "@/lib/regions";
import { attempt } from "@/lib/supabase";
import { scrollRegion } from "@/lib/cells";   // session 1587: the states table reachable by keyboard (AccessLint)
import { Hint } from "@/components/demand/Hint";   // session 7543: the page's own hover placeholder, as the other two views use it
import { rankTogether, type Pair } from "@/lib/consumptionrank";   // chain 1010 (BIL-03)

// Session 239: the consumption view of /demand (lib/demandpage.ts, lib/tabs.ts). What /consumption drew is drawn here,
// block for block; the page (app/demand/page.tsx) carries the brand, the sheet, the tabs and the Related line, and
// /consumption redirects to the view.

const SALES = "eia_retail_sales_monthly";
const MER = "eia_sector_energy_consumption_monthly";
const SECTORS = [
  { id: "RES", label: "Residential" },
  { id: "COM", label: "Commercial" },
  { id: "IND", label: "Industrial" },
  { id: "TRA", label: "Transportation" },
];
const exact = (v: number) => (Number.isInteger(v) ? count(v) : price(v));
// session 7543 (the read of /demand, row 9): a year's sales in whole MWh. EIA gives million kWh to five decimals, so the
// connector's MWh carry hundredths ("4,122,912,131.80 MWh") that no reader uses; the raw value stays on the check key
const mwh = (v: number) => count(v);
// one decimal; a value that rounds to zero is written 0.0, never -0.0
const one = (v: number) => (Math.abs(v) < 0.05 ? "0.0" : v.toFixed(1));
const pct = (v: number | null) => (v === null ? "" : `${v >= 0.05 ? "+" : ""}${one(v)}%`);
const MER_ROWS = [
  { msn: "TEICBUS", label: "Industrial: total energy consumed" },
  { msn: "ESICBUS", label: "Industrial: electricity bought (retail sales)" },
  { msn: "NNICBUS", label: "Industrial: natural gas" },
  { msn: "TECCBUS", label: "Commercial: total energy consumed" },
  { msn: "ESCCBUS", label: "Commercial: electricity bought (retail sales)" },
];

/** The first day of the month `k` months before `ts` (an ISO month start). */
function monthsBack(ts: string, k: number): string {
  const d = new Date(ts);
  return new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() - k, 1)).toISOString().replace(/\.\d{3}Z$/, "Z");
}

type Window = { from: string; to: string }; // [from, to) as ISO month starts

/** Session 7543 (the read of /demand, row 11): the months of the two windows the table holds no row for, as a "no data"
 *  cell's hover, so a reader knows which month stops the 12-month total. */
export function missingWhy(rows: SeriesRow[], entity: string, cur: Window, prev: Window): string {
  const have = new Set(rows.filter((x) => x.entity === entity).map((x) => new Date(x.ts_utc).toISOString().slice(0, 7)));
  const gone: string[] = [];
  for (const w of [prev, cur]) for (let k = 0; k < 12; k++) { const m = monthsBack(w.to, 12 - k).slice(0, 7); if (!have.has(m)) gone.push(m); }
  return gone.length
    ? `${entity}: no row for ${gone.join(", ")} in ${SALES} as the site holds it, so no 12-month total is given.`
    : `${entity}: no 12-month total is given.`;
}

function total(rows: SeriesRow[], entity: string, w: Window, n: number) {
  // compare parsed times: Supabase writes "+00:00" where the window bounds write "Z"
  const f = Date.parse(w.from), t = Date.parse(w.to);
  const r = rows.filter((x) => x.entity === entity && Date.parse(x.ts_utc) >= f && Date.parse(x.ts_utc) < t);
  return r.length === n ? r.reduce((a, x) => a + x.value, 0) : null; // every month present, or no total
}

/** The two 12-month windows that the newest month of `rows` ends, with their labels; null when there is no row. */
function windowsOf(rows: SeriesRow[]) {
  const latest = rows.reduce((a, r) => (r.ts_utc > a ? r.ts_utc : a), "");  // one format within a table
  if (!latest) return null;
  const cur: Window = { from: monthsBack(latest, 11), to: monthsBack(latest, -1) };
  const prev: Window = { from: monthsBack(latest, 23), to: cur.from };
  return { latest, cur, prev, label: `${cur.from.slice(0, 7)} to ${latest.slice(0, 7)}`, prevLabel: `${prev.from.slice(0, 7)} to ${monthsBack(latest, 12).slice(0, 7)}` };
}

const entityOf = (st: string, sec: string) => `eia:retail_sales:${st}:${sec}`;
const esumKey = (st: string, sec: string, w: Window) => `series_esum|${SALES}|${entityOf(st, sec)}|retail_sales|${w.from}|${w.to}`;

/** Chain 1010 (BIL-03): where commercial plus industrial load is growing fastest. The states are ranked on the two
 *  classes added together (lib/consumptionrank.ts), each class stands beside the sum, and a sentence says why. Until
 *  then the view ranked each class alone, and a state whose sales EIA's estimate had moved from one class to the other
 *  led a list. The rows are the view's own (eia_retail_sales_monthly, retail_sales). */
export function Fastest({ rows }: { rows: SeriesRow[] }) {
  const w = windowsOf(rows);
  if (!w) return null;
  const pair = (st: string, sec: string): Pair => ({ a: total(rows, entityOf(st, sec), w.cur, 12), b: total(rows, entityOf(st, sec), w.prev, 12) });
  const ranked = rankTogether(Object.keys(STATES).filter((s) => s !== "US").map((st) => ({ st, com: pair(st, "COM"), ind: pair(st, "IND") })));
  const growth = (p: Pair) => (p.a !== null && p.b !== null && p.b > 0 ? (100 * (p.a - p.b)) / p.b : null);
  const cls = (st: string, sec: string, p: Pair) => (
    <td className="py-1 pr-3 text-right tabular-nums">
      <Num check={esumKey(st, sec, w.cur)} raw={p.a!}>
        {mwh(p.a!)}
      </Num>
      {growth(p) !== null ? ` (${pct(growth(p))})` : ""}
    </td>
  );
  return (
    <>
      <p className="mb-2 max-w-3xl text-sm" data-fastest-why="1">Added together, because EIA&apos;s estimate for the sellers it does not sample moves between the two classes.</p>
      <div className="overflow-x-auto" {...scrollRegion("Commercial plus industrial load growing fastest")}>{/* session 241: a table wider than a phone scrolls inside its own frame */}
        <table className="w-full border-collapse text-sm" data-fastest="together">
          <thead>
            <tr className="border-b border-rule text-left text-xs text-muted">
              <th className="py-1 pr-3 font-normal">State</th>
              <th className="py-1 pr-3 text-right font-normal">Commercial plus industrial, MWh, {w.label}</th>
              <th className="py-1 pr-3 text-right font-normal">Change</th>
              <th className="py-1 pr-3 text-right font-normal">Commercial, MWh (change)</th>
              <th className="py-1 pr-3 text-right font-normal">Industrial, MWh (change)</th>
            </tr>
          </thead>
          <tbody>
            {ranked.map((t) => (
              <tr key={t.st} className="border-b border-rule/60" data-fastest-state={t.st}>
                <td className="py-1 pr-3">{STATES[t.st]}</td>
                <td className="py-1 pr-3 text-right tabular-nums" title="The commercial and the industrial figures of this row, added before rounding">{mwh(t.a)}</td>
                <td className="py-1 pr-3 text-right tabular-nums">
                  {pct(t.growth)} ({t.change >= 0 ? "+" : ""}
                  {count(t.change)} MWh)
                </td>
                {cls(t.st, "COM", t.com)}
                {cls(t.st, "IND", t.ind)}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}

export async function ConsumptionView() {
  const [sales, mer] = await Promise.all([attempt(() => series(SALES, { variable: "retail_sales" })), attempt(() => series(MER, {}))]);
  if (!sales.ok) return <NoData what={SALES} reason={sales.reason} />;
  const rows = sales.data;
  const latest = rows.reduce((a, r) => (r.ts_utc > a ? r.ts_utc : a), "");  // one format within a table
  if (!latest) return <NoData what={SALES} reason="the table returned no rows" />;
  const cur: Window = { from: monthsBack(latest, 11), to: monthsBack(latest, -1) };
  const prev: Window = { from: monthsBack(latest, 23), to: cur.from };
  const label = `${cur.from.slice(0, 7)} to ${latest.slice(0, 7)}`;
  const prevLabel = `${prev.from.slice(0, 7)} to ${monthsBack(latest, 12).slice(0, 7)}`;
  const ent = (st: string, sec: string) => `eia:retail_sales:${st}:${sec}`;
  const states = Object.keys(STATES).filter((s) => s !== "US" && rows.some((r) => r.entity === ent(s, "ALL")));
  const stat = (st: string, sec: string) => {
    const a = total(rows, ent(st, sec), cur, 12);
    const b = total(rows, ent(st, sec), prev, 12);
    return { a, b, growth: a !== null && b !== null && b > 0 ? (100 * (a - b)) / b : null, change: a !== null && b !== null ? a - b : null };
  };
  const table = states.map((st) => ({ st, all: stat(st, "ALL"), by: Object.fromEntries(SECTORS.map((s) => [s.id, stat(st, s.id)])) }));
  // chain 1010 (BIL-03): the ranking that stood here took one class at a time; it is <Fastest> above, on the two added
  const us = { all: stat("US", "ALL"), by: Object.fromEntries(SECTORS.map((s) => [s.id, stat("US", s.id)])) };
  const esum = (st: string, sec: string, w: Window) => `series_esum|${SALES}|${ent(st, sec)}|retail_sales|${w.from}|${w.to}`;

  return (
    <>
      <h1 className="mb-1 text-3xl">Consumption by sector</h1>
      <p className="mb-2 max-w-3xl">
        Electricity sold to homes, businesses, industry and transport in every state, monthly to {latest.slice(0, 7)}, from <Term t="EIA" first />&apos;s monthly
        survey of utilities and retail sellers (Form EIA-861M).
      </p>
      {/* session 7543 (the read, row 10): the page standard puts explanations in hovers, never in grey text; the words are as they were */}
      <p className="mb-6 max-w-3xl text-sm" data-consumption-what="1">
        <Hint words="What is compared" why={`The sector shares, the change over the latest 12 months against the 12 before, and where industrial and commercial load is growing fastest. Sums of 12 months, so seasons cancel out. The latest month EIA has published is ${latest.slice(0, 7)}.`} />
      </p>

      <Section title="United States" id="us">
        {us.all.a === null ? (
          <NoData what="US retail sales" reason={`${SALES} lacks a month of ${label} for eia:retail_sales:US:ALL`} />
        ) : (
          <p className="text-sm">
            Retail sales, {label}:{" "}
            <Num check={esum("US", "ALL", cur)} raw={us.all.a}>
              {mwh(us.all.a)}
            </Num>{" "}
            MWh, {pct(us.all.growth)} on {prevLabel}.{" "}
            {SECTORS.map((s) => `${s.label} ${us.by[s.id].a !== null ? `${one((100 * us.by[s.id].a!) / us.all.a!)}%` : "no data"} (${pct(us.by[s.id].growth)})`).join("; ")}.
          </p>
        )}
        <Cite tables={[SALES]} note="Share of all-sector sales, and in brackets the change on the 12 months before" />
      </Section>

      <Section title="Where industrial and commercial load is growing fastest" id="fastest">
        <Fastest rows={rows} />
        <Cite tables={[SALES]} note={`Change: ${label} against ${prevLabel}. States that sold at least 1,000,000 MWh (1 TWh) to the two classes together in the earlier 12 months, so a small base does not lead; a state with a month of either class not held is not ranked. A sector is the class a utility bills a customer under, and customers move between classes, so one sector's growth can be another's loss: read it beside the state's other sectors and all-sector change in the table below. The months are EIA's estimates from its monthly sample of sellers, revised when the annual survey is in`} />
      </Section>

      <Section title="Sector shares and growth, by state" id="states">
        <div className="overflow-x-auto" {...scrollRegion("Sector shares and growth, by state")}>
          <table className="w-full border-collapse text-sm">
            <thead>
              <tr className="border-b border-rule text-left text-xs text-muted">
                <th className="py-1 pr-3 font-normal">State</th>
                <th className="py-1 pr-3 text-right font-normal">All sectors, MWh</th>
                <th className="py-1 pr-3 text-right font-normal">Change</th>
                {SECTORS.map((s) => (
                  <th key={s.id} className="py-1 pr-3 text-right font-normal">
                    {s.label}: share (change)
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {table.map((t) => (
                <tr key={t.st} className="border-b border-rule/60">
                  <td className="py-1 pr-3">{STATES[t.st]}</td>
                  <td className="py-1 pr-3 text-right tabular-nums">{t.all.a !== null ? mwh(t.all.a) : <span title={missingWhy(rows, ent(t.st, "ALL"), cur, prev)} data-no-data={`${t.st}|ALL`}>no data</span>}</td>
                  <td className="py-1 pr-3 text-right tabular-nums">{pct(t.all.growth)}</td>
                  {SECTORS.map((s) => {
                    const x = t.by[s.id];
                    return (
                      <td key={s.id} className="py-1 pr-3 text-right tabular-nums">
                        {!rows.some((r) => r.entity === ent(t.st, s.id))
                          ? ""
                          : x.a === null || !t.all.a
                            ? <span title={missingWhy(rows, ent(t.st, s.id), cur, prev)} data-no-data={`${t.st}|${s.id}`}>no data</span>
                            : `${one((100 * x.a) / t.all.a)}%${x.growth !== null ? ` (${pct(x.growth)})` : ""}`}
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="mt-1 text-sm" data-states-what="1">
          <Hint words="How to read the table" why={`Share of the state's all-sector retail sales over ${label}; in brackets, the change on ${prevLabel} (none where the earlier total is zero). "No data": EIA published no value for a month of the window, so no 12-month total is given. Blank: EIA reports no such sector for the state. Transportation is electric rail and transit; EIA counts it only in some states.`} />
        </p>
        <Cite tables={[SALES]} />
      </Section>

      <Section title="Industrial and commercial energy, all fuels (US)" id="mer">
        {!mer.ok ? (
          <NoData what={MER} reason={mer.reason} />
        ) : !mer.data.length ? (
          // session 7543 (the read, row 11): a read that answers with no rows said so, as the sales read does; it threw
          // ("Invalid time value") and took the whole view down with it
          <NoData what={MER} reason="the table returned no rows" />
        ) : (
          (() => {
            const ml = mer.data.reduce((a, r) => (r.ts_utc > a ? r.ts_utc : a), "");
            const mc: Window = { from: monthsBack(ml, 11), to: monthsBack(ml, -1) };
            const mp: Window = { from: monthsBack(ml, 23), to: mc.from };
            return (
              <>
                <div className="overflow-x-auto" {...scrollRegion("Industrial and commercial energy, all fuels")}>{/* session 241: a table wider than a phone scrolls inside its own frame */}
                <table className="w-full border-collapse text-sm">
                  <thead>
                    <tr className="border-b border-rule text-left text-xs text-muted">
                      <th className="py-1 pr-3 font-normal">Series (Monthly Energy Review)</th>
                      <th className="py-1 pr-3 text-right font-normal">TBtu, {mc.from.slice(0, 7)} to {ml.slice(0, 7)}</th>
                      <th className="py-1 pr-3 text-right font-normal">Change</th>
                    </tr>
                  </thead>
                  <tbody>
                    {MER_ROWS.map((x) => {
                      const e = `eia:${x.msn}`;
                      const a = total(mer.data, e, mc, 12), b = total(mer.data, e, mp, 12);
                      return (
                        <tr key={x.msn} className="border-b border-rule/60">
                          <td className="py-1 pr-3">
                            {x.label} <span className="font-mono text-xs text-muted">{x.msn}</span>
                          </td>
                          <td className="py-1 pr-3 text-right tabular-nums">
                            {a !== null ? (
                              <Num check={`series_esum|${MER}|${e}|energy_consumption|${mc.from}|${mc.to}`} raw={a}>
                                {exact(a)}
                              </Num>
                            ) : (
                              "no data"
                            )}
                          </td>
                          <td className="py-1 pr-3 text-right tabular-nums">{a !== null && b ? pct((100 * (a - b)) / b) : ""}</td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
                </div>
                <Cite tables={[MER]} note="Trillion British thermal units, as EIA publishes them; the latest 12 months against the 12 before. A sector's total energy consumed holds its share of the electrical system's losses in making and delivering the power it buys, so it is more than the energy its own sites use. The MER lags the retail sales by a few months" />
              </>
            );
          })()
        )}
      </Section>
    </>
  );
}
