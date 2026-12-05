// Energy Research Warehouse (ERW) site, session 237: the Exchange view of the Grid tool (/grid): the chosen grid's
// trade with its neighbours. Two reads, both the network page's own: the hourly snapshot of eia930_all_interchange
// (lib/network.ts: the newest hour every reporting pair holds, and the week before it) and ba_supply_monthly (the last
// twelve months, lib/basupply.ts). Every figure carries a check key that scripts/check-values.mjs recomputes from the
// snapshot or the table (net|..., bsup|...). A tie's flow is signed from the grid's side: positive, it sent power out.
import snapJson from "@/data/grid_network.json";
import type { Snapshot } from "@/app/network/Network";
import { ISO_BA, supplyRows } from "@/app/network/data";
import { LineChart } from "@/components/LineChart";
import { NoData } from "@/components/NoData";
import { Num } from "@/components/Num";
import { SiteLink as Link } from "@/components/SiteLink";
import { ChartFrame, HeadlineNumber, HeadlineRow, SourceLine, ToolSection, ToolTable } from "@/components/tool/ToolPage";
import { HEADLINE, MEASURES, TABLE as SUPPLY_TABLE, supplyOf } from "@/lib/basupply";
import { shown } from "@/lib/format";
import { GRID_CHOICES, gridHref, type GridChoice } from "@/lib/gridtool";
import { TIE_SIDE_WORDS, fetchHourly, netExports, pickSnapshot, tiesAt, topExporter } from "@/lib/network";
import { completeHour } from "@/lib/networkV3";
import { HOURLY, attempt } from "@/lib/supabase";
// chain 800, session 13094 (the laptop's audit rows LA57, LA58, LA61): the snapshot read as the network above it reads it
// (one read: the same request kept an hour, so the two blocks name the same hour and figures); the seven grids' exchange
// written as the gravity table above writes it, a net import (one sign); each section's grey note in a Fold, the chart's
// in its hover tip; the operators abroad not called balancing authorities
import { GridNote } from "@/components/grid/GridNote";
import { Tip } from "@/components/tool/ToolPage";
// chain 800, session 13131 (the laptop's audit row LA83, a check of LA28's mend): a held grid's tool answers a reviewer
// "not found", so the table below names it in plain text for a reviewer, with no address of its page; its EIA figures stay
import { internalRequest } from "@/lib/internalview";
import { HELD_GRID } from "@/lib/reviewer";

const committed = snapJson as unknown as Snapshot;
const hourName = (t: string) => `${t.slice(0, 10)} ${t.slice(11, 13)}:00 UTC`;

