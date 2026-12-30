import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { Related } from "@/components/Related";
import { Term } from "@/components/Term";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { Cite } from "@/components/Cite";
import { NoData } from "@/components/NoData";
import { Num } from "@/components/Num";
import { Section } from "@/components/Section";
import { MARKETS, daysAgo, latestPrices, renderTime, series, type SeriesRow } from "@/lib/data";
import { node, price, utc } from "@/lib/format";
import { attempt } from "@/lib/supabase";
import { Tabs } from "@/components/tool/Tabs";
import { TableDownloads } from "@/components/tool/TableDownloads";
import { DecisionsBlock } from "@/components/tool/DecisionsBlock";
import { PRICES_DECISIONS } from "@/lib/decisions";
import { Fold } from "@/components/look";
import { TableLicenses } from "@/components/tool/TableLicenses";
import { ToolPage } from "@/components/tool/ToolPage";
import { one, tabOf } from "@/lib/tabs";
import { PeakPremiumView } from "../explorer/ercot-peak-premium/view";
import { variableWords } from "@/lib/pricehub";
import { label } from "@/lib/pricecompare";
import { LICENSE_NEEDED, isLicenseReason, licenseGridTitle } from "@/lib/license";

/** Session 7539 (the read, row 6): a hub or zone as a reader names it ("ERCOT, West hub"). */
const hubName = (e: string, iso: string) => label({ entity: e, grid: iso, node: node(e) });

export const revalidate = 900;
export const metadata: Metadata = { title: "Prices" };

/** Session 319 (session 270's fault, the "no data" day-ahead cells): the cell's words say what the table holds, the
 * newest hour of the entity's rows in the day read, or that no row of the entity was read; the hour asked is the
 * render time's, as before (the fault was the data: the day-ahead tables of four grids held no row of the last day). */
function daWhy(rows: SeriesRow[], table: string, since: string): string {
  if (!rows.length) return `no data: no ${table} row since ${since.slice(0, 16).replace("T", " ")} UTC`;
  const newest = rows.map((r) => r.ts_utc).sort().pop()!;
  return `no data: this hour is not in ${table}; its newest hour held is ${newest.slice(0, 16).replace("T", " ")} UTC`;
}
/** The day-ahead row whose hour contains `now`, if the table has it. */
function daNow(rows: SeriesRow[], now: number): SeriesRow | null {
  for (const r of rows) {
    const t = new Date(r.ts_utc).getTime();
    if (t <= now && now < t + 3_600_000) return r;
  }
  return null;
}

/** Session 30037 (row C990-12): from midnight in the grid's market day until the daily run loads the next day, no row holds the
 *  hour and every cell read "no data". The newest hour held is drawn then, its own hour beside it, marked as not this hour. */
function daNewest(rows: SeriesRow[]): SeriesRow | null {
  return rows.reduce<SeriesRow | null>((a, r) => (!a || r.ts_utc > a.ts_utc ? r : a), null);
}

// Session 502: each tab's ERW tables, one list for its downloads line (session 328) and its license line under the title
const NOW_TABLES = MARKETS.flatMap((m) => [m.rt?.table, m.da.table]).filter((t): t is string => Boolean(t));
const ERCOT_TABLES = ["ercot_peak_premium_annual", "ercot_peak_premium_monthly"];

