// Energy Research Warehouse (ERW) site, chain 805 (session 12405): the About page's before and after. One real-time
// hub price as each of three grids publishes it, the publisher's own header and rows verbatim, and the same price as one
// row of the ERW's harmonized table. Read from data/about_sample.json, which site/scripts/write-about-sample.py writes
// from the connectors' raw files and checks against the table.
import sample from "@/data/about_sample.json";
import { Tip } from "@/components/tool/ToolPage";
import { CostTable, type CostColumn, type CostRow } from "@/components/look";  // chain 800 (session 13050, look B)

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

export function BeforeAfter() {
  const grids = (sample as { grids: Grid[] }).grids;
  return (
    // session 13054: Before above After, each the page's full width, so no table hides its last column behind a scroll at
    // 1280 px (the two side by side cut the After table's unit and the ERCOT price)
    <div className="grid gap-8" data-before-after={grids.length}>
      <div className="min-w-0">
        <h3 className="mb-2 text-sm font-semibold">Before</h3>
        {/* session 13050 (look B): each grid's rows in a CostTable, its name a plain line above it, no box round either;
            the publisher's header and cells as published */}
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