export async function ExchangeView({ grid }: { grid: GridChoice }) {
  // session 13094 (LA57): read as NetworkView reads it, kept an hour (it was read on each request, fetchHourly(0), so the
  // two blocks of the Gravity tab could name different hours after an hourly refresh)
  const { snap } = pickSnapshot(await fetchHourly(HOURLY), committed);
  const complete = completeHour(snap.hours, snap.links);
  const hour = complete.hour ?? snap.hours[snap.hours.length - 1];
  const nameOf = (id: string) => snap.nodes.find((n) => n.id === id)?.name ?? id;
  const source = (
    <SourceLine tables={["eia930_all_interchange", SUPPLY_TABLE]}
      note={<>Public domain (EIA, Form EIA-930). The hour shown is the newest that every reporting pair of the week holds: {hourName(hour)}. <Link href="/data/methods/grid_network">Method</Link>.</>} />
  );

  if (grid.slug === "us48") {
    const net = netExports(snap, hour);
    const top = topExporter(snap, hour);
    const isos = GRID_CHOICES.filter((g) => g.slug !== "us48" && net.has(g.ba));
    const internal = await internalRequest();
    return (
      <div data-grid-view="exchange">
        <p className="mb-6 max-w-3xl text-base leading-relaxed">
          {/* session 10205 (Grid audit, finding 1): the Lower 48 is not the sum of the seven grids (they carry about two thirds of its demand), and its own exchange is with Canada and Mexico alone */}
          The Lower 48 holds these seven grids and the other balancing authorities of the lower 48 states; what they trade with one another cancels inside it, so its own exchange is with Canada and Mexico alone. Here is what each of the seven grids sent out or took in over its ties in the hour starting {hourName(hour)}.
          {top ? <> The largest net exporter among all {snap.nodes.length} operators of the network (the US authorities and their neighbours abroad) was {nameOf(top.id)}, with <Num check={`net|topexport|${hour}`} raw={top.mw}>{shown(top.mw)}</Num> MW.</> : null}
        </p>
        <ToolSection title="The seven grids, that hour">
          <ToolTable caption="Net import of the seven grids in the hour" minWidth={360} head={["Grid", "Net import, MW", "Ties reporting"]}
            rows={isos.map((g) => ({ key: g.slug, cells: [
              internal || !HELD_GRID.test(g.slug) ? <Link key="g" href={gridHref(g.slug, "gravity")}>{g.label}</Link> : <span key="g" data-held-grid={g.slug}>{g.label}</span>,
              <Num key="n" check={`net|import|${g.ba}|${hour}`} raw={-net.get(g.ba)! || 0}>{shown(-net.get(g.ba)! || 0)}</Num>,
              <Num key="t" check={`net|ties|${g.ba}|${hour}`} raw={tiesAt(snap, g.ba, hour).length}>{shown(tiesAt(snap, g.ba, hour).length)}</Num>,
            ] }))} />
          <GridNote label="How these figures are signed" mark="exchange-us48">{`Net import, MW: the sum of a grid's reporting ties, signed toward it (as the gravity table above signs it), ${TIE_SIDE_WORDS}. A negative number is a net export.`}</GridNote>
      </ToolSection>
        <p className="mb-6 text-sm"><Link href={gridHref(grid.slug, "network")}>See every tie on the network</Link>.</p>
        {source}
      </div>
    );
  }

  const ba = grid.ba;
  const ties = tiesAt(snap, ba, hour).map((t) => ({ ...t, mw: t.mw || 0 })).sort((a, b) => Math.abs(b.mw) - Math.abs(a.mw));
  const net = ties.reduce((a, t) => a + t.mw, 0) || 0;
  // a net import is written as one: the same sum from the other side, with its own key
  const out = net >= 0;
  const netNum = <Num check={`net|${out ? "export" : "import"}|${ba}|${hour}`} raw={out ? net : -net}>{shown(out ? net : -net)}</Num>;
  const maxFlow = ties.length ? Math.max(...ties.map((t) => Math.abs(t.mw))) : null;
  // the week: the grid's net export in each hour that holds a tie
  const mine = snap.links.filter((l) => l.a === ba || l.b === ba);
  const week = snap.hours.map((h, i) => {
    let sum = 0, n = 0;
    for (const l of mine) { const v = l.mw[i]; if (v === null || v === undefined) continue; sum += l.a === ba ? v : -v; n += 1; }
    return n ? { t: Date.parse(h) / 1000, v: sum } : null;
  }).filter((p): p is { t: number; v: number } => p !== null);
  const sup = Object.values(ISO_BA).includes(ba) ? await attempt(() => supplyRows(ba)) : null;
  const s = sup && sup.ok ? supplyOf(sup.data, ba) : null;

  return (
    <div data-grid-view="exchange">
      <p className="mb-6 max-w-3xl text-base leading-relaxed">
        {ties.length ? (
          <>In the hour starting {hourName(hour)}, {grid.label} {net > 0 ? "sent out more power than it took in" : net < 0 ? "took in more power than it sent out" : "sent out as much power as it took in"} over
            its {ties.length} reporting ties: a net {out ? "export" : "import"} of {netNum} MW.</>
        ) : <>No tie of {grid.label} reported a flow in the hour starting {hourName(hour)}.</>}
      </p>
      {ties.length ? (
        <HeadlineRow>
          <HeadlineNumber label={out ? "Net export" : "Net import"} unit="MW" value={netNum} note={`The sum of its reporting ties in the hour, ${TIE_SIDE_WORDS}.`} />
          <HeadlineNumber label="Ties reporting" value={<Num check={`net|ties|${ba}|${hour}`} raw={ties.length}>{shown(ties.length)}</Num>} note={`Neighbours with a flow in the hour starting ${hourName(hour)}.`} />
          <HeadlineNumber label="Largest flow" unit="MW" value={maxFlow !== null ? <Num check={`net|maxflow|${ba}|${hour}`} raw={maxFlow}>{shown(maxFlow)}</Num> : null} note={`Either way, with ${nameOf(ties[0].other)}.`} />
        </HeadlineRow>
      ) : null}

      <ToolSection title="Each neighbour, that hour">
        {ties.length ? (
          <ToolTable caption={`${grid.label}'s ties in the hour`} minWidth={420} head={["Neighbour", "Flow, MW", "Direction"]}
            rows={ties.map((t) => ({ key: t.other, cells: [
              <>{nameOf(t.other)} <span className="font-mono text-xs text-muted">{t.other}</span></>,
              <Num key="v" check={`net|tie|${ba}|${t.other}|${hour}`} raw={t.mw}>{shown(t.mw)}</Num>,
              t.mw > 0 ? "out" : t.mw < 0 ? "in" : "none",
            ] }))} />
        ) : <NoData what={`${grid.label}'s ties`} reason={`the snapshot holds no flow for ${ba} in the hour starting ${hourName(hour)}`} />}
        <GridNote label="How these figures are signed" mark="exchange-ties">{`Flow over the tie, MW, signed from this grid's side (a positive number left the grid, a negative one came in), ${TIE_SIDE_WORDS}.`}</GridNote>
      </ToolSection>

      {week.length ? (
        <ChartFrame title="Net export, hour by hour over the week" tip={<Tip label="this chart" id="exchange-week">{`The sum of ${grid.label}'s reporting ties in each hour of the network's live week, ${hourName(snap.hours[0])} to ${hourName(snap.hours[snap.hours.length - 1])}. Above zero the grid sent power out; below, it took power in.`}</Tip>}>
          <LineChart lines={[{ label: "Net export", color: "accent", points: week }]} unit="MW" height={240} ariaLabel={`${grid.label} net export by hour over the latest week`} />
        </ChartFrame>
      ) : null}

      <ToolSection title="Over the last twelve months">
        {!sup ? <NoData what="the twelve months" reason="a share needs the grid's demand, which the warehouse holds for the seven grids only" />
          : !sup.ok ? <NoData what="the twelve months" reason={sup.reason} />
          : !s ? <NoData what="the twelve months" reason={`${SUPPLY_TABLE} holds no whole month for ${ba}`} /> : (
            <>
              <p className="mb-3 max-w-3xl text-sm">
                {s.hasDemand
                  ? <>Net imports were <Num check={`bsup|${ba}|share:${HEADLINE}`} raw={s.share[HEADLINE]!}>{shown(s.share[HEADLINE]!)}</Num> percent of {grid.label}&apos;s demand ({MEASURES[HEADLINE]}): </>
                  : <>Net imports: </>}
                <Num check={`bsup|${ba}|mwh:${HEADLINE}`} raw={Math.round(s.mwh[HEADLINE] ?? 0)}>{shown(Math.round(s.mwh[HEADLINE] ?? 0))}</Num> MWh over{" "}
                <Num check={`bsup|${ba}|days_held`} raw={s.daysHeld}>{shown(s.daysHeld)}</Num> days.
              </p>
              <ToolTable caption={`${grid.label}'s neighbours over twelve months`} minWidth={460} head={["Neighbour", "Net import, MWh", "Percent of demand"]}
                rows={s.neighbours.map((n) => ({ key: n.id, cells: [
                  <>{nameOf(n.id)} <span className="font-mono text-xs text-muted">{n.id}</span></>,
                  <Num key="m" check={`bsup|${ba}|neighbour_mwh:${n.id}`} raw={Math.round(n.mwh)}>{shown(Math.round(n.mwh))}</Num>,
                  n.share !== null ? <Num key="s" check={`bsup|${ba}|neighbour:${n.id}`} raw={n.share}>{shown(n.share)}</Num> : <span className="text-muted">no share</span>,
                ] }))} />
            </>
          )}
        {s ? <GridNote label="The months and the sign" mark="exchange-months">{s ? `${s.months[0]} to ${s.months.at(-1)}: ${s.daysHeld} days held, ${s.daysLeftOut} left out. Here a positive number is a net import: the neighbour supplied the grid. The share is of the grid's demand over the same months.` : undefined}</GridNote> : null}
      </ToolSection>
      <p className="mb-6 text-sm"><Link href={gridHref(grid.slug, "network")}>See these ties on the network, and trace the power two steps back</Link>.</p>
      {source}
    </div>
  );
}
