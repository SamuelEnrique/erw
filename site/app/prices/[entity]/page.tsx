import { Fragment } from "react";
import type { Metadata } from "next";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { notFound } from "next/navigation";
import { Brand } from "@/components/Brand";  // session 242: the page takes the brand (plain markup; it carried no wrapper)
import { AutoSubmitSelect } from "@/components/AutoSubmit";
import { Cite } from "@/components/Cite";
import { LineChart, type Line } from "@/components/LineChart";
import { NoData } from "@/components/NoData";
import { Num } from "@/components/Num";
import { MARKETS, daysAgo, latestPrices, series, type SeriesRow } from "@/lib/data";
import { count, node, price, utc } from "@/lib/format";
import { attempt } from "@/lib/supabase";
import { heldOf, realLessDayAhead, variableWords, whenWords } from "@/lib/pricehub";
import { hubLessHub, otherHubs } from "@/lib/hubpair";   // two hubs compared, A less B
import { label } from "@/lib/pricecompare";
import { LICENSE_NEEDED, isLicenseReason, licenseGridTitle, licenseHeldGrid } from "@/lib/license";
import { blockWords, splitPeak } from "@/lib/peakblock";   // on-peak and off-peak

export const revalidate = 3600;

// chain 795: the second hub is in the address (?b=), so the page is drawn at each request, as /prices is; its reads of the
// live set are cached an hour (lib/data.ts, daysAgo). Until then a hub's page was itself cached after its first request.

function decode(s: string): string {
  try {
    return decodeURIComponent(s);
  } catch {
    return s;
  }
}

export async function generateMetadata({ params }: PageProps<"/prices/[entity]">): Promise<Metadata> {
  const { entity } = await params;
  return { title: `${node(decode(entity))} prices` };
}

function stats(rows: SeriesRow[]) {
  if (rows.length === 0) return null;
  const v = rows.map((r) => r.value);
  // session 7539 (the read, rows 2 and 3): when the low and the high fell, the first of each
  let lo = rows[0], hi = rows[0];
  for (const r of rows) { if (r.value < lo.value) lo = r; if (r.value > hi.value) hi = r; }
  return { n: v.length, min: Math.min(...v), max: Math.max(...v), mean: v.reduce((a, b) => a + b, 0) / v.length, first: rows[0].ts_utc, last: rows.at(-1)!.ts_utc, minAt: lo.ts_utc, maxAt: hi.ts_utc };
}

