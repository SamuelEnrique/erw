import { Num } from "@/components/Num";
import { SiteLink as Link } from "@/components/SiteLink";
import { shown } from "@/lib/format";
import { SourceLine, Tip } from "@/components/tool/ToolPage";
import snapJson from "@/data/grid_network.json";
import indexJson from "@/public/network/daily_index.json";
import { TABLE as SUPPLY_TABLE, supplyOf, type Supply } from "@/lib/basupply";
import { fetchHourly, pickSnapshot, tiesAt } from "@/lib/network";
import { completeHour, type DailyIndex } from "@/lib/networkV3";
import type { Shape } from "@/lib/networkMap";
import { HOURLY, attempt } from "@/lib/supabase";
import { Network, type Snapshot } from "@/app/network/Network";
import { ISO_BA, liveExtras, supplyRows } from "@/app/network/data";
import { GRAVITY_GRIDS } from "@/lib/networkGravity";
import { GravityFigures, NetworkFigures } from "@/components/grid/NetworkFigures";
import type { GridChoice } from "@/lib/gridtool";
import { shownHour } from "@/lib/gridKeys";
import { BaRegions } from "@/components/grid/BaRegions";
import { regionOfBa } from "@/lib/gridregions";
import { regionsIndex } from "@/lib/regionsdata";
import { InternalOnly } from "@/components/grid/InternalOnly";   // session 12213: a server wrapper, nothing it leaves out reaches the payload
import { internalRequest } from "@/lib/internalview";
import { heldNodesOut } from "@/lib/heldnodes";   // chain 800, session 13063 (row LA28)
// chain 800, session 13094 (the laptop's audit row LA61): the week's two grey lines of freshness, word for word, in one Fold
import { GridNote } from "@/components/grid/GridNote";

const NET_TABLES = ["eia930_all_interchange", "eia930_daily_interchange", "eia930_daily_demand", "eia930_all_demand", "carbon_intensity_hourly", "carbon_intensity_daily", SUPPLY_TABLE,
  "eia930_event_hourly_interchange", "eia930_all_storage", "caiso_battery_storage"];
const sourceLine = (tables: string[]) => (
  <SourceLine tables={tables}
    note={<>Public domain (EIA) and CAISO; hub prices as each ISO publishes them. <Link href="/data/methods/grid_network">Method</Link>.</>} />
);

// Session 168 (the owner's instruction of 8 October 2026): version 3 is the network page. This file is version 3's page
// (app/network/v3/page.tsx, sessions 93, 109 and 124), moved to the tool's own address; /network/v3 redirects here
// (next.config.ts) and the page that stood here is kept, unrouted, in app/_retired/network-original. Carried over from
// that page: the "Newest hour ... Demand of the seven ISOs" line. Moved off the page face into the Method note
// (docs/methods/grid_network.md, "What stood on the page face until session 168"): the old page's three measures of
// net imports, "What this is, and what it is not", "How fresh each layer is" and the note on California's data break;
// version 3's "The replay: what a day is", "Prices, and what the ring does not say", "Trace the power: what it is, and
// what it is not" and its line pointing back to the old page. The page keeps one source line at the bottom.
// Session 93: the same network, with the same look and the same reads (app/network/data.ts), and four additions drawn
// by the component behind its `v3` prop: a replay of any day since 2019 with a date picker and "Play the year"; an
// address that holds the grid, the moment and the switches; a Prices switch; and "Trace the power".
// Session 124: the live week opens on the newest hour that every reporting pair holds, and the page says which hour and
// which pairs have stopped reporting (lib/networkV3.ts completeHour); the replay says when a day holds few pairs or none;
// the trace covers a day, its month or the year, says how many of its days hold a flow, and traces nothing through
// Mexico; MISO's hub price is not shown: its panel reads "paused while terms are reviewed".
// Session 237: this file was app/network/page.tsx. /network redirects to the Network view of the Grid tool (/grid,
// next.config.ts), which draws this page whole: the component (app/network/Network.tsx), its two lines of freshness and
// its source line. The component keeps its view in the address under the tool's own words (lib/gridtool.ts: net, node).

const committed = snapJson as unknown as Snapshot;
const index = indexJson as unknown as DailyIndex;
const ET = new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", month: "short", day: "numeric", hour: "2-digit", minute: "2-digit", hourCycle: "h23" });
const utc = (t: string) => `${t.slice(0, 16).replace("T", " ")} UTC`;
const both = (t: string) => `${utc(t)} (${ET.format(new Date(t))} Eastern)`;