// Session 239: one page, two tabs (lib/tabs.ts): every hub and zone (what this page drew, below) and ERCOT, the peak
// premium explorer (what /explorer/ercot-peak-premium drew; it redirects to its tab). The tab is in the address,
// ?tab=ercot.
export default async function Prices({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const sp = one(await searchParams);
  const tab = tabOf("/prices", sp.tab);
  return (
    <Brand>
      <ToolPage>
        <div data-prices={tab}>
          <Tabs page="/prices" active={tab} />
          {tab === "ercot" ? <PeakPremiumView under={<Fold label="Tables and licenses" value={`${new Set(ERCOT_TABLES).size} tables`}><TableLicenses tables={ERCOT_TABLES} /></Fold>} /> : <NowView />}
          {/* session 328: each tab's public tables, as CSV with a Python and a Stata reader (latest_prices is the live set's
              own table, refreshed every 15 minutes, and is not an ERW table: its intervals reach the real-time tables) */}
          {/* session 7018: the first tab's decisions (the ERCOT tab carries the peak premium explorer's own) */}
          {tab === "ercot" ? null : <DecisionsBlock id="7018-prices" title="Decisions on this page (each with its default and its source on hover)" items={PRICES_DECISIONS} />}
          <TableDownloads tables={tab === "ercot" ? ERCOT_TABLES : NOW_TABLES} />
          <Related href="/prices" />
        </div>
      </ToolPage>
    </Brand>
  );
}

/** The first tab: the newest price at every hub and zone (what /prices drew before session 239). */
async function NowView() {
  const now = renderTime();
  const latest = await attempt(latestPrices);
  const since = daysAgo(1, now);
  const da = await Promise.all(MARKETS.map(async (m) => ({ m, rows: await attempt(() => series(m.da.table, { variable: m.da.variable, since, market: m.da.market })) })));

  return (
    <>
      <h1 className="mb-1 text-3xl">Power prices</h1>
      {/* session 30037 (row C990-8): the tables and their licenses stood above the first price; one line now, opened by a click */}
      <div className="mb-3"><Fold label="Tables and licenses" value={`${new Set(NOW_TABLES).size} tables`}><TableLicenses tables={NOW_TABLES} /></Fold></div>
      <p className="mb-2 max-w-3xl">
        The newest real-time and day-ahead power prices at every public hub and zone of six <Term t="ISO" first />s, refreshed every 15 minutes, from each ISO&apos;s
        market data.{" "}
        {/* session 7539 (the read, row 8): the page for a month or twelve months of every hub side by side */}
        Each hub over the last whole month and the last twelve months, side by side: <Link href="/prices/compare" data-compare-link="1">where power is cheap</Link>.
      </p>
      <p className="mb-6 max-w-3xl text-sm text-muted">
        Select a hub or zone for its last 30 days. <Term t="PJM" first /> prices are licensed for internal use and are not shown.{" "}
        <Link href="/data/methods/power_prices">Method</Link>.
      </p>
      {!latest.ok ? <NoData what="real-time prices" reason={latest.reason} /> : null}
      {da.map(({ m, rows }) => {
        const prefix = m.main.split(":")[0] + ":";
        const ents = latest.ok ? latest.data.filter((r) => r.entity.startsWith(prefix)) : [];
        const daRows = rows.ok ? rows.data : [];
        const entities = Array.from(new Set([...ents.map((e) => e.entity), ...daRows.map((r) => r.entity)])).sort();
        // session 7539 (the read, row 1): a grid whose day-ahead read was refused for a license. Session 10218 (the prices
        // audit, finding 4): whatever latest_prices holds of it. The connector writes NYISO's and ISO-NE's newest
        // intervals there every 15 minutes, and MISO's last one of 4 October stays, so "no row read" did not hold: each of
        // the grid's zones was listed with its price "license needed", the held interval's start, and a day-ahead cell
        // saying the table had no row, which is not so (its rows are held, not absent)
        const held = !rows.ok && isLicenseReason(rows.reason);
        return (
          <Section key={m.iso} title={m.iso} id={m.iso.toLowerCase()}>
            {!rows.ok && !held ? <NoData what={`${m.iso} day-ahead`} reason={rows.reason} /> : null}
            {held ? (
              // session 7539 (the read, row 1): a held grid read "license needed" and then "no data: no NYISO rows in
              // latest_prices or nyiso_dam_zone_prices", as if the grid had no prices; its rows are held, not absent. Its
              // main hub or zone is named, each price cell blank with "license needed" and the publisher's words on hover
              <div className="overflow-x-auto">
                <table className="w-full border-collapse text-sm" data-held-grid={m.iso}>
                  <thead>
                    <tr className="border-b border-rule text-left text-xs text-muted">
                      <th className="py-1 pr-3 font-normal">Hub or zone</th>
                      <th className="py-1 pr-3 text-right font-normal">Real time, USD/MWh</th>
                      <th className="py-1 pr-3 text-right font-normal">Day-ahead this hour, USD/MWh</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr className="border-b border-rule/60">
                      <td className="py-1 pr-3"><span className="font-mono" title={hubName(m.main, m.iso)}>{node(m.main)}</span><span className="ml-2 text-xs text-muted">main</span></td>
                      <td className="py-1 pr-3 text-right"><span className="text-muted" title={licenseGridTitle(m.iso)}>{LICENSE_NEEDED}</span></td>
                      <td className="py-1 pr-3 text-right"><span className="text-muted" title={licenseGridTitle(m.iso)}>{LICENSE_NEEDED}</span></td>
                    </tr>
                  </tbody>
                </table>
              </div>
            ) : entities.length === 0 ? (
              <NoData reason={`no ${m.iso} rows in latest_prices or ${m.da.table}`} />
            ) : (
              <div className="overflow-x-auto">
                <table className="w-full border-collapse text-sm">
                  <thead>
                    <tr className="border-b border-rule text-left text-xs text-muted">
                      <th className="py-1 pr-3 font-normal">Hub or zone</th>
                      <th className="py-1 pr-3 text-right font-normal">Real time, USD/MWh</th>
                      <th className="py-1 pr-3 font-normal">Interval start (UTC)</th>
                      <th className="py-1 pr-3 text-right font-normal">Day-ahead, this hour or the newest held, USD/MWh</th>
                      <th className="py-1 pr-3 font-normal">Hour start (UTC)</th>
                    </tr>
                  </thead>
                  <tbody>
                    {entities.map((e) => {
                      const rt = ents.find((r) => r.entity === e);
                      const mine = daRows.filter((r) => r.entity === e);
                      const thisHour = daNow(mine, now), d = thisHour ?? daNewest(mine);
                      return (
                        <tr key={e} className="border-b border-rule/60">
                          <td className="py-1 pr-3">
                            {/* session 7539 (the read, row 6): the hub as a reader names it, on hover */}
                            <Link href={`/prices/${encodeURIComponent(e)}`} className="font-mono" title={hubName(e, m.iso)}>
                              {node(e)}
                            </Link>
                            {e === m.main ? <span className="ml-2 text-xs text-muted">main</span> : null}
                          </td>
                          <td className="py-1 pr-3 text-right tabular-nums">
                            {rt ? (
                              <Num check={`latest_prices|${rt.entity}|${rt.variable}|${rt.ts_utc}`} raw={rt.value}>
                                {price(rt.value)}
                              </Num>
                            ) : (
                              <span className="text-xs text-muted">no data: not in latest_prices</span>
                            )}
                          </td>
                          {/* session 7539 (the read, row 6): the interval in words, the variable's code on hover */}
                          <td className="py-1 pr-3 text-xs text-muted">{rt ? <span title={`${rt.variable}: ${variableWords(rt.variable)}`}>{`${utc(rt.ts_utc).replace(" UTC", "")} (${variableWords(rt.variable)})`}</span> : ""}</td>
                          <td className="py-1 pr-3 text-right tabular-nums">
                            {d ? (
                              <Num check={`series|${m.da.table}|${e}|${m.da.variable}|${d.ts_utc}`} raw={d.value}>
                                {price(d.value)}
                              </Num>
                            ) : (
                              <span className="text-xs text-muted" data-da-missing={e}>{daWhy(mine, m.da.table, since)}</span>
                            )}
                          </td>
                          <td className="py-1 pr-3 text-xs text-muted">{d ? utc(d.ts_utc).replace(" UTC", "") : ""}{d && !thisHour ? <span data-da-older={e} title={daWhy(mine, m.da.table, since)}> (newest held)</span> : null}</td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>
            )}
            <Cite tables={["latest_prices", m.da.table]} />
          </Section>
        );
      })}
    </>
  );
}