export default async function EntityPrices({ params, searchParams }: PageProps<"/prices/[entity]">) {
  const entity = decode((await params).entity);
  const m = MARKETS.find((x) => x.main.split(":")[0] === entity.split(":")[0]);
  if (!m || !/^[a-z]+:[\w .\-]+$/.test(entity)) notFound();

  const since = daysAgo(30);
  const [rt, da, latest, grid] = await Promise.all([
    m.rt ? attempt(() => series(m.rt!.table, { entity, variable: m.rt!.variable, since })) : Promise.resolve(null),
    attempt(() => series(m.da.table, { entity, variable: m.da.variable, since })),
    attempt(latestPrices),
    // the day-ahead table's last day for the whole grid, the read the first tab makes: with latest_prices, the hubs it lists
    attempt(() => series(m.da.table, { variable: m.da.variable, since: daysAgo(1), market: m.da.market })),
  ]);
  const rtRows = rt && rt.ok ? rt.data : [];
  const daRows = da.ok ? da.data : [];
  if (rt?.ok && da.ok && rtRows.length === 0 && daRows.length === 0) notFound();

  const toLine = (rows: SeriesRow[]) => rows.map((r) => ({ t: new Date(r.ts_utc).getTime() / 1000, v: r.value }));
  const lines: Line[] = [];
  // session 7539 (the read, row 6): the legend in words, not the table's variable codes (the codes are in the table below)
  if (daRows.length) lines.push({ label: `Day-ahead, ${variableWords(m.da.variable)}`, points: toLine(daRows), color: "muted", step: true });
  if (rtRows.length) lines.push({ label: `Real time, ${variableWords(m.rt!.variable)}`, points: toLine(rtRows), color: "accent" });
  const lp = latest.ok ? latest.data.find((r) => r.entity === entity) : undefined;
  // session 10218 (the prices audit, finding 4): a read refused for a license is held, not empty; and a held grid's
  // newest interval (latest_prices holds NYISO's and ISO-NE's, and MISO's of 4 October) is drawn without a unit or start
  const refused = { rt: !!rt && !rt.ok && isLicenseReason(rt.reason), da: !da.ok && isLicenseReason(da.reason) };
  const heldGrid = licenseHeldGrid(m.iso);
  const summary = [
    { name: "Real time", src: m.rt, s: stats(rtRows), held: heldOf(rtRows, m.rt?.freq), refused: refused.rt, pk: splitPeak(rtRows, m.iso) },
    { name: "Day-ahead", src: m.da, s: stats(daRows), held: heldOf(daRows, m.da.freq), refused: refused.da, pk: splitPeak(daRows, m.iso) },
  ];
  // session 7539 (the read, row 5): real time less day-ahead over the hours both hold
  const dart = m.rt ? realLessDayAhead(rtRows, daRows, m.rt.freq) : null;
  const name = label({ entity, grid: m.iso, node: node(entity) });
  // a second hub of the same grid, B, chosen from the hubs the first tab lists, and A less B over the hours both hold whole.
  // A held grid's day-ahead is refused, so it has no list and no chooser
  const hubs = da.ok ? otherHubs(entity, latest.ok ? latest.data : [], grid.ok ? grid.data : []) : [];
  const bAsked = (await searchParams)?.b;
  const b = typeof bAsked === "string" && hubs.includes(bAsked) ? bAsked : "";
  const [bRt, bDa] = b ? await Promise.all([
    m.rt ? attempt(() => series(m.rt!.table, { entity: b, variable: m.rt!.variable, since })) : Promise.resolve(null),
    attempt(() => series(m.da.table, { entity: b, variable: m.da.variable, since })),
  ]) : [null, null];
  const pair = b ? [
    { market: "Real time", d: m.rt && bRt?.ok ? hubLessHub(rtRows, bRt.data, m.rt.freq) : null, why: !m.rt ? `this page draws no ${m.iso} real time` : bRt && !bRt.ok ? bRt.reason : null },
    { market: "Day-ahead", d: bDa?.ok ? hubLessHub(daRows, bDa.data, m.da.freq) : null, why: bDa && !bDa.ok ? bDa.reason : null },
  ] : [];
  const hubWords = (e: string) => label({ entity: e, grid: m.iso, node: node(e) });

  return (
    <Brand>
      <p className="text-sm">
        <Link href="/prices">Prices</Link> / {m.iso}
      </p>
      {/* session 30035 (row C990-42): the page is headed by the hub's plain name; the operator's code, which stood there, follows */}
      <h1 className="mb-1 text-2xl" data-hub-name={entity}>{name}</h1>
      <p className="mb-5 text-sm text-muted">
        The operator&apos;s code: <code className="font-mono">{node(entity)}</code>; entity <code className="font-mono">{entity}</code>, last 30 days. Times in UTC.
      </p>

      {lp ? (
        <p className="mb-4 text-sm">
          Latest real-time interval:{" "}
          <Num check={`latest_prices|${lp.entity}|${lp.variable}|${lp.ts_utc}`} raw={lp.value} className="text-lg tabular-nums">
            {price(lp.value)}
          </Num>
          {heldGrid ? null : <>{" "}{lp.unit}, starting {utc(lp.ts_utc)} <span className="text-xs text-muted" title={lp.variable}>({variableWords(lp.variable)})</span></>}
          {heldGrid ? null : <span className="block text-xs text-muted" data-chart-lag="1">The chart and table below are filled once a day, to the end of the last full day.</span>}
        </p>
      ) : null}

      {lines.length ? (
        <LineChart lines={lines} unit="USD/MWh" ariaLabel={`${entity} real-time and day-ahead prices, last 30 days`} />
      ) : null}
      {/* session 7539 (the read, row 7): the words were "the ERW has no SPP real-time series table", untrue since the live
          set has held SPP's 15-minute real-time hub prices in iso_rtm_hub_prices (24 September 2026). Samuel's ruling of 30
          November 2026 (row 14 of that read): site/data/markets.json names the table, so SPP's hub pages draw it */}
      {!m.rt ? <NoData what="real time" reason={`this page draws no ${m.iso} real-time series: site/data/markets.json names no real-time table for ${m.iso}, so only the latest interval (above, from latest_prices) is shown`} /> : null}
      {rt && !rt.ok ? <NoData what="real time" reason={rt.reason} /> : null}
      {!da.ok ? <NoData what="day-ahead" reason={da.reason} /> : null}
      <Cite tables={[...(m.rt ? [m.rt.table] : []), m.da.table]} note="Real time is the accent line, day-ahead the stepped grey line" grid={entity.split(":")[0]} />

      <div className="mt-6 overflow-x-auto">
        <table className="border-collapse text-sm">
          <thead>
            <tr className="border-b border-rule text-left text-xs text-muted">
              <th className="py-1 pr-4 font-normal">Market</th>
              <th className="py-1 pr-4 font-normal">Table</th>
              <th className="py-1 pr-4 text-right font-normal">Intervals</th>
              <th className="py-1 pr-4 text-right font-normal">Min</th>
              <th className="py-1 pr-4 text-right font-normal">Mean</th>
              <th className="py-1 pr-4 text-right font-normal">Max</th>
              <th className="py-1 pr-4 font-normal">From</th>
              <th className="py-1 pr-4 font-normal">To</th>
            </tr>
          </thead>
          <tbody>
            {summary.map(({ name: market, src, s, held, refused: isRefused, pk }) => (
              <Fragment key={market}>
              <tr className="border-b border-rule/60">
                <td className="py-1 pr-4"><span title={src ? `${src.variable}: ${variableWords(src.variable)}` : undefined}>{market}</span></td>
                <td className="py-1 pr-4 font-mono text-xs">{src ? src.table : ""}</td>
                {s ? (
                  <>
                    {/* session 7539 (the read, row 4): the intervals held of those the span from the first row to the last
                        holds at the table's step, and the days of the span with no row, on hover */}
                    <td className="py-1 pr-4 text-right tabular-nums" data-held={held ? `${s.n}/${held.due}` : undefined}
                      title={held ? `${count(s.n)} of the ${count(held.due)} intervals from ${utc(s.first)} to ${utc(s.last)} at the table's step (${src?.freq}).${held.missingDays.length ? ` UTC days with no row: ${held.missingDays.join(", ")}.` : " No whole day is missing."} The mean is of the intervals held.` : undefined}>
                      {count(s.n)}{held && held.due !== s.n ? <> of {count(held.due)}</> : null}
                    </td>
                    {/* session 7539 (the read, rows 2 and 3): when the low and the high fell, on hover */}
                    <td className="py-1 pr-4 text-right tabular-nums" data-at={s.minAt} title={`The lowest interval starts ${whenWords(s.minAt, m.iso)}`}>{price(s.min)}</td>
                    <td className="py-1 pr-4 text-right tabular-nums">{price(s.mean)}</td>
                    <td className="py-1 pr-4 text-right tabular-nums" data-at={s.maxAt} title={`The highest interval starts ${whenWords(s.maxAt, m.iso)}`}>{price(s.max)}</td>
                    <td className="py-1 pr-4 text-xs">{utc(s.first)}</td>
                    <td className="py-1 pr-4 text-xs">{utc(s.last)}</td>
                  </>
                ) : (
                  isRefused ? (
                    <td colSpan={6} className="py-1 pr-4 text-xs" data-held-market={market}>
                      <span title={licenseGridTitle(m.iso)}>{LICENSE_NEEDED}</span>: the rows of {src?.table} are held, not shown
                    </td>
                  ) : (
                  <td colSpan={6} className="py-1 pr-4 text-xs text-muted">
                    no data: {src ? `no rows in ${src.table} for this entity in the last 30 days` : `no real-time table named for ${m.iso} in site/data/markets.json`}
                  </td>
                  )
                )}
              </tr>
              {/* on-peak and off-peak (ranked entry 98, decided by chain 795 on 29 November 2026): the same intervals, split
                  as the price board splits them (lib/peakblock.ts) */}
              {s && pk ? ([["on-peak", pk.on], ["off-peak", pk.off]] as const).map(([part, rows]) => {
                const p = stats(rows);
                return p ? (
                  <tr key={part} className="border-b border-rule/60" data-peak={`${market}|${part}`}>
                    <td className="py-1 pr-4 pl-4"><span title={blockWords(m.iso, part)}>{market}, {part}</span></td>
                    <td className="py-1 pr-4" />
                    <td className="py-1 pr-4 text-right tabular-nums">{count(p.n)}</td>
                    <td className="py-1 pr-4 text-right tabular-nums" title={`The lowest interval starts ${whenWords(p.minAt, m.iso)}`}>{price(p.min)}</td>
                    <td className="py-1 pr-4 text-right tabular-nums" data-peak-mean={`${market}|${part}`}>{price(p.mean)}</td>
                    <td className="py-1 pr-4 text-right tabular-nums" title={`The highest interval starts ${whenWords(p.maxAt, m.iso)}`}>{price(p.max)}</td>
                    <td className="py-1 pr-4 text-xs">{utc(p.first)}</td>
                    <td className="py-1 pr-4 text-xs">{utc(p.last)}</td>
                  </tr>
                ) : null;
              }) : null}
              </Fragment>
            ))}
            {dart ? (
              <tr className="border-b border-rule/60" data-dart={entity}>
                <td className="py-1 pr-4">
                  <span title="Each hour's real-time price (the mean of its intervals, taken only when every interval of the hour is held) less the same hour's day-ahead price. The two means above are over different hours, so their difference is not this figure.">Real time less day-ahead</span>
                </td>
                <td className="py-1 pr-4 text-xs">the hours both hold</td>
                <td className="py-1 pr-4 text-right tabular-nums" title={`${count(dart.n)} hours from ${utc(dart.first)} to ${utc(dart.last)}`}>{count(dart.n)} hours</td>
                <td className="py-1 pr-4 text-right tabular-nums" title={`The hour starting ${whenWords(dart.minAt, m.iso)}`}>{price(dart.min)}</td>
                <td className="py-1 pr-4 text-right tabular-nums">{price(dart.mean)}</td>
                <td className="py-1 pr-4 text-right tabular-nums" title={`The hour starting ${whenWords(dart.maxAt, m.iso)}`}>{price(dart.max)}</td>
                <td className="py-1 pr-4 text-xs">{utc(dart.first)}</td>
                <td className="py-1 pr-4 text-xs">{utc(dart.last)}</td>
              </tr>
            ) : null}
          </tbody>
        </table>
        {/* session 10218 (the prices audit, finding 6): the day-ahead read has no end, so it reaches the newest hour
            published, which can be the next day's; its window then ends up to 36 hours after the real time's */}
        <p className="mt-1 text-xs text-muted" data-window-said="1">Min, mean and max of every interval held from 30 days before the page was drawn, USD/MWh, computed on this page from the rows charted above. The day-ahead runs to the newest hour published, which can be tomorrow&apos;s, so its window can end with tomorrow&apos;s last hour, up to 36 hours after the real time&apos;s: the From and To columns give each.</p>
      </div>

      {/* two hubs compared, A less B (ranked entry 113, decided by chain 795 on 29 November 2026): the chooser is a list of
          the grid's hubs and zones; the table scrolls inside its own frame, so the page has no sideways scroll at 390 px */}
      {hubs.length ? (
        <section className="mt-6" id="ab" data-ab={b || "none"}>
          <form method="get" action={`/prices/${encodeURIComponent(entity)}#ab`} className="mb-2 flex flex-wrap items-end gap-3 text-sm [&_label]:max-w-full [&_select]:max-w-full">
            <AutoSubmitSelect name="b" value={b} label={`${name} less`} options={[{ value: "", label: "Choose a hub to compare" }, ...hubs.map((e) => ({ value: e, label: hubWords(e) }))]} />
            <button type="submit" className="border border-rule bg-white px-3 py-1 text-sm">Compare</button>
          </form>
          {b ? (
            <div className="overflow-x-auto">
              <table className="border-collapse text-sm" data-ab-table={b}>
                <thead>
                  <tr className="border-b border-rule text-left text-xs text-muted">
                    <th className="py-1 pr-4 font-normal"><span title={`A is ${hubWords(entity)}, B is ${hubWords(b)}. Each hour's price at A less the same hour's at B, USD/MWh, over the hours of the last 30 days both hold whole. A real-time hour is the mean of its intervals, taken only when every interval of it is held.`}>A less B, USD/MWh</span></th>
                    <th className="py-1 pr-4 text-right font-normal">Hours</th>
                    <th className="py-1 pr-4 text-right font-normal">Min</th>
                    <th className="py-1 pr-4 text-right font-normal">Mean</th>
                    <th className="py-1 pr-4 text-right font-normal">Median</th>
                    <th className="py-1 pr-4 text-right font-normal">Max</th>
                    <th className="py-1 pr-4 text-right font-normal"><span title="Hours in which A was below B">Hours below zero</span></th>
                  </tr>
                </thead>
                <tbody>
                  {pair.map(({ market, d, why }) => (
                    <tr key={market} className="border-b border-rule/60" data-ab-row={market}>
                      <td className="py-1 pr-4">{market}, {node(entity)} less {node(b)}</td>
                      {d ? (
                        <>
                          <td className="py-1 pr-4 text-right tabular-nums" title={`From ${utc(d.first)} to ${utc(d.last)}`}>{count(d.n)}</td>
                          <td className="py-1 pr-4 text-right tabular-nums" title={`The hour starting ${whenWords(d.minAt, m.iso)}`}>{price(d.min)}</td>
                          <td className="py-1 pr-4 text-right tabular-nums" data-ab-mean={market}>{price(d.mean)}</td>
                          <td className="py-1 pr-4 text-right tabular-nums">{price(d.median)}</td>
                          <td className="py-1 pr-4 text-right tabular-nums" title={`The hour starting ${whenWords(d.maxAt, m.iso)}`}>{price(d.max)}</td>
                          <td className="py-1 pr-4 text-right tabular-nums">{count(d.below)}</td>
                        </>
                      ) : <td colSpan={6} className="py-1 pr-4 text-xs text-muted">no data: {why ?? "no hour held whole by both"}</td>}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ) : null}
        </section>
      ) : null}
    </Brand>
  );
}