// Session 1151 (chain 077): under the component, the figures it draws for the grid in view in the hour it opens on,
// drawn on the server with their check keys and a one-line source each (components/grid/NetworkFigures.tsx): the
// grid's ties, net and demand on the Network tab (the seven grids' net exchange for the Lower 48), what the gravity
// shape draws on the Gravity tab.
export async function NetworkView({ keep, node, shape, grid }: { /** the page's own query, kept in the address: "?grid=ercot&view=network" */ keep: string; /** the balancing authority whose panel opens when the address names none */ node: string | null;
  /** session 299: the shape the page's tab is (the Gravity tab passes "gravity"); the address's, else the network, when absent */ shape?: Shape;
  /** session 1151: the grid in view, whose figures are drawn under the component; none given, none drawn */ grid?: GridChoice }) {
  // chain 800, session 13063 (row LA28): a held grid's operator label is left out for any request but the internal view's
  const { snap, from } = heldNodesOut(pickSnapshot(await fetchHourly(HOURLY), committed), await internalRequest());
  const isos = Object.entries(ISO_BA);
  const [reads, read] = await Promise.all([Promise.all(isos.map(([, ba]) => attempt(() => supplyRows(ba)))), liveExtras(snap)]);
  // session 12213 (chain 800, the payload mend; Samuel's word of 4 December 2026, batteries are out): the network
  // component's props are serialised into the page's payload, so the week's battery series and their sources are kept
  // only for the internal view; any other request's component holds none and draws no ring. The figures drawn on the
  // server under it read demand and generation alone, so they draw the same for both.
  const internal = await internalRequest();
  const extras = internal ? read : { ...read, batteries: {}, batterySource: {} };
  const bad = reads.find((r) => !r.ok);
  const supply: Record<string, Supply> = {};
  if (!bad) for (const [, ba] of isos) { const s = supplyOf(reads.flatMap((r) => (r.ok ? r.data : [])), ba); if (s) supply[ba] = s; }
  const complete = completeHour(snap.hours, snap.links);
  // session 8602: each balancing authority's EIA region, for the panel's line and the map's hover; nothing when the whole country's index is not on the server
  const regionIndex = regionsIndex();
  const regions = regionIndex ? regionOfBa(regionIndex) : undefined;
  // carried over from the page that stood here until session 168: the newest hour of all, and of the seven ISOs' demand
  const newest = snap.hours[snap.hours.length - 1];
  const demandTs = snap.nodes.filter((n) => n.iso && n.demand_ts).map((n) => n.demand_ts as string).reduce((a, b) => (b > a ? b : a), "");
  const hourName = (t: string) => `${t.slice(0, 13).replace("T", " ")}:00 UTC`;
  // session 30060 (the launch audit: the exchange view's answer stood under its controls and caveats): the grid's own figure
  // first, the sum the section under the picture draws, in the same hour and with the same key
  const at = shownHour(snap, complete);
  const ties = grid && grid.slug !== "us48" ? tiesAt(snap, grid.ba, at) : [];
  const net = ties.reduce((a, t) => a + (t.mw || 0), 0) || 0;
  // session 30068 (row C990-56): the Lower 48's sentence, of the seven big grids: which took in the most and which sent out the most
  const seven = GRAVITY_GRIDS.map((g) => ({ ...g, ties: tiesAt(snap, g.id, at) })).filter((g) => g.ties.length).map((g) => ({ ...g, net: g.ties.reduce((a, t) => a + t.mw, 0) }))
    .sort((a, b) => a.net - b.net);
  const [taker, sender] = [seven[0], seven[seven.length - 1]];
  const lead = grid?.slug === "us48" && seven.length === GRAVITY_GRIDS.length && taker.net < 0 ? (
    <p className="mb-2 max-w-3xl text-base leading-relaxed" data-network-lead="US48">
      Of the seven big grids, <strong>{taker.label} took in the most: <Num check={`net|import|${taker.id}|${at}`} raw={-taker.net}>{shown(-taker.net)}</Num> MW more than it sent out</strong>
      {sender.net > 0 ? <>, and {sender.label} sent out the most, <Num check={`net|export|${sender.id}|${at}`} raw={sender.net}>{shown(sender.net)}</Num> MW more than it took in</> : null}, in the hour starting {hourName(at)}, the newest that every reporting pair holds.
    </p>) : grid && ties.length ? (
    <p className="mb-2 max-w-3xl text-base leading-relaxed" data-network-lead={grid.ba}>
      {net === 0 ? <>{grid.label} sent out as much power as it took in in the hour starting {hourName(at)}.</>
        : <><strong>{grid.label} {net > 0 ? "sent out" : "took in"} <Num check={`net|${net > 0 ? "export" : "import"}|${grid.ba}|${at}`} raw={Math.abs(net)}>{shown(Math.abs(net))}</Num> MW more than it {net > 0 ? "took in" : "sent out"}</strong> in the hour starting {hourName(at)}, the newest that every reporting pair holds.</>}
    </p>) : null;
  return (
    <div data-grid-network="1">
      {/* session 12205 (chain 800, part C 4): what the view does is a hover tip; the one line names what is drawn */}
      {/* chain 800, hostile read G10, Samuel's word of 4 December 2026: not every node files EIA-930 (the operators in
          Canada and Mexico appear only as the other side of a US authority's ties), and the snapshot does not mark which,
          so the count is of the network's nodes and the words say both kinds are in it */}
      {lead}
      <p className="mb-4 max-w-3xl text-base leading-relaxed">The {snap.nodes.length} balancing authorities of EIA-930&apos;s network, the US ones that file the form and the operators in Canada and Mexico they trade with, and the power they exchange.<Tip label="this view" id="net-intro">Watch a story, replay any day since {index.first.slice(0, 4)}, or
          click a grid to see who supplies it and trace the power two steps back. The address holds what you are looking at: copy it to share the view.</Tip></p>
      <BaRegions value={regions}>
      <Network snap={snap} supply={supply} live={extras} v3={{ index, complete }} page={{ keep, node, shape }} />
      </BaRegions>
      {/* session 266: the two-day lag, under the chart, computed from the snapshot (net|lag in lib/network.ts) */}
      {(() => { const shownHour = complete.hour ?? newest; const lag = Math.round((Date.parse(snap.built) - Date.parse(shownHour)) / 3_600_000);
        // session 299 (the owner's ruling 3c of 18 October 2026): both ages: against the snapshot's refresh (checkable, the key) and against the clock when this page was drawn (not a key: the clock is not a table)
        const drawn = new Date(); const clockLag = Math.round((drawn.getTime() - Date.parse(shownHour)) / 3_600_000); return (<>
        <p className="mt-3 max-w-3xl text-sm" data-network-lag={lag} data-network-clock-lag={clockLag}>The newest hour shown, {hourName(shownHour)}, began {shown(clockLag)} hours before this page was drawn ({utc(drawn.toISOString())}),
          and <Num check={`net|lag|${shownHour}|${snap.built}`} raw={lag}>{shown(lag)}</Num> hours before EIA was last read ({utc(snap.built)}).<Tip label="why the network runs behind" id="net-lag">EIA-930 publishes a balancing authority&apos;s interchange for a local day on the second morning after it, so the network runs about two days behind the clock.</Tip></p>
        {/* session 12205 (chain 800, part C 3): when EIA's API is down (26 to 27 November and 2 to 3 December 2026, queue/summary/2026-12-04-hourly-network-failures.md)
            the view keeps the last good hour; past three days behind the clock, or from the daily copy, the page says so in plain sight */}
        {clockLag > 72 || from !== "storage" ? <p className="mt-1 max-w-3xl text-sm" role="status" data-network-stale={from}>
          {from !== "storage" ? "The hourly copy could not be read, so this is the daily copy" : "EIA has published nothing newer"}: {hourName(shownHour)} is the last good hour held.</p> : null}
      </>); })()}
      {grid ? (shape === "gravity"
        ? <GravityFigures snap={snap} hour={shownHour(snap, complete)} grid={grid} live={extras} />
        : <NetworkFigures snap={snap} hour={shownHour(snap, complete)} grid={grid} live={extras} />) : null}
      <GridNote label="How fresh this week is" mark="network-fresh">
      <p className="m-0" data-network-source={from}>
        {/* chain 800, hostile read G8, Samuel's word of 4 December 2026: the week is the latest held, about two days behind, not live */}
        The latest week held: refreshed {utc(snap.built)}. <span data-newest-complete={complete.hour ?? "none"}>{complete.hour
          ? <>Newest hour complete for every reporting pair: {hourName(complete.hour)} ({complete.reporting} of the week&apos;s {complete.pairs} pairs report; the newest hour of all, {hourName(complete.newest)}, holds {complete.newestPairs} of them).</>
          : <>No hour of the week holds every reporting pair.</>}</span>
        {complete.silent.length ? <> <span data-silent-pairs={complete.silent.length}>Not reporting for two days or more, and not waited for: {complete.silent.map((x) => `${x.a} with ${x.b}${x.last ? `, last ${hourName(x.last)}` : ", nothing this week"}`).join("; ")}.</span></> : null}
        {" "}The replay: {index.first} to {index.last}, built {utc(index.built)}{index.last_complete && index.last_complete !== index.last ? <>; its newest day that holds nine tenths of the usual pairs is {index.last_complete}</> : null}.
      </p>
      <p className="mb-0 mt-1" data-newest-hour={newest}>
        Newest hour: {both(newest)}, refreshed {utc(snap.built)}{from === "storage" ? " (the hourly refresh)" : " (the daily snapshot: the hourly copy was not reachable)"}.
        {demandTs ? <> Demand of the seven ISOs: newest hour {both(demandTs)}.</> : null}
      </p>
      </GridNote>
      {bad && !bad.ok ? <p className="mt-2 text-sm text-muted" role="status">The last twelve months could not be read, so the panel shows none: {bad.reason}</p> : null}
      {/* chain 800, hostile read G4 (the sweep), Samuel's word of 4 December 2026: a reviewer is drawn no battery ring,
          so the source line drawn for a reviewer leaves out the two battery tables */}
      <InternalOnly otherwise={sourceLine(NET_TABLES.filter((t) => t !== "eia930_all_storage" && t !== "caiso_battery_storage"))}>{sourceLine(NET_TABLES)}</InternalOnly>
    </div>
  );
}
