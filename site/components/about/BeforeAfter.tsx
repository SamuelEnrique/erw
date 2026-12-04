// Energy Research Warehouse (ERW) site, chain 805 (session 12405): the About page's before and after. One real-time
// hub price as each of three grids publishes it, the publisher's own header and rows verbatim, and the same price as one
// row of the ERW's harmonized table. Read from data/about_sample.json, which site/scripts/write-about-sample.py writes
// from the connectors' raw files and checks against the table.
import sample from "@/data/about_sample.json";
import { Tip } from "@/components/tool/ToolPage";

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

export function BeforeAfter() {
  const grids = (sample as { grids: Grid[] }).grids;
  return (
    <div className="grid gap-6 lg:grid-cols-[minmax(0,3fr)_minmax(0,2fr)]" data-before-after={grids.length}>
      <div className="min-w-0">
        <h3 className="mb-2 text-sm font-semibold">Before: as three grids publish it</h3>
        <div className="grid gap-3">
          {grids.map((g) => {
            const idx = (KEEP[g.grid] ?? g.header).map((h) => g.header.indexOf(h)).filter((i) => i >= 0);
            return (
              <figure key={g.grid} className="min-w-0 border border-rule bg-white" data-before={g.grid}>
                <figcaption className="border-b border-rule px-2 py-1 text-xs">
                  <span className="font-semibold">{g.grid}</span>, {g.report}
                  <Tip label={`${g.grid}'s file`} id={`ba-${g.grid}`}>{WHY[g.grid]} File {g.file}, read {g.retrieved_at.slice(0, 10)}. Columns not shown here: {g.header.length - idx.length}.</Tip>
                </figcaption>
                <div className="overflow-x-auto" tabIndex={0} role="region" aria-label={`${g.grid}'s rows as published`}>
                  <table className="w-full font-mono text-xs leading-tight">
                    <thead><tr>{idx.map((i) => <th key={i} scope="col" className="whitespace-nowrap px-2 py-1 text-left font-normal text-muted">{g.header[i]}</th>)}</tr></thead>
                    <tbody>{g.rows.map((r, k) => <tr key={k} className="border-t border-rule">{idx.map((i) => <td key={i} className={`whitespace-nowrap px-2 py-1${/^-?[\d.,]+$/.test(String(r[i]).trim()) ? " text-right" : ""}`}>{r[i]}</td>)}</tr>)}</tbody>
                  </table>
                </div>
              </figure>
            );
          })}
        </div>
      </div>
      <div className="min-w-0">
        <h3 className="mb-2 text-sm font-semibold">After: one table, one shape</h3>
        <div className="overflow-x-auto border border-accent bg-white" tabIndex={0} role="region" aria-label="The same prices in the ERW's table" data-after="iso_rtm_hub_prices">
          <table className="w-full font-mono text-xs leading-tight">
            <thead><tr>{["entity", "ts_utc", "value", "unit"].map((h) => <th key={h} scope="col" className="px-2 py-1 text-left font-normal text-muted">{h}</th>)}</tr></thead>
            <tbody>
              {grids.map((g) => (
                <tr key={g.grid} className="border-t border-rule">
                  <td className="whitespace-nowrap px-2 py-1">{g.erw.entity}</td>
                  <td className="whitespace-nowrap px-2 py-1">{g.erw.ts_utc}</td>
                  <td className="whitespace-nowrap px-2 py-1 text-right">{g.erw.value}</td>
                  <td className="whitespace-nowrap px-2 py-1">{g.erw.unit}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="mt-2 max-w-[68ch] text-sm">
          Every grid in UTC at the start of each quarter hour, in USD per MWh. Where a grid prices every five minutes, the
          row is the mean of the three, as the table&apos;s header says. Table <span className="font-mono">iso_rtm_hub_prices</span>.
        </p>
      </div>
    </div>
  );
}
