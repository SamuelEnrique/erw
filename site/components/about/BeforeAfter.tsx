// Energy Research Warehouse (ERW) site, chain 805 (session 12405): the About page's before and after. One real-time
// hub price as each of three grids publishes it, the publisher's own header and rows verbatim, and the same price as one
// row of the ERW's harmonized table. Read from data/about_sample.json, which site/scripts/write-about-sample.py writes
// from the connectors' raw files and checks against the table.
import sample from "@/data/about_sample.json";
import { Tip } from "@/components/tool/ToolPage";
import { CostTable, Fold, type CostColumn, type CostRow } from "@/components/look";  // chain 800 (session 13050, look B)

type Grid = { grid: string; report: string; file: string; retrieved_at: string; url: string; header: string[]; rows: string[][];
  erw: { entity: string; variable: string; ts_utc: string; value: string; unit: string; freq: string } };

const KEEP: Record<string, string[]> = {
  ERCOT: ["DeliveryDate", "DeliveryHour", "DeliveryInterval", "SettlementPointName", "SettlementPointPrice"],
  CAISO: ["INTERVALSTARTTIME_GMT", "NODE", "MARKET_RUN_ID", "LMP_TYPE", "VALUE"],
  SPP: ["Interval", "GMT Interval", "Settlement Location Name", "LMP"],
};
const WHY: Record<string, string> = {
  ERCOT: "Central time, an hour ending and a quarter numbered 1 to 4, one file every 15 minutes.",
  CAISO: "Greenwich time, five-minute intervals, the price split into parts, one row a part.",
  SPP: "Central and Greenwich time side by side, five-minute intervals ending at the time given, one file a day.",
};

// Chain 800 (session 13050, look B): a column is a column of figures, right-aligned in mono as CostTable sets one, when
// every cell of it is a figure (window 2's test of a cell, row 33, now asked of the whole column)
const FIGURE = /^-?[\d.,]+$/;
const allFigures = (cells: readonly unknown[]) => cells.length > 0 && cells.every((v) => FIGURE.test(String(v).trim()));
// session 13054, from the first pictures: a published cell is a code or a stamp ("2026-11-15T08:00:00-00:00",
// "TH_NP15_GEN-APND"), never words, so it stays on one line and the table scrolls inside its own box
const code = (v: string) => <span className="whitespace-nowrap">{v}</span>;

// Session 14000 (look B, the mockup "About"): the three grids' rows in one short table first, a row a grid, as the
// mockup draws "As the grid publishes it, Its time and place, Its price"; the full tables fold under it. Every cell is
// the published cells verbatim: the price column is the last of KEEP, the time and place every other kept column, each
// named by its own header once, its distinct values in the file's order ("NODE TH_NP15_GEN-APND").
const and = (v: string[]) => (v.length < 2 ? v.join("") : `${v.slice(0, -1).join(", ")} and ${v[v.length - 1]}`);
export function timeAndPlace(header: string[], rows: string[][], keep: string[]): string {
  return keep.slice(0, -1).map((h) => {
    const i = header.indexOf(h);
    if (i < 0) return "";
    const vals = rows.map((r) => String(r[i] ?? "").trim()).filter((v, k, a) => v && a.indexOf(v) === k);
    return vals.length ? `${h} ${and(vals)}` : "";
  }).filter(Boolean).join(", ");
}
export function pricesOf(header: string[], rows: string[][], keep: string[]): string {
  const i = header.indexOf(keep[keep.length - 1] ?? "");
  return i < 0 ? "" : rows.map((r) => String(r[i] ?? "").trim()).join(", ");
}

export function BeforeAfter() {
  const grids = (sample as { grids: Grid[] }).grids;
  return (
    // session 13054: Before above After, each the page's full width, so no table hides its last column behind a scroll at
    // 1280 px (the two side by side cut the After table's unit and the ERCOT price)
    <div className="grid gap-8" data-before-after={grids.length}>
      <div className="min-w-0">
        <h3 className="mb-2 text-sm font-semibold">Before</h3>
        <div data-before-summary={grids.length}>
          <CostTable
            caption="The same price as each grid publishes it"
            columns={[{ key: "grid", label: "As the grid publishes it" }, { key: "place", label: "Its time and place" }, { key: "price", label: "Its price", numeric: true }]}
            rows={grids.map((g) => { const keep = KEEP[g.grid] ?? g.header; return { key: g.grid, cells: {
              grid: <span className="font-normal">{g.grid}, {g.report}</span>,
              place: <span className="text-muted">{timeAndPlace(g.header, g.rows, keep)}</span>,
              price: pricesOf(g.header, g.rows, keep) } }; })}
          />
        </div>
        {/* session 13050 (look B): each grid's rows in a CostTable, its name a plain line above it, no box round either;
            the publisher's header and cells as published. Session 14000: folded under the short table above */}
        <div className="mt-3">
        <Fold label="Each grid's rows, as published" value="three files, their own headers">
        <div className="grid gap-5">
          {grids.map((g) => {
            const idx = (KEEP[g.grid] ?? g.header).map((h) => g.header.indexOf(h)).filter((i) => i >= 0);
            const columns: CostColumn[] = idx.map((i) => ({ key: String(i), label: g.header[i], numeric: allFigures(g.rows.map((r) => r[i])) }));
            const rows: CostRow[] = g.rows.map((r, k) => ({ key: String(k), cells: Object.fromEntries(idx.map((i) => [String(i), code(r[i])])) }));
            return (
              <div key={g.grid} className="min-w-0" data-before={g.grid}>
                <p className="mb-1 text-sm">
                  <span className="font-semibold">{g.grid}</span>, {g.report}
                  <Tip label={`${g.grid}'s file`} id={`ba-${g.grid}`}>{WHY[g.grid]} File {g.file}, read {g.retrieved_at.slice(0, 10)}. Columns not shown here: {g.header.length - idx.length}.</Tip>
                </p>
                <CostTable columns={columns} rows={rows} caption={`${g.grid}'s rows as published`} />
              </div>
            );
          })}
        </div>
        </Fold>
        </div>
      </div>
      <div className="min-w-0">
        <h3 className="mb-2 text-sm font-semibold">After</h3>
        {/* session 13050 (look B): the cardinal edge goes (cardinal is a link, a control or the highlighted series); the
            table is told from the three by its place and its title */}
        <div data-after="iso_rtm_hub_prices">
          <CostTable
            caption="The same prices in the ERW's table"
            columns={[{ key: "entity", label: "entity" }, { key: "ts_utc", label: "ts_utc" }, { key: "value", label: "value", numeric: true }, { key: "unit", label: "unit" }]}
            rows={grids.map((g) => ({ key: g.grid, cells: { entity: code(g.erw.entity), ts_utc: code(g.erw.ts_utc), value: g.erw.value, unit: g.erw.unit } }))}
          />
        </div>
        <p className="mt-2 max-w-[68ch] text-sm">
          All three are in UTC, at the start of each quarter hour, in USD per MWh. A grid that prices every five minutes is
          averaged over the quarter hour. Table <span className="font-mono">iso_rtm_hub_prices</span>.
        </p>
      </div>
    </div>
  );
}
