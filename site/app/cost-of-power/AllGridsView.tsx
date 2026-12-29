import { SiteLink as Link } from "@/components/SiteLink";
import { Num } from "@/components/Num";
import { InlineSpark } from "@/components/InlineSpark";
import { LineChart } from "@/components/LineChart";
import { InputPanel, Tip } from "@/components/tool/ToolPage";
import type { ReactNode } from "react";
import { UTILITY_ZONE_WORDS, utilityZone, columnWords, nodeColumns, zoneGrowth, SERVICE_WORDS, UTILITY_KINDS_LINE, utilityKind, nodeShortMonths, shortMonthsWords, CAPACITY_RULE, COLUMNS, CURTAIL_WORDS, GRID_NAMES, GRID_ORDER, NODE_HUB, PROFILES, NODE_SORTS, SORT_WORDS, allInCell, capacityCell, capacityOverPeak, reserveMargin, reserveReport, signedGeneration, forecastRevision, wiresUtility, queueCell, columnValue, nodeTable, rowOf, yearKey, yearOf, carbonCell, connectCell, cpCharge, demandGrowth, utilityCell, energyCell, hubRows, nodeRows, pricedRows, heldGridRows, shownRows, tableRows, profileCell, profileKey, sitingHref, sitingInputs, type EnergyCell, type NodeSort, type Row, type SitingInputs, type Twelve } from "@/lib/siting";
import { CP, NODES, SITING_DC, SITING_FILES } from "@/lib/sitingdata";
import { DELIVERY } from "@/lib/datacenterdata";
import { deliveryStat, slugOf } from "@/lib/datacenter/delivery";
import { AllGridsForm } from "./AllGridsForm";
import { AllGridsNodes } from "./AllGridsNodes";
import { AllGridsDownload } from "./AllGridsDownload";
// chain 302 (session 7201): the large-load rules of the row's utility, opened from two cells, and the section under the tab
import { LargeLoadSection, RuleLine } from "./LargeLoadSection";
// chain 780 (session 11600): every region side by side, "Where the next gigawatts can go" (Samuel's ruling of 22 October 2026)
import { RegionsJump, RegionsSection } from "./RegionsSection";
// session 14000 (look B, the mockup "AllGrids"): the count of priced rows as the tab's headline figure, its line in a Fold
import { Fold, HeadlineFigure } from "@/components/look";

/** Session 14000: the hub table's count line, folded under the headline figure that now says its three counts; the
 *  nodes' line stays in sight (it has no headline). */
function CountFold({ on, children }: { on: boolean; children: ReactNode }) {
  return on ? <div className="mb-3 max-w-3xl"><Fold label="The rows, grid by grid">{children}</Fold></div> : <>{children}</>;
}

// Session 700 (chain 050, docs/methods/siting.md): the All grids tab of "What a datacenter pays". The questions "Your
// load" answers for one region (what a load pays, when it connects, how clean the power is) for every grid, hub and
// zone the page's price files hold, and behind a toggle every ERCOT node of node_basis_daily, in one table, with the
// same model: the rows are "Your load"'s own index (lib/sitingdata.ts), and each column is computed by the library
// function that computes it for "Your load" (lib/siting.ts). The left box holds every input, the right side only
// results. The tab ranks nothing by a score and expresses no view: it sorts by the column the reader chooses and says
// what the sort is. Every figure is a check key, allgrids|<column>|<row>, recomputed by scripts/check-values.mjs from the
// same files. Session 700 draws the rows, the toggle, the column heads with their tips, and one number: the row count.

const tipCls = "cursor-help border-b border-dotted border-muted";
/** Texas's wires utilities whose tariff lines "Your load" holds (data/datacenter/texas_delivery.json), in its order. */
const TEXAS_WIRES = [...new Set((DELIVERY.rows ?? []).map((r) => r.utility))];
const two = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const monthWords = (m: string) => new Date(`${m}-15T12:00:00Z`).toLocaleString("en-US", { month: "long", year: "numeric", timeZone: "UTC" });

/** Session 714: a tip a keyboard reaches. Until this session the tab's tips were `title`, which shows on a mouse's hover
 * only. Now the words sit in a role="tooltip" span inside the thing, which the site's rule shows on hover and on focus
 * (app/tokens.css, ".tip", as components/tool/ToolPage.tsx's Tip), and a screen reader reads with it. `extra` is drawn
 * in the tip under the words (a figure's twelve months). */
// The trigger is a button described by the tip (as the shared Tip's is), so a keyboard reaches it and a screen reader
// reads the tip as its description; AccessLint's scan found the focusable spans without a role at first (session 714).
// The ids number the page's tips in the order drawn: a page is drawn in one pass on the server.
// Chain 830 (window 3), Samuel's look for the Datacenters page: a trigger is plain unless `dotted` is given. The main
// table's figures and words carry no dotted rule; each column head's "i" (the shared Tip) says that a figure or a
// cell's words open their own source on hover and on focus. The lines outside the table (the nodes' shared line, A and
// B, a node's panel) pass `dotted` and look as before.
let tipSeq = 0;
function Tp({ tip, children, extra, dotted = false, className = "", data }: { tip: string; children: ReactNode; extra?: ReactNode; dotted?: boolean; className?: string; data?: Record<string, string> }) {
  const id = `ag-tip-${(tipSeq = (tipSeq + 1) % 1_000_000)}`;
  return (
    <span className={`tip relative inline-block ${className}`.trim()} {...Object.fromEntries(Object.entries(data ?? {}).map(([k, v]) => [`data-${k}`, v]))}>
      <button type="button" aria-describedby={id} className={`text-inherit ${dotted ? tipCls : ""}`} data-tip-trigger="1">{children}</button>
      {/* session 737 (chain 062): the tip's box is drawn by app/tokens.css ("the tab's tip"), not by a class list on each
          of the page's 768 tips: the same look, about a quarter of a megabyte less on the hub table's page */}
      <span role="tooltip" id={id} data-tp="">
        {tip}{extra ? <span className="mt-1 block">{extra}</span> : null}
      </span>
    </span>
  );
}
/** A cell the warehouse cannot fill: short words in ink, the reason on hover and on focus (no visible grey text). */
function Words({ words, why, dotted = false }: { words: string; why: string; dotted?: boolean }) {
  return <Tp tip={why} dotted={dotted} data={{ "cell-words": "1" }}>{words}</Tp>;
}
/** One figure with its tip: the reason, the window and its source; `children` (a figure's twelve months) in the tip. */
function Fig({ check, v, tip, children, dotted = false }: { check: string; v: number; tip: string; children?: ReactNode; dotted?: boolean }) {
  return <Tp tip={tip} dotted={dotted} extra={children}><Num check={check} raw={v}>{two(v)}</Num></Tp>;
}
/** Chain 800, hostile read D5, Samuel's word of 4 December 2026: a median of months in the queue is drawn in whole
 * months, as the queue file counts them; two decimals ("100.00") claimed a precision the median does not have.
 * scripts/check-values.mjs reads allgrids|connect keys as whole numbers. */
const months = (v: number) => Math.round(v).toLocaleString("en-US");
function Months({ check, v, tip, dotted = false }: { check: string; v: number; tip: string; dotted?: boolean }) {
  return <Tp tip={tip} dotted={dotted}><Num check={check} raw={v}>{months(v)}</Num></Tp>;
}
/** Session 701: the twelve months of a figure, drawn on hover and on focus (the shared inline chart, components/InlineSpark). */
function Spark({ t, label }: { t: Twelve; label: string }) {
  return (
    <span className="inline-block bg-white p-1" data-spark="1">
      <InlineSpark values={t.months.map((r) => ({ t: `${r.m}-01`, v: r.per }))} label={label} width={140} height={32} />
    </span>
  );
}
function twelveTip(t: Twelve, market: string): string {
  const last = t.months.at(-1)!;
  return `${market}, a flat load, ${monthWords(t.from)} to ${monthWords(t.to)}, ${t.hours.toLocaleString("en-US")} hours held: USD ${two(t.per)} per MWh. The last whole month, ${monthWords(last.m)}: USD ${two(last.per)}.${t.year ? ` The last whole year, ${t.year.y}: USD ${two(t.year.per)}.` : ""} From the page's hourly files, as "Your load" computes it.`;
}
/** Session 701: the energy cell: the day-ahead figure, real time beside it where held; a node's hub plus its basis.
 * Chain 830 (window 3), Samuel's look: day-ahead and real time are two columns, each with its own head, in place of the
 * "da" and "rt" written before each figure in one cell (session 7203's read, row 3, named the market in place; the
 * heads name it now). Every figure keeps its key and its tip; this is the day-ahead cell. */
function EnergyTd({ r, e }: { r: Row; e: EnergyCell }) {
  if (e.node) {
    const n = e.node;
    return (
      <Fig check={`allgrids|energy|${r.id}|da`} v={n.per}
        tip={`${NODE_HUB}'s day-ahead price over ${monthWords(n.hub.from)} to ${monthWords(n.hub.to)}, USD ${two(n.hub.per)} per MWh, plus this node's mean daily day-ahead basis to it, USD ${two(n.basis)}, over ${n.days} of the ${n.due} days (node_basis_daily, daily, not hourly). Real time is not held at the nodes for twelve months.`}>
        <Spark t={n.hub} label={`${NODE_HUB} day-ahead by month`} />
      </Fig>
    );
  }
  if (!e.da && !e.rt) return <Words words={e.words ?? "not held"} why={e.why ?? ""} />;
  return (
    <span className="whitespace-nowrap" data-market="da">
      {e.da ? <Fig check={`allgrids|energy|${r.id}|da`} v={e.da.per} tip={twelveTip(e.da, "Day-ahead")}><Spark t={e.da} label={`${r.region} day-ahead by month`} /></Fig> : <Words words="no day-ahead" why={`Twelve whole months of day-ahead prices are not held for ${r.region}.`} />}
    </span>
  );
}
/** Chain 830 (window 3): the real-time cell, the figure EnergyTd drew after "rt" until now. Empty where it drew none (a
 * node, a row with no price held, a row with no real time): no word is added that the cell did not show before. */
function EnergyRtTd({ r, e }: { r: Row; e: EnergyCell }) {
  if (e.node || !e.rt) return null;
  return <span className="whitespace-nowrap" data-market="rt"><Fig check={`allgrids|energy|${r.id}|rt`} v={e.rt.per} tip={twelveTip(e.rt, "Real time")} /></span>;
}

function RowToggle({ x, hubs, nodes }: { x: SitingInputs; hubs: number; nodes: number }) {
  const item = (rows: SitingInputs["rows"], label: string, n: number) => {
    const on = x.rows === rows;
    return (
      <Link href={sitingHref(x, { rows })} scroll={false} aria-current={on ? "page" : undefined} data-allgrids-rows={rows}
        style={{ color: on ? "var(--color-surface)" : "var(--color-ink)" }}
        className={`border px-2 py-1 no-underline ${on ? "border-accent bg-accent" : "border-rule bg-white hover:border-accent"}`}>
        <span style={{ color: on ? "var(--color-surface)" : "var(--color-ink)" }}>{label} ({n.toLocaleString("en-US")})</span>
      </Link>
    );
  };
  return <nav aria-label="Rows" className="mb-3 flex flex-wrap gap-1 text-xs" data-allgrids-toggle="1">{item("hubs", "Hubs and zones", hubs)}{item("nodes", "ERCOT nodes", nodes)}</nav>;
}

const lastCp = () => CP.summers.at(-1);
/** Session 702: a profile's energy cell: the day-ahead price over the hours the load runs, and the hours it was off. */
function ProfileTd({ r, x }: { r: Row; x: SitingInputs }) {
  const c = profileCell(SITING_DC, SITING_FILES, r, x, CP);
  if ("why" in c) {
    const e = energyCell(SITING_DC, SITING_FILES, r);
    return <Words words={e.words ?? (r.blank ? r.blank.words : "not held")} why={c.why} />;
  }
  const p = PROFILES[x.profile], t = c.t, k = profileKey(x);
  const flat = energyCell(SITING_DC, SITING_FILES, r);
  const flatPer = flat.node?.per ?? flat.da?.per;
  const rule = p.curtail === "peaks_strike"
    ? `Off in an hour whose day-ahead price is at or above USD ${two(t.strike ?? 0)} per MWh${r.grid === "ercot" ? `, and in the hours of ERCOT's four summer peak intervals: none of those held falls in these months (ercot_4cp_intervals holds summers to ${lastCp()?.year ?? "none"}; ${CP.note})` : ""}.`
    : p.curtail === "below_strike"
      ? `Runs in an hour whose day-ahead price is ${x.strike === null ? `at or below USD ${two(t.strike ?? 0)} per MWh, this row's own price at the load factor ${x.lf.toFixed(2)} (the cheapest ${Math.round(x.lf * 100)} percent of its hours)` : `below USD ${two(t.strike ?? 0)} per MWh`}.`
      : p.curtail === "interruptible" ? "Runs every hour: no table the warehouse holds names the hours a grid interrupts a heavy load." : "Runs every hour.";
  const tip = `${p.label}, day-ahead, ${monthWords(t.from)} to ${monthWords(t.to)}: USD ${two(c.per)} per MWh over the ${t.run.toLocaleString("en-US")} hours it ran, off in ${t.lost.toLocaleString("en-US")} of the ${t.held.toLocaleString("en-US")} hours held. ${rule}${flatPer !== undefined ? ` A flat load: USD ${two(flatPer)}.` : ""}${c.daily ? ` A node: ${NODE_HUB}'s figure under the same rule plus the node's mean daily basis, USD ${two(c.basis ?? 0)} (node_basis_daily, daily: the rule reads the hub's hours).` : ""}`;
  return (
    <span className="whitespace-nowrap">
      <Fig check={`allgrids|energy|${r.id}|da|${k}`} v={c.per} tip={tip} />
      {p.curtail !== "none" && p.curtail !== "interruptible" ? <span className="ml-2 text-xs" data-lost="1">off <Tp dotted={false} tip={`Hours of the ${t.held.toLocaleString("en-US")} held the load was off`}><Num check={`allgrids|lost|${r.id}|${k}`} raw={t.lost}>{t.lost.toLocaleString("en-US")}</Num></Tp> h</span> : null}
    </span>
  );
}

/** Session 703: the transmission cell. ERCOT: the profile's own four-peak charge, with the firm and the curtailing
 * charge beside it; elsewhere "not held", the large-load tariff that would fill it named on hover. */
function TxTd({ r, x }: { r: Row; x: SitingInputs }) {
  const c = cpCharge(SITING_DC, SITING_FILES, r, x);
  if ("why" in c) return <Words words={c.words} why={c.why} />;
  const k = profileKey(x), p = PROFILES[x.profile];
  const ivs = c.intervals.map((iv) => `${iv.local} (${iv.w === null ? "price not held" : iv.w ? "on" : "off"})`).join("; ");
  const base = `ERCOT's four summer peak intervals of ${c.year} (ercot_4cp_intervals) at the Commission's ${c.rate.year} rate, USD ${c.rate.value.toFixed(6)} per kW of four-peak demand a year (texas_transmission_matrix), over the ${Math.round(c.hours).toLocaleString("en-US")} hours a year the load runs${r.kind === "node" ? ` (${NODE_HUB}'s hours: the node table is daily)` : ""}. The charge is paid the year after the summer.`;
  // session 7203 (the read, row 7): "Your load" draws each wires utility's own transmission lines for the same load; the
  // two are readings of one charge and differ, so the hover names both (lib/datacenter/delivery.ts, the same function)
  const own = TEXAS_WIRES.map((u) => [u, deliveryStat(DELIVERY.rows, x.mw, `${slugOf(u)}:transmission`)] as const).filter((p): p is readonly [string, number] => p[1] !== undefined);
  const wires = own.length ? ` This is the Commission's rate for every wires utility together, not one utility's tariff: for a flat ${x.mw.toLocaleString("en-US")} MW load at transmission voltage the utilities' own transmission lines, as filed, sum to ${own.map(([u, v]) => `USD ${two(v)} per MWh at ${u}`).join(", ")} (texas_delivery_charges; "Your load", Delivery charges in Texas).` : "";
  // chain 1010, SIT-01: Texas's rule for a large new load decided the charge (lib/siting.ts, cpCharge): one figure, the
  // rule's note in its hover, and no "firm" or "off" beside it, since being off in the four intervals saves nothing
  if (c.rule && c.own !== null) {
    return (
      <span className="whitespace-nowrap" data-tx-rule={c.rule.factor.toFixed(4)}>
        <Fig check={`allgrids|tx|${r.id}|${k}`} v={c.own} tip={`${c.rule.note} So this ${x.mw.toLocaleString("en-US")} MW load pays the Commission's ${c.rate.year} rate, USD ${c.rate.value.toFixed(6)} per kW a year (texas_transmission_matrix), over the ${Math.round(c.hours).toLocaleString("en-US")} hours a year it runs, times ${c.rule.factor.toFixed(4)}: the greater of 1 and ${c.rule.floor} over its load factor. Being off in the four summer peak intervals no longer lowers it. The order: ${c.rule.url}.${wires}`} />
      </span>
    );
  }
  const firmTip = `Firm: the load's full demand in all four intervals. ${base}`;
  const curtTip = `Curtailing: a load off in the four intervals' hours, computed from its weights in those hours, not assumed. ${base}`;
  return (
    <span className="whitespace-nowrap">
      {c.own === null ? <Words words="not held" why={`The price of an interval's hour is not held, so the load's share in it cannot be computed. ${base}`} />
        : <Fig check={`allgrids|tx|${r.id}|${k}`} v={c.own} tip={`${p.label}: it ran in ${Math.round((c.share ?? 0) * 4)} of the four intervals of ${c.year} (${ivs}). ${base}${wires}`} />}
      <span className="ml-2 text-xs" data-tx-firm="1">firm <Fig check={`allgrids|tx|${r.id}|firm|${k}`} v={c.firm} tip={firmTip} /></span>
      {c.curtailing !== null ? <span className="ml-2 text-xs" data-tx-curtailing="1">off <Fig check={`allgrids|tx|${r.id}|curtailing|${k}`} v={c.curtailing} tip={curtTip} /></span> : null}
    </span>
  );
}
/** Session 703: the all-in cell, drawn only where energy, transmission and capacity are each held or zero by design. */
function AllInTd({ r, x }: { r: Row; x: SitingInputs }) {
  const a = allInCell(SITING_DC, SITING_FILES, r, x);
  if ("missing" in a) return a.words === "license needed" ? <Held table="iso_all_capacity_prices" why={`Computed where the capacity tables are held and drawn as "license needed": ${a.missing}`} /> : <Words words="not held" why={`Not every part is held: ${a.missing}`} />;
  return <Fig check={`allgrids|allin|${r.id}|${profileKey(x)}`} v={a.v} tip={`Energy USD ${two(a.parts.energy)}, transmission USD ${two(a.parts.transmission)} and capacity USD ${two(a.parts.capacity)} per MWh${r.grid === "ercot" ? " (ERCOT has no capacity market)" : ""}. No delivery, distribution, ancillary, loss or retail charge is in it. The prices are the market's as they were: what a load of ${x.mw.toLocaleString("en-US")} MW would itself do to them is not modelled.`} />;
}

/** A figure computed from an internal table: "license needed" in place, with the table and why on hover (session 408's
 * rule; the same words and mark as components/Num.tsx's held figures, so the value checker passes it by). */
function Held({ table, why }: { table: string; why: string }) {
  return <Tp tip={why} data={{ "license-held": table }}>license needed</Tp>;
}
const periodWords = (s: string, e: string) => `${s.slice(0, 10)} to ${e.slice(0, 10)}`;
/** Session 704: the capacity cell. No market: the words and why. Held: "license needed", with the zone, the auction and
 * the rule of conversion on hover. */
function CapTd({ r, x }: { r: Row; x: SitingInputs }) {
  const c = capacityCell(SITING_FILES, r, x);
  if ("zero" in c) return <Words words="no capacity market" why={`${c.zero} Counted as zero in energy, transmission and capacity added.`} />;
  if ("why" in c) return <Words words={c.words} why={c.why} />;
  const h = c.held;
  return <Held table={h.table} why={`The latest cleared capacity price for ${h.entity.split(":")[1]}${h.own ? "" : " (the system-wide price: the newest auction priced no zone of this row's own)"}: ${h.market.auction}, delivery ${periodWords(h.market.period_start, h.market.period_end)}, ${h.market.unit} (${h.table}, internal: ${h.market.license}). ${CAPACITY_RULE} Computed where the table is held; drawn as "license needed".`} />;
}

/** Session 705: the time to connect: the grid's median months from queue entry to operation (Berkeley Lab), and the
 * large-load path under it: the newest decided rule, ERCOT's approved large loads, and the measured waits (held). */
function ConnectTd({ r, x }: { r: Row; x: SitingInputs }) {
  const c = connectCell(SITING_FILES, r);
  const g = c.gen;
  const ruleTip = c.rule ? `The newest decided large-load rule held for ${GRID_NAMES[r.grid]}: ${c.rule.regulator}, docket ${c.rule.docket}, ${c.rule.date} (${c.rule.topic}). ${c.rule.read ?? ""} ${c.rule.url}${r.grid === "ercot" ? " No faster path for a controllable load is stated in the rules held." : ""}` : c.ruleWhy;
  return (
    <span className="inline-block text-right">
      {"median" in g && g.median !== null
        ? <span className="whitespace-nowrap"><Months check={`allgrids|connect|${r.id}`} v={g.median}
            tip={`Generation in ${GRID_NAMES[r.grid]}: the median months from queue entry to commercial operation of the ${g.n} requests that came online from ${g.from} to ${g.to} (${SITING_FILES.connect?.table ?? "interconnection_durations"}, from Berkeley Lab's Queued Up, ${g.vintage}), to the whole month; a quarter took under ${g.p25?.toFixed(0)} months, a quarter over ${g.p75?.toFixed(0)}. A generator's wait, not a load's: loads are not in this file.`} /></span>
        : <Words words="not held" why={"why" in g ? g.why : ""} />}
      {" "}
      <span className="block text-xs" data-connect-load="1">
        large load: {c.rule ? <Tp tip={ruleTip}>rule {c.rule.date.slice(0, 7)}</Tp> : <Words words="no rule held" why={ruleTip} />}
        {c.status ? <>, <Tp dotted={false} tip={`ERCOT's large loads approved to energize, MW, its report of ${c.status.day} (${c.status.document}; ercot_large_load_status): approved to connect, not a wait.`}><Num check={`allgrids|llapproved|${r.id}`} raw={c.status.approved}>{c.status.approved.toLocaleString("en-US")}</Num> MW approved</Tp></> : null}
        {"held" in c.wait ? <>, wait <Held table="large_load_waits" why={c.wait.held} /></> : null}
        {c.filed ? <>, <Tp tip={c.filed}>filed steps</Tp></> : null}
      </span>
      {/* chain 302 (session 7201): the row's utility's own large-load rule, opened under the table */}
      <RuleLine r={r} x={x} cell="connect" />
    </span>
  );
}

/** Session 706: headroom: the grid's demand growth (percent), generation under construction due in the next twelve
 * months (MW), and installed capacity against the last year's peak where the grid is whole states. */
function HeadroomTd({ r }: { r: Row }) {
  const g = demandGrowth(SITING_FILES.demand, r.grid), h = SITING_FILES.headroom, pl = h?.planned[r.grid], c = capacityOverPeak(SITING_FILES.demand, h, r.grid), m = reserveMargin(h, r.grid);
  return (
    <span className="inline-block text-right">
      {"pct" in g
        ? <span className="whitespace-nowrap"><Tp
            tip={`${GRID_NAMES[r.grid]}'s mean demand (EIA-930, ${g.ba}), ${monthWords(g.from)} to ${monthWords(g.to)}, ${Math.round(g.mw).toLocaleString("en-US")} MW, against the twelve months before, ${Math.round(g.before).toLocaleString("en-US")} MW: each month's mean weighted by its hours (eia930_demand_growth, "Your load"'s file data/demand_growth.json). The grid's own balancing authority, not the row's zone: sub-region demand is not in the tab's files. Weather is not removed.`}>
            {g.pct > 0 ? "+" : ""}<Num check={`allgrids|demand|${r.id}`} raw={g.pct}>{two(g.pct)}</Num></Tp> %</span>
        : <Words words="not held" why={g.why} />}
      {/* session 728: the zone's own growth, where EIA-930 names the zone (NYISO's and ISO-NE's) */}
      {(() => {
        const z = zoneGrowth(h, r);
        return z ? <span className="block text-xs" data-headroom-zone="1">zone <Tp dotted={false} tip={`${z.name}: its mean hourly demand in ${z.year}, ${Math.round(z.mean_mw).toLocaleString("en-US")} MW over the ${z.hours.toLocaleString("en-US")} hours EIA-930 gives, against ${z.prior}, ${Math.round(z.prior_mean_mw).toLocaleString("en-US")} MW over ${z.prior_hours.toLocaleString("en-US")} hours (eia930_subba_demand_hourly_${z.year} and _${z.prior}, sub-region ${z.subba}). A calendar year over the one before, so not the grid's window above it: the first half of ${z.year + 1} is not held by sub-region.`}>{z.pct > 0 ? "+" : ""}<Num check={`allgrids|zonegrowth|${r.id}`} raw={z.pct}>{two(z.pct)}</Num></Tp> % in {z.year}</span> : null;
      })()}
      {/* chain 800, hostile read D11, Samuel's word of 4 December 2026: the reserve margin leads the lines under the
          figure, and installed capacity over the peak follows it under its own name (it said "capacity 97% above peak",
          which read as a margin) */}
      <span className="block text-xs" data-headroom-reserve="1">
        {"peak" in m
          ? <Tp dotted={false} tip={`ERCOT's planning reserve margin for ${m.peak.label.toLowerCase()} at the report's peak load hour (hour ending ${m.peak.x_hour}): total capacity, ${Math.round(m.peak.capacity_mw).toLocaleString("en-US")} MW, less firm peak load, ${Math.round(m.peak.firm_peak_mw).toLocaleString("en-US")} MW, over firm peak load. ${m.net ? `At the peak net load hour (hour ending ${m.net.x_hour}), ${m.net.pct.toFixed(1)}%. ` : ""}Wind, solar and storage at ERCOT's ELCCs, not at nameplate. ${m.first_below_zero ? `The report's first season below zero at the peak load hour: ${m.first_below_zero.label.toLowerCase()}, ${m.first_below_zero.pct.toFixed(1)}%. ` : ""}A forecast: ERCOT's Capacity, Demand and Reserves report posted ${m.vintage} (${m.table}).`}>reserve margin <Num check={`allgrids|reservemargin|${r.id}`} raw={m.peak.pct}>{two(m.peak.pct)}</Num>%, {m.peak.label.toLowerCase()}</Tp>
          : (() => {
            // session 3802 (chain 215): the operator's own assessment where the ERW holds one (the CAISO's summer assessment)
            const rr = reserveReport(h, r.grid);
            if (!rr) return <Words words="reserve margin not held" why={m.why} />;
            const fg = rr.figures, pg = rr.pages;
            return <Tp dotted={false} tip={`The ${GRID_NAMES[r.grid]}'s own ${rr.period} assessment (${rr.document}): the planning reserve margin its model achieves in the tightest hour, ${fg.prm_achieved_pct.toFixed(1)}% (page ${pg.prm_achieved_pct})${fg.prm_required_pct !== undefined ? `, against the ${fg.prm_required_pct.toFixed(0)}% it finds is needed for one loss-of-load day in ten years (page ${pg.prm_required_pct})` : ""}${fg.capacity_surplus_mw !== undefined ? `; a surplus of ${Math.round(fg.capacity_surplus_mw).toLocaleString("en-US")} MW above that target (page ${pg.capacity_surplus_mw})` : ""}${fg.peak_forecast_mw !== undefined ? `, for a planned peak of ${Math.round(fg.peak_forecast_mw).toLocaleString("en-US")} MW (page ${pg.peak_forecast_mw})` : ""}. A forecast for the season by the operator's own method, not ERCOT's measure. Read through ${rr.table}.`}>reserve margin <Num check={`allgrids|reservereport|${r.id}`} raw={fg.prm_achieved_pct}>{fg.prm_achieved_pct.toFixed(1)}</Num>%, {rr.period}</Tp>;
          })()}
      </span>
      <span className="block text-xs" data-headroom-planned="1">
        {pl && h ? <Tp dotted={false} tip={`Generators under construction (EIA-860M status U, V or TS) in ${GRID_NAMES[r.grid]} due to operate from ${h.from} to ${h.to}, the twelve months after the table's vintage (${h.vintage}): ${pl.construction_n} generators. Approvals received, not under construction: ${Math.round(pl.approved_mw).toLocaleString("en-US")} MW; planned, approvals pending or not started: ${Math.round(pl.other_mw).toLocaleString("en-US")} MW. EIA-860M records no interconnection agreement; construction is the nearest it states (eia860m_planned_generators).`}><Num check={`allgrids|planned|${r.id}`} raw={pl.construction_mw}>{Math.round(pl.construction_mw).toLocaleString("en-US")}</Num> MW coming</Tp> : <Words words="no plan held" why={`No planned generator of ${GRID_NAMES[r.grid]} is in eia860m_planned_generators.`} />}
        {"pct" in c ? <>, <Tp dotted={false} tip={c.table === "grid_peak_vs_capacity"
          ? `${GRID_NAMES[r.grid]}'s operating generators' net summer capacity at the end of ${c.year}, ${Math.round(c.mw).toLocaleString("en-US")} MW (solar ${Math.round(c.parts?.solar ?? 0).toLocaleString("en-US")}, wind ${Math.round(c.parts?.wind ?? 0).toLocaleString("en-US")}, storage ${Math.round(c.parts?.storage ?? 0).toLocaleString("en-US")}, at their summer ratings), against its peak hour of ${c.peakYear}, ${Math.round(c.peak).toLocaleString("en-US")} MW: grid_peak_vs_capacity (built by the ERW from EIA-860M and EIA-930, by each generator's balancing authority). Not a reserve margin: no imports, outages or derates, and solar and wind at their ratings.`
          : `Installed net summer capacity of ${c.states.join(", ")} in ${c.year} (eia_state_capacity_annual), ${Math.round(c.mw).toLocaleString("en-US")} MW, over ${GRID_NAMES[r.grid]}'s peak demand of ${c.peakYear}, ${Math.round(c.peak).toLocaleString("en-US")} MW. Not a reserve margin.`}>installed capacity <Num check={`allgrids|capratio|${r.id}`} raw={c.pct}>{Math.round(c.pct).toLocaleString("en-US")}</Num>% over the {c.peakYear} peak, at rating</Tp></> : null}
      </span>
      {/* session 2923 (chain 153): generation with a signed interconnection agreement, not yet operating (Queued Up) */}
      {(() => {
        const sg = signedGeneration(h, r.grid);
        return (
          <span className="block text-xs" data-headroom-signed={"mw_signed" in sg ? "1" : "0"}>
            {"mw_signed" in sg
              ? <Tp dotted={false} tip={`Requests in ${GRID_NAMES[r.grid]}'s queue at the end of ${sg.queue_end.slice(0, 4)} with a signed interconnection agreement and no operation date: ${sg.projects_signed.toLocaleString("en-US")} requests, ${sg.signed_share_pct.toFixed(1)}% of the ${Math.round(sg.active_mw).toLocaleString("en-US")} MW still in the queue (${sg.active_projects.toLocaleString("en-US")} requests). Berkeley Lab and GridTracker's Queued Up, read through ${sg.table}; nameplate MW, a signed agreement is not a commitment to build.`}><Num check={`allgrids|signed|${r.id}`} raw={sg.mw_signed}>{Math.round(sg.mw_signed).toLocaleString("en-US")}</Num> MW signed</Tp>
              : <Words words="signed not held" why={sg.why} />}
          </span>
        );
      })()}
      {/* session 3785 (chain 212): how the ISO's own FERC-714 forecast of its summer peak moved between its last two filings */}
      {(() => {
        const fr = forecastRevision(h, r.grid);
        return (
          <span className="block text-xs" data-headroom-forecast={"summer_mw" in fr ? "1" : "0"}>
            {"summer_mw" in fr
              ? <Tp dotted={false} tip={`${GRID_NAMES[r.grid]}'s own forecast of its ${fr.year} summer peak, as it filed it on FERC Form 714 (Part 3, Schedule 2) for ${fr.report_year}, less its forecast of the same year filed for ${fr.prior_report_year}${fr.summer_pct === null ? "" : `: ${fr.summer_pct > 0 ? "+" : ""}${fr.summer_pct.toFixed(1)}% of the earlier figure`}. The ISO's planning area as a whole (respondent ${fr.respondent}), not this row's zone; a forecast, revised every year. Read through ${fr.table}.`}>{fr.year} peak forecast {fr.summer_mw > 0 ? "+" : ""}<Num check={`allgrids|forecast|${r.id}`} raw={fr.summer_mw}>{Math.abs(fr.summer_mw) < 10 ? fr.summer_mw.toFixed(1) : Math.round(fr.summer_mw).toLocaleString("en-US")}</Num> MW since the {fr.prior_report_year} filing</Tp>
              : <Words words="forecast revision not held" why={fr.why} />}
          </span>
        );
      })()}
      {/* session 2958 (chain 157): the active interconnection queue at the ISO's own snapshot */}
      {(() => {
        const qc = queueCell(h, r.grid);
        return (
          <span className="block text-xs" data-headroom-queue={"active_mw" in qc ? "1" : "0"}>
            {"active_mw" in qc
              ? <Tp dotted={false} tip={`${GRID_NAMES[r.grid]}'s interconnection queue as its ISO published it on ${qc.snapshot}: ${qc.active_count.toLocaleString("en-US")} active requests, nameplate MW (${qc.table}, from the ISO's own queue file). A request in the queue is not a plant that will be built.`}><Num check={`allgrids|queue|${r.id}`} raw={qc.active_mw}>{Math.round(qc.active_mw).toLocaleString("en-US")}</Num> MW in queue</Tp>
              : <Words words={qc.words} why={qc.why} />}
          </span>
        );
      })()}
    </span>
  );
}

/** Session 707: carbon: the eGRID subregion's CO2 rate (kg, lb under it); for a profile that runs in some hours, the
 * grid's hourly intensity over the hours it runs, where held, as the figure, the annual rate under it. */
function CarbonTd({ r, x }: { r: Row; x: SitingInputs }) {
  const c = carbonCell(SITING_DC, SITING_FILES, r, x);
  if ("why" in c) return <Words words={c.words} why={c.why} />;
  const k = profileKey(x), cf = SITING_FILES.carbon!;
  // session 7203 (the read of 16 November, row 12): PJM's words open with "the plants ...", so no second "The"
  const annualTip = `${/^the /.test(c.sub.words) ? `T${c.sub.words.slice(1)}` : `The ${c.sub.words}`}: its ${c.plants.toLocaleString("en-US")} plants' CO2 over their net generation in ${c.year} (egrid_power_plants, ${cf.vintage}), ${two(c.kg)} kg (${two(c.lb)} lb) per MWh generated, annual.`;
  return (
    <span className="inline-block text-right">
      {c.hourly
        ? <><span className="whitespace-nowrap"><Fig check={`allgrids|carbonh|${r.id}|${k}`} v={c.hourly.kg} tip={`The grid's hourly intensity (carbon_intensity_hourly, ${cf.hourly_variable}, kg CO2 per MWh consumed), weighted by the load over the ${c.hourly.hours.toLocaleString("en-US")} of the ${c.hourly.of.toLocaleString("en-US")} hours it runs where both are held: hourly, the grid's balancing authority, not the subregion. ${annualTip}`} /> kg</span>
            <span className="block text-xs" data-carbon-annual="1">annual <Tp dotted={false} tip={annualTip}><Num check={`allgrids|carbon|${r.id}`} raw={c.kg}>{two(c.kg)}</Num></Tp></span></>
        : <><span className="whitespace-nowrap"><Fig check={`allgrids|carbon|${r.id}`} v={c.kg} tip={`${annualTip}${c.hourlyWhy ? ` ${c.hourlyWhy}` : ""}`} /> kg</span>
            <span className="block text-xs" data-carbon-lb="1"><Tp dotted={false} tip={annualTip}><Num check={`allgrids|carbonlb|${r.id}`} raw={c.lb}>{two(c.lb)}</Num></Tp> lb</span></>}
    </span>
  );
}

/** Session 708: the utility: the largest seller to industry in the row's state inside the grid, its industrial revenue
 * per MWh and its industrial sales growth, the newest year held (EIA-861). */
function UtilityTd({ r, x }: { r: Row; x: SitingInputs }) {
  const c = utilityCell(SITING_FILES, r);
  if ("why" in c) return <span className="inline-block text-right"><Words words={c.words} why={c.why} /><RuleLine r={r} x={x} cell="utility" /></span>;
  if (c.county) return <CountyUtilityTd r={r} c={c} x={x} />;
  const u = c.u!;
  const tip = `${u.utility} (EIA utility ${u.number}), the largest of ${u.sellers} sellers to industry in ${c.state} inside ${GRID_NAMES[r.grid]} (balancing authority ${c.ba}) in ${c.year}: ${Math.round(u.sales_mwh).toLocaleString("en-US")} MWh to industry for USD ${Math.round(u.revenue_usd).toLocaleString("en-US")} (eia861_utility_sales, ${u.service === "Energy" ? "energy only: the wires utility bills delivery" : "bundled: energy and delivery"}). This row's name is not a place, so no county's service territory can be read for it: this is the state's largest seller, which in 4 of the 7 hub counties the ERW read is not the county's utility.`;
  // chain 800, hostile read D7, Samuel's word of 4 December 2026: the hover says what was found, not which machine or
  // session found it (it named the machine and the session)
  return (
    <span className="inline-block text-right">
      <Tp tip={tip} className="block max-w-[11rem] text-xs" dotted={false} data={{ "util-name": "1" }}><span className="block truncate">{u.utility}</span></Tp>
      <span className="whitespace-nowrap"><Fig check={`allgrids|utilrev|${r.id}`} v={c.rev} tip={tip} />{SERVICE_WORDS[u.service] ? <span className="ml-1 text-xs" data-util-kind={u.service}>{SERVICE_WORDS[u.service]}</span> : null}</span>
      {c.growth !== null ? <span className="block text-xs" data-util-growth="1"><Tp dotted={false} tip={`Industrial sales ${c.year} over ${c.prior}: ${Math.round(u.sales_mwh).toLocaleString("en-US")} against ${Math.round(u.sales_prior_mwh ?? 0).toLocaleString("en-US")} MWh.`}>{c.growth > 0 ? "+" : ""}<Num check={`allgrids|utilgrowth|${r.id}`} raw={c.growth}>{two(c.growth)}</Num></Tp> %</span> : null}
      <RuleLine r={r} x={x} cell="utility" />
    </span>
  );
}

/** Session 718: a row whose name is a place: its county's utilities (EIA-861's service territories), the first named, and
 * the largest seller to industry among them inside the row's grid, its revenue per MWh and growth. */
function CountyUtilityTd({ r, c, x }: { r: Row; c: Extract<ReturnType<typeof utilityCell>, { county: object }>; x: SitingInputs }) {
  const cu = c.county!, u = c.u;
  const others = cu.utilities.filter((x) => x.name !== u?.utility);
  const names = cu.utilities.map((x) => `${x.name}${x.ba.length ? ` (${x.ba.join(", ")})` : " (no sales row)"}`).join("; ");
  // session 7203 (the read, row 10): a grid's one row (PJM) names no place; its county is the ERW's choice for the row
  const where = r.kind === "grid"
    ? `${GRID_NAMES[r.grid]} is one row for the whole grid, which spans more than one state, and its name is no place. ${cu.county} County, ${cu.state} is the county the ERW chose to read for it, one county of the grid: its utilities are not the grid's`
    : `${cu.county} County, ${cu.state}, a county this row's name places it in`;
  const tip = u
    ? `${where}: EIA-861's service territories (utility_service_territories, ${cu.territory_year}) list ${cu.utilities.length}: ${names}. Of those that bill customers inside ${GRID_NAMES[r.grid]} (balancing authority ${cu.ba}), ${u.utility} sold most to industry in the state in ${c.year}: ${Math.round(u.sales_mwh).toLocaleString("en-US")} MWh for USD ${Math.round(u.revenue_usd).toLocaleString("en-US")} (${u.service === "Delivery" ? "delivery only: the charge for the wires, not the energy" : "bundled: energy and delivery"}; eia861_utility_sales). A utility with no sales row (a wires company that reports none) is listed and not priced.`
    : `${where}: EIA-861's service territories list ${names}. None of them bills industry inside ${GRID_NAMES[r.grid]} in eia861_utility_sales, so no revenue per MWh is drawn.`;
  return (
    <span className="inline-block text-right">
      <Tp tip={tip} className="block max-w-[11rem] text-xs" dotted={false} data={{ "util-name": "1" }}><span className="block truncate">{u?.utility ?? cu.utilities[0]?.name ?? cu.county}{others.length ? ` and ${others.length} more` : ""}</span></Tp>
      {u && c.rev !== null ? <span className="whitespace-nowrap"><Fig check={`allgrids|utilrev|${r.id}`} v={c.rev} tip={tip} />{SERVICE_WORDS[u.service] ? <span className="ml-1 text-xs" data-util-kind={u.service}>{SERVICE_WORDS[u.service]}</span> : null}</span> : <Words words="no sales row" why={tip} />}
      {u && c.growth !== null ? <span className="block text-xs" data-util-growth="1"><Tp dotted={false} tip={`Industrial sales ${c.year} over ${c.prior}: ${Math.round(u.sales_mwh).toLocaleString("en-US")} against ${Math.round(u.sales_prior_mwh ?? 0).toLocaleString("en-US")} MWh.`}>{c.growth > 0 ? "+" : ""}<Num check={`allgrids|utilgrowth|${r.id}`} raw={c.growth}>{two(c.growth)}</Num></Tp> %</span> : null}
      {/* session 2923 (chain 153): the county's wires company, which files no sales row (eia861_delivery_only) */}
      {(() => {
        const w = wiresUtility(SITING_FILES, r);
        return w ? (
          <span className="block text-xs" data-util-wires="1">wires <Tp dotted={false} tip={`${w.utility} (EIA utility ${w.number}), a delivery-only company among this county's utilities: EIA files it apart from the utilities that sell energy, so it is not ranked above. In ${w.year} it delivered ${Math.round(w.sales_mwh).toLocaleString("en-US")} MWh to industry across ${cu.state} for USD ${Math.round(w.revenue_usd).toLocaleString("en-US")} of delivery revenue (${w.table}): the charge for the wires, not the energy, and the company's figure across the state, not the county's.`}>USD <Num check={`allgrids|wiresrev|${r.id}`} raw={w.rev}>{two(w.rev)}</Num></Tp> {w.utility}</span>
        ) : null;
      })()}
      <RuleLine r={r} x={x} cell="utility" />
    </span>
  );
}

function RowHead({ r }: { r: Row }) {
  return (
    <th scope="row" className="px-3 py-1.5 text-left font-normal" data-row={r.id}>
      <span className="text-xs text-muted">{GRID_NAMES[r.grid]}</span>{" "}
      {r.blank ? <Tp tip={r.blank.why}>{r.label}</Tp> : r.label}
      {/* chain 1010, Part 2 (SIT-15): the four ERCOT zones of a city-owned or cooperative utility say so on their row */}
      {r.grid === "ercot" && r.kind !== "node" && utilityZone(SITING_FILES, r.region) ? <span className="block max-w-[34ch] whitespace-normal text-xs text-muted" data-utility-zone={r.region}>{UTILITY_ZONE_WORDS}</span> : null}
    </th>
  );
}

/** Session 709: what every ERCOT node shares, drawn once above the node table: the four-peak charge (paid on the hub's
 * hours), no capacity market, the grid's time to connect, headroom and carbon, and what the node tables do not hold. */
/** Session 717: what every node shares, as one sentence: the walk of the lab's path found the cells drawn here as they
 * are in the table (each a block of its own) broke the line into pieces. Each figure keeps its key and its tip. */
function SharedLine({ hub, x }: { hub: Row; x: SitingInputs }) {
  const k = profileKey(x);
  const c = cpCharge(SITING_DC, SITING_FILES, hub, x), con = connectCell(SITING_FILES, hub), g = demandGrowth(SITING_FILES.demand, hub.grid), cb = carbonCell(SITING_DC, SITING_FILES, hub, x);
  return (
    <p>
      Every node below is in ERCOT, and shares these, drawn once: the four-peak charge, paid on {NODE_HUB}&apos;s hours,{" "}
      {"why" in c ? <Words dotted words={c.words} why={c.why} /> : <>USD {c.own === null ? <Words dotted words="not held" why="The price of an interval's hour is not held." /> : <Fig dotted check={`allgrids|tx|${hub.id}|${k}`} v={c.own} tip={`This load's charge: it ran in ${Math.round((c.share ?? 0) * 4)} of the four intervals of ${c.year}, at the Commission's ${c.rate.year} rate.`} />} per MWh for this load (firm <Fig dotted check={`allgrids|tx|${hub.id}|firm|${k}`} v={c.firm} tip="On in all four intervals." />{c.curtailing !== null ? <>, off at the peaks <Fig dotted check={`allgrids|tx|${hub.id}|curtailing|${k}`} v={c.curtailing} tip="Off in the four intervals' hours, computed from its weights." /></> : null})</>};
      {" "}no capacity market (<Words dotted words="why" why="ERCOT is an energy-only market: it has no capacity market and no capacity charge." />);
      {" "}generators took a median of {"median" in con.gen && con.gen.median !== null ? <Months dotted check={`allgrids|connect|${hub.id}`} v={con.gen.median} tip={`From queue entry to operation, ${con.gen.n} requests online from ${con.gen.from} to ${con.gen.to} (lbnl_interconnection_queue).`} /> : <Words dotted words="not held" why={"why" in con.gen ? con.gen.why : ""} />} months to connect;
      {" "}demand grew {"pct" in g ? <>{g.pct > 0 ? "+" : ""}<Fig dotted check={`allgrids|demand|${hub.id}`} v={g.pct} tip={`ERCOT's mean demand (EIA-930, ERCO), ${monthWords(g.from)} to ${monthWords(g.to)}, over the twelve months before.`} /> percent</> : <Words dotted words="not held" why={g.why} />} on the year;
      {" "}carbon {"kg" in cb ? <><Fig dotted check={`allgrids|carbon|${hub.id}`} v={cb.kg} tip={`eGRID subregion ERCT, ${cb.year}: the plants' CO2 over their net generation.`} /> kg CO2 per MWh</> : <Words dotted words={cb.words} why={cb.why} />}.
    </p>
  );
}

function NodeShared({ x }: { x: SitingInputs }) {
  const hub = hubRows(SITING_FILES.index).find((r) => r.id === `ercot:${NODE_HUB}`)!;
  return (
    <div className="mb-3 max-w-4xl text-sm" data-node-shared="1">
      <SharedLine hub={hub} x={x} />
      <p className="mt-1">
        Not held for any node: its load zone, its settlement hub and its wires utility (TSP). node_basis_daily sets every node against {NODE_HUB} and names no zone or utility; <Words dotted words="not held" why="ERCOT publishes each settlement point's zone and hub in its settlement point mapping, and each node's TSP in its resource registration; neither is a table of the warehouse yet (docs/reviews/siting-gaps.md)." />.
      </p>
    </div>
  );
}

const usdWhole = (v: number) => Math.round(v).toLocaleString("en-US");
/** Session 710: A and B side by side, in "Your load"'s form (two columns, B less A, no verdict): every column's figure
 * where held, the load's year all-in in USD and its MWh, and the months to connect. */
function AbPanel({ x }: { x: SitingInputs }) {
  const ra = x.a ? rowOf(SITING_FILES, x.a) : undefined, rb = x.b ? rowOf(SITING_FILES, x.b) : undefined;
  if (!ra && !rb) return null;
  const k = profileKey(x), yk = yearKey(x);
  const cell = (r: Row | undefined, c: (typeof COLUMNS)[number]) => {
    if (!r) return "";
    const v = columnValue(SITING_DC, SITING_FILES, r, x, c.id);
    if (v === null) return <Words dotted words="not held" why="Not held for this row, or held under a license and drawn in its column as such: see the row in the table." />;
    const kind = c.id === "utility" ? SERVICE_WORDS[utilityKind(SITING_FILES, r) ?? ""] : "";
    return <><Num check={`allgrids|col|${c.id}|${r.id}|${k}`} raw={v}>{c.id === "connect" ? months(v) : two(v)}</Num>{kind ? <span className="ml-1 text-xs" data-util-kind="1">{kind}</span> : null}</>;
  };
  const diff = (c: (typeof COLUMNS)[number]) => {
    if (!ra || !rb) return "";
    const va = columnValue(SITING_DC, SITING_FILES, ra, x, c.id), vb = columnValue(SITING_DC, SITING_FILES, rb, x, c.id);
    // session 726: the utility line subtracts only like from like (bundled, delivery only, energy only)
    if (c.id === "utility" && va !== null && vb !== null && utilityKind(SITING_FILES, ra) !== utilityKind(SITING_FILES, rb))
      return <Words dotted words="not alike" why={`A's figure is ${SERVICE_WORDS[utilityKind(SITING_FILES, ra) ?? ""] || "bundled"} and B's ${SERVICE_WORDS[utilityKind(SITING_FILES, rb) ?? ""] || "bundled"}: ${UTILITY_KINDS_LINE}`} />;
    return va === null || vb === null ? "" : <>{vb - va > 0 ? "+" : ""}<Num check={`allgrids|diff|${c.id}|${ra.id}|${rb.id}|${k}`} raw={vb - va}>{c.id === "connect" ? months(vb - va) : two(vb - va)}</Num></>;
  };
  const year = (r: Row | undefined) => (r ? yearOf(SITING_DC, SITING_FILES, r, x) : null);
  const ya = year(ra), yb = year(rb);
  const yr = (r: Row | undefined, y: ReturnType<typeof year>) => (!r ? "" : y ? <Num check={`allgrids|year|${r.id}|${yk}`} raw={y.usd}>{usdWhole(y.usd)}</Num> : <Words dotted words="not held" why="Energy, transmission and capacity added is not drawn for this row: not every one of the three is held." />);
  const mwh = (r: Row | undefined, y: ReturnType<typeof year>) => (!r || !y ? "" : <Num check={`allgrids|mwh|${r.id}|${yk}`} raw={y.mwh}>{usdWhole(y.mwh)}</Num>);
  const name = (r: Row | undefined) => (r ? `${GRID_NAMES[r.grid]} ${r.region}` : "none chosen");
  const th = "px-3 py-1.5 text-right font-normal";
  return (
    <section className="mb-5" aria-label="A and B" data-allgrids-abpanel="1">
      <h3 className="mb-2 font-serif text-lg">A and B, side by side</h3>
      <div className="overflow-x-auto" role="region" aria-label="A and B, the table" tabIndex={0}>
        <table className="w-full border-collapse text-sm tabular-nums" style={{ minWidth: 520 }}>
          <thead><tr className="bg-accent text-white"><th scope="col" className="px-3 py-1.5 text-left font-normal">USD per MWh unless said</th><th scope="col" className={th}>A: {name(ra)}</th><th scope="col" className={th}>B: {name(rb)}</th><th scope="col" className={th}>B less A</th></tr></thead>
          <tbody>
            {COLUMNS.map((c) => (
              <tr key={c.id} className="border-b border-rule"><th scope="row" className="px-3 py-1.5 text-left font-normal">{c.head} <span className="text-xs text-muted">{c.unit === "USD per MWh" || c.head.endsWith(c.unit) ? "" : c.unit}</span></th>
                <td className="px-3 py-1.5 text-right">{cell(ra, c)}</td><td className="px-3 py-1.5 text-right">{cell(rb, c)}</td><td className="px-3 py-1.5 text-right">{diff(c)}</td></tr>
            ))}
            <tr className="border-b border-rule bg-paper"><th scope="row" className="px-3 py-1.5 text-left font-normal">A year of energy, transmission and capacity, USD, {x.mw.toLocaleString("en-US")} MW</th><td className="px-3 py-1.5 text-right">{yr(ra, ya)}</td><td className="px-3 py-1.5 text-right">{yr(rb, yb)}</td><td className="px-3 py-1.5 text-right">{ya && yb && ra && rb ? <>{yb.usd - ya.usd > 0 ? "+" : ""}<Num check={`allgrids|yeardiff|${ra.id}|${rb.id}|${yk}`} raw={yb.usd - ya.usd}>{usdWhole(yb.usd - ya.usd)}</Num></> : ""}</td></tr>
            <tr className="border-b border-rule"><th scope="row" className="px-3 py-1.5 text-left font-normal">Energy used a year, MWh</th><td className="px-3 py-1.5 text-right">{mwh(ra, ya)}</td><td className="px-3 py-1.5 text-right">{mwh(rb, yb)}</td><td /></tr>
          </tbody>
        </table>
      </div>
      <p className="mt-1 text-xs" data-ab-note="1">Each figure is the row&apos;s own in the table below, under the same load. Each is rounded to the cent after B less A is taken, so a difference can stand a cent from the two figures drawn. Months in the queue are the grid&apos;s generators&apos;, to the whole month (the column &quot;Generator queue, median months&quot;). The year&apos;s figure is energy, transmission and capacity per MWh times the energy the load uses in a year: its draw while running times the hours it runs.</p>
      {/* session 794 (chain 065): two ERCOT nodes as A and B, their monthly bases on one chart, each month keyed */}
      {ra?.kind === "node" && rb?.kind === "node" ? <NodePair a={ra} b={rb} /> : null}
    </section>
  );
}
/** Session 794 (chain 065): two ERCOT nodes side by side: each month's mean daily day-ahead basis to the hub on one chart
 * and in a table, each figure keyed; B less A for the basis spread (90th less 10th percentile) and the intraday swing. */
function NodePair({ a, b }: { a: Row; b: Row }) {
  const na = NODES.nodes.find((k) => `ercot:${k.id}` === a.id), nb = NODES.nodes.find((k) => `ercot:${k.id}` === b.id);
  if (!na || !nb) return null;
  const months = [...new Set([...Object.keys(na.dam_basis ?? {}), ...Object.keys(nb.dam_basis ?? {})])].sort();
  const pts = (n: typeof na) => months.filter((m) => n.dam_basis?.[m]).map((m) => ({ t: Date.UTC(+m.slice(0, 4), +m.slice(5, 7) - 1, 1) / 1000, v: n.dam_basis![m][0] }));
  const cell = (n: typeof na, r: Row, m: string) => (n.dam_basis?.[m] ? <Num check={`allgrids|nodemonth|${r.id}|${m}`} raw={n.dam_basis[m][0]}>{two(n.dam_basis[m][0])}</Num> : <Words dotted words="not held" why={`No day of ${m} is held for ${r.region} in node_basis_daily.`} />);
  const spread = na.pct && nb.pct ? (nb.pct[2] - nb.pct[0]) - (na.pct[2] - na.pct[0]) : null;
  const swing = na.swing && nb.swing ? nb.swing[0] - na.swing[0] : null;
  const sign = (v: number) => (v > 0 ? "+" : "");
  return (
    <div className="mt-4" data-node-pair="1">
      <h4 className="mb-1 text-sm font-semibold">The two nodes, month by month: mean daily day-ahead basis to {NODE_HUB}, USD per MWh</h4>
      <LineChart lines={[{ label: `A: ${a.region}`, color: "accent", points: pts(na) }, { label: `B: ${b.region}`, color: "var(--color-fuel-gas)", points: pts(nb) }]}
        unit="USD/MWh" height={220} x="month" ariaLabel={`${a.region} and ${b.region}: each month's mean daily day-ahead basis to ${NODE_HUB}, ${months[0]} to ${months.at(-1)}`} />
      <div className="mt-2 overflow-x-auto" role="region" aria-label="The two nodes by month" tabIndex={0}>
        <table className="w-full border-collapse text-sm tabular-nums" style={{ minWidth: 360 }}>
          <thead><tr className="border-b border-rule"><th scope="col" className="px-2 py-1 text-left font-normal">Month</th><th scope="col" className="px-2 py-1 text-right font-normal">A: {a.region}</th><th scope="col" className="px-2 py-1 text-right font-normal">B: {b.region}</th></tr></thead>
          <tbody>{months.map((m) => <tr key={m} className="border-b border-rule"><th scope="row" className="px-2 py-1 text-left font-normal">{m}</th><td className="px-2 py-1 text-right">{cell(na, a, m)}</td><td className="px-2 py-1 text-right">{cell(nb, b, m)}</td></tr>)}</tbody>
        </table>
      </div>
      <p className="mt-1 text-sm" data-node-pair-diff="1">
        B less A: the basis spread {spread === null ? "not held" : <>{sign(spread)}<Num check={`allgrids|nodediff|${a.id}|${b.id}|spread`} raw={spread}>{two(spread)}</Num></>}, the intraday swing {swing === null ? "not held" : <>{sign(swing)}<Num check={`allgrids|nodediff|${a.id}|${b.id}|swing`} raw={swing}>{two(swing)}</Num></>} USD per MWh (node_basis_daily; a month short of days is the table&apos;s, as the node list says).
      </p>
    </div>
  );
}
/** Session 710: the one headline line A drives, every figure a key, drawn only where held. */
function Headline({ x }: { x: SitingInputs }) {
  const r = x.a ? rowOf(SITING_FILES, x.a) : undefined;
  if (!r) return <p className="mb-3 max-w-3xl text-sm" data-allgrids-headline="0">Choose A and B under &quot;A and B, side by side&quot; in the box to set two rows beside each other; A sets this line.</p>;
  const y = yearOf(SITING_DC, SITING_FILES, r, x), c = connectCell(SITING_FILES, r), p = PROFILES[x.profile];
  return (
    <p className="mb-3 max-w-3xl font-serif text-xl leading-snug" data-allgrids-headline="1">
      A {p.label.toLowerCase()} load of {x.mw.toLocaleString("en-US")} MW at {GRID_NAMES[r.grid]} {r.region}
      {y ? <> pays USD <Num check={`allgrids|allin|${r.id}|${profileKey(x)}`} raw={y.allin}>{two(y.allin)}</Num> per MWh for energy, transmission and capacity, USD <Num check={`allgrids|year|${r.id}|${yearKey(x)}`} raw={y.usd}>{usdWhole(y.usd)}</Num> a year</> : <> has no figure for energy, transmission and capacity added (not every one of the three is held)</>}
      {"median" in c.gen && c.gen.median !== null ? <>; generators there took a median of <Num check={`allgrids|connect|${r.id}`} raw={c.gen.median}>{months(c.gen.median)}</Num> months in the queue</> : null}.
    </p>
  );
}

/** Session 711: a node's panel: its basis to the hub over the year (the 10th, 50th and 90th percentile of its days, and
 * each month's mean in the shared chart), its four-peak exposure, and its place: since session 1048 its county and zone
 * where ercot_node_places places it, and ERCOT's transmission projects in that county; its wires utility is not held. */
function NodePanel({ id, x }: { id: string; x: SitingInputs }) {
  const n = NODES.nodes.find((k) => `ercot:${k.id}` === id);
  if (!n) return null;
  const months = Object.entries(n.dam_basis ?? {}).sort(([a], [b]) => a.localeCompare(b));
  const close = `?${new URLSearchParams({ view: "allgrids", rows: "nodes" }).toString()}`;
  return (
    <section className="mb-4 border border-rule bg-paper px-4 py-3 text-sm" aria-label={`Node ${n.id}`} data-node-panel={id}>
      <h3 className="font-serif text-lg">{n.id} <span className="text-sm">({n.cls}{n.types ? `, ERCOT's resource types ${n.types}` : ""})</span> <a href={`/cost-of-power${close}`} className="ml-2 text-xs underline">Close</a>
        {/* session 724: a node as A or B of the hub table's panel, from the page (the trader's walk, step 8) */}
        <a href={sitingHref(x, { rows: "hubs", a: id })} className="ml-3 text-xs underline" data-node-set="a">Set as A</a>
        <a href={sitingHref(x, { rows: "hubs", b: id })} className="ml-2 text-xs underline" data-node-set="b">Set as B</a></h3>
      {n.pct ? (
        <p className="mt-1">
          Its daily day-ahead basis to {NODE_HUB}, {NODES.pct_from} to {NODES.pct_to} ({n.pct[3]} days held, node_basis_daily): one day in ten at or below USD{" "}
          <Num check={`allgrids|nodepct|${id}|10`} raw={n.pct[0]}>{two(n.pct[0])}</Num>, half at or below <Num check={`allgrids|nodepct|${id}|50`} raw={n.pct[1]}>{two(n.pct[1])}</Num>, nine in ten at or below <Num check={`allgrids|nodepct|${id}|90`} raw={n.pct[2]}>{two(n.pct[2])}</Num> per MWh.
        </p>
      ) : <p className="mt-1"><Words dotted words="not held" why="No day of day-ahead basis is held for this node in the twelve months." /></p>}
      {/* session 795 (chain 065): the nodes that settle alike, a fact of the table */}
      {n.same ? (
        <p className="mt-1" data-node-same="1">
          It settles at the same day-ahead prices as {n.same.join(", ")}: the same basis to {NODE_HUB} on every day node_basis_daily holds for {n.same.length === 1 ? "both" : "them"} ({NODES.first} to {NODES.last}), and the same days. The table does not say why.
        </p>
      ) : null}
      {/* session 746 (chain 063): the node's day-ahead intraday swing, the same twelve months */}
      {n.swing ? (
        <p className="mt-1" data-node-swing="1">
          Its day-ahead intraday swing, each day&apos;s four dearest hours&apos; mean less its four cheapest ({n.swing[3]} days, node_basis_daily, dam_spread_4h): USD{" "}
          <Num check={`allgrids|nodeswing|${id}`} raw={n.swing[0]}>{two(n.swing[0])}</Num> per MWh on a mean day, one day in ten at or below <Num check={`allgrids|nodeswing|${id}|10`} raw={n.swing[1]}>{two(n.swing[1])}</Num>, nine in ten at or below <Num check={`allgrids|nodeswing|${id}|90`} raw={n.swing[2]}>{two(n.swing[2])}</Num>.
        </p>
      ) : null}
      {months.length >= 2 ? (
        <div className="mt-2" data-node-chart="1">
          <span className="text-xs">Each month&apos;s mean daily basis, USD per MWh, {months[0][0]} to {months.at(-1)![0]}:</span>
          <InlineSpark values={months.map(([m, v]) => ({ t: `${m}-01`, v: v[0] }))} label={`${n.id}: mean daily day-ahead basis to ${NODE_HUB} by month`} width={320} height={48} />
        </div>
      ) : null}
      <ul className="mt-2 list-disc pl-5">
        <li>Four peaks: as every node, the charge on {NODE_HUB}&apos;s hours, above the list. Its own price in the four intervals of summer 2025 is <Words dotted words="not held" why="node_basis_daily begins on 1 October 2025, after the summer; and it holds days, not the 15-minute intervals." />.</li>
        {/* session 1048 (chain 072): its county and zone where ercot_node_places places it, and ERCOT's projects in that county */}
        {n.county && n.zone ? (
          <li data-node-place="1">Its county and load zone: {n.county} County, {n.zone} zone, as ERCOT&apos;s Capacity, Demand and Reserves report gives every unit at its station ({NODES.places?.table ?? "ercot_node_places"}; the match of the report&apos;s unit codes to the node&apos;s name is the ERW&apos;s). Its wires utility: <Words dotted words="not held" why="The CDR names no EIA plant number, so the plant's owner and wires utility cannot be joined without a guess (docs/methods/ercot_node_places.md)." />.</li>
        ) : (
          <li data-node-place="0">Its county and load zone: <Words dotted words="not placed" why={`ercot_node_places does not place this node. ${NODES.places?.words ?? "No table of the warehouse places it."}`} />.</li>
        )}
        {n.county && NODES.projects ? (() => {
          const pj = NODES.projects.counties[n.county];
          return pj ? (
            <li data-node-projects="1">ERCOT&apos;s transmission project phases with an end in {n.county} County ({NODES.projects.table}, the owners&apos; report {NODES.projects.workbook.replace(/^.*AS OF (\d{1,2})\/(\d{1,2})\/(\d{4}).*$/, (_, m: string, d: string, y: string) => `of ${y}-${m.padStart(2, "0")}-${d.padStart(2, "0")}`)}): <Num check={`allgrids|nodeprojects|${id}|future`} raw={pj.future}>{pj.future}</Num> future, <Num check={`allgrids|nodeprojects|${id}|planned`} raw={pj.planned}>{pj.planned}</Num> planned, <Num check={`allgrids|nodeprojects|${id}|completed`} raw={pj.completed}>{pj.completed}</Num> completed.{pj.next ? <> The earliest in-service date among the future and planned: {pj.next.date}, {pj.next.title || "a phase with no title"}{pj.next.kv ? ` (${pj.next.kv} kV` : " ("}{pj.next.owner ? `${pj.next.kv ? ", " : ""}${pj.next.owner})` : ")"}.</> : null} A project in the county is not a project at the node.</li>
          ) : <li data-node-projects="0">ERCOT&apos;s transmission projects in {n.county} County: none in {NODES.projects.table}.</li>;
        })() : null}
        {/* session 1069 (chain 073): ERCOT's planned generation in the node's county */}
        {n.county && NODES.planned?.counties[n.county] ? (() => {
          const pg = NODES.planned!.counties[n.county!], w = (v: number) => Math.round(v).toLocaleString("en-US");
          return pg.construction_n + pg.approved_n + pg.other_n ? (
            <li data-node-planned="1">ERCOT&apos;s generators due to operate in {n.county} County from {NODES.planned!.from} to {NODES.planned!.to} ({NODES.planned!.table}, EIA-860M of {NODES.planned!.vintage}, nameplate MW): <Num check={`allgrids|nodeplanned|${id}|construction`} raw={pg.construction_mw}>{w(pg.construction_mw)}</Num> MW under construction ({pg.construction_n}), <Num check={`allgrids|nodeplanned|${id}|approved`} raw={pg.approved_mw}>{w(pg.approved_mw)}</Num> MW with approvals ({pg.approved_n}), <Num check={`allgrids|nodeplanned|${id}|other`} raw={pg.other_mw}>{w(pg.other_mw)}</Num> MW planned otherwise ({pg.other_n}). Generation in the county is not generation at the node.</li>
          ) : <li data-node-planned="0">ERCOT&apos;s generators due to operate in {n.county} County from {NODES.planned!.from} to {NODES.planned!.to}: none in {NODES.planned!.table} (EIA-860M of {NODES.planned!.vintage}).</li>;
        })() : (
          <li data-node-planned="-">The planned generation in its county (eia860m_planned_generators): <Words dotted words="not placed" why="The node has no county in ercot_node_places, so no county's generators can be counted for it." />.</li>
        )}
      </ul>
    </section>
  );
}

/** Chain 830 (window 3): what each column head's "i" says beside the column's own words: the hover each figure and each
 * cell's words keep, now that no dotted rule marks them (Samuel's look). */
const CELL_TIP = "Each figure, and the words a cell draws where none is held, opens its own window, source or reason on hover and on focus.";
const ROW_TIP = "One row a hub or load zone the page's price files hold, then one row a grid whose prices are held for a license. A held row's name opens why on hover and on focus.";
/** Chain 830 (window 3): the hub table's heads. The energy column is two, "Day-ahead" and "Real time", for the flat load
 * whose cell drew both; a profile's cell draws the day-ahead price only (its run hours are day-ahead hours), so it keeps
 * one column, headed "Day-ahead". The two stay side by side wherever the sort puts the energy column. Every other head is
 * the column's own (lib/siting.ts, COLUMNS). */
type Head = { key: string; head: string; tip: string };
function tableHeads(cols: readonly (typeof COLUMNS)[number][], x: SitingInputs): Head[] {
  return cols.flatMap((c): Head[] => {
    const own = { key: c.id, head: c.head, tip: `${c.tip} ${c.unit}.` };
    if (c.id !== "energy") return [own];
    const da = { ...own, head: "Day-ahead" };
    if (x.profile !== "datacenter") return [{ ...da, tip: `The day-ahead price over the hours the load runs (each figure's hover names its months and the profile's rule), with the hours it was off beside it where the profile turns it off; an ERCOT node is its hub under the same rule plus its mean daily basis (node_basis_daily). ${c.unit}.` }];
    return [da, { key: "energy-rt", head: "Real time", tip: `The real-time price over the last twelve whole months held, a flat load, from the page's own hourly files (lib/datacenter.ts, as "Your load" computes it). Empty where twelve whole months of real time are not held for the row. ${c.unit}.` }];
  });
}

export function AllGridsView({ q }: { q: Record<string, string | undefined> }) {
  const x = sitingInputs(q);
  const hubs = hubRows(SITING_FILES.index), nodes = nodeRows(NODES), priced = pricedRows(SITING_DC, SITING_FILES);
  const p = PROFILES[x.profile];
  // ruling B2 (Samuel, 6 December 2026): a held grid is one row, after every priced row whatever the sort
  const table = tableRows(hubs), heldGrids = heldGridRows(hubs);
  const shown = x.rows === "hubs" ? shownRows(SITING_DC, SITING_FILES, hubs, x) : [];
  // session 717: the column the table is sorted by is drawn first, beside the rows' names (the walk found it off the
  // screen to the right on a laptop); the order of the others is kept
  const cols = x.sort === "name" ? COLUMNS : [...COLUMNS.filter((c) => c.id === x.sort), ...COLUMNS.filter((c) => c.id !== x.sort)];
  const heads = tableHeads(cols, x);
  return (
    <div className="grid gap-8 lg:grid-cols-[290px_minmax(0,1fr)]" data-no-usage="1" data-allgrids="1">
      <aside>
        <InputPanel title="Your load">
          {/* ruling B2: the lists hold the rows the table draws with figures; a held hub set as A or B stays in them */}
          <AllGridsForm x={x} rows={[...hubs.filter((r) => !r.blank || r.id === x.a || r.id === x.b).map((r) => ({ id: r.id, label: `${GRID_NAMES[r.grid]} ${r.label}` })),
            // session 724: a node set as A or B stays in the lists, so Show keeps it
            ...[...new Set([x.a, x.b])].filter((v): v is string => !!v && nodes.some((r) => r.id === v)).map((v) => ({ id: v, label: `ERCOT ${v.split(":")[1]} (node)` }))]} />
        </InputPanel>
      </aside>
      <div className="min-w-0">
        {/* session 14000 (look B, the mockup "AllGrids"): the priced rows, the grids priced and the rows in all, each with its
            check key as in the count line, as the tab's headline figure; the load in one sentence under it */}
        {x.rows === "hubs" ? (
          <div className="mb-4" data-allgrids-figures="1">
            <HeadlineFigure label="All grids" unit="hubs and load zones priced"
              value={<Num check="allgrids|rows|priced" raw={priced.rows.length}>{priced.rows.length.toLocaleString("en-US")}</Num>}
              secondary={[
                { label: "grids priced", value: <><Num check="allgrids|rows|pricedgrids" raw={priced.grids.length}>{priced.grids.length.toLocaleString("en-US")}</Num> of {GRID_ORDER.length}</> },
                { label: "rows in all", value: <Num check="allgrids|rows|table" raw={table.length}>{table.length.toLocaleString("en-US")}</Num> },
              ]}
              sentence={<span className="font-sans text-base font-normal">{/^[aeiou]/i.test(p.label) ? "An" : "A"} {p.label.toLowerCase()} load of {x.mw.toLocaleString("en-US")} MW at a load factor of {x.lf.toFixed(2)}, {CURTAIL_WORDS[p.curtail]}{x.strike !== null ? ` (USD ${x.strike.toLocaleString("en-US")} per MWh)` : ""}.</span>} />
          </div>
        ) : null}
        <CountFold on={x.rows === "hubs"}>
        <p className="mb-3 max-w-3xl text-sm" data-allgrids-count={x.rows}>
          {x.rows === "nodes"
            ? <>Every ERCOT node of node_basis_daily that is neither a hub nor a load zone: <Num check="allgrids|rows|nodes" raw={nodes.length}>{nodes.length.toLocaleString("en-US")}</Num> nodes, from {NODES.first} to {NODES.last}.</>
            // chain 800, hostile read D9, Samuel's word of 4 December 2026: the line says first how many rows carry a price
            // and in how many grids, each counted from the rows (lib/siting.ts, pricedRows), then the rows in all
            : <><Num check="allgrids|rows|priced" raw={priced.rows.length}>{priced.rows.length.toLocaleString("en-US")}</Num> priced rows, in <Num check="allgrids|rows|pricedgrids" raw={priced.grids.length}>{priced.grids.length.toLocaleString("en-US")}</Num> of the {GRID_ORDER.length} grids ({priced.grids.map((g) => `${GRID_NAMES[g]} ${priced.rows.filter((r) => r.grid === g).length}`).join(", ")}); {heldGrids.length.toLocaleString("en-US")} grids held for a license, one row each ({heldGrids.map((r) => GRID_NAMES[r.grid]).join(", ")}): <Num check="allgrids|rows|table" raw={table.length}>{table.length.toLocaleString("en-US")}</Num> rows in all.</>}
          {" "}{/^[aeiou]/i.test(p.label) ? "An" : "A"} {p.label.toLowerCase()} load of {x.mw.toLocaleString("en-US")} MW at a load factor of {x.lf.toFixed(2)}, {CURTAIL_WORDS[p.curtail]}{x.strike !== null ? ` (USD ${x.strike.toLocaleString("en-US")} per MWh)` : ""}.
        </p>
        </CountFold>
        <RowToggle x={x} hubs={table.length} nodes={nodes.length} />
        <RegionsJump />
        {x.rows === "hubs" ? <><Headline x={x} /><AbPanel x={x} /></> : null}
        {x.rows === "nodes" ? (
          <>
            <NodeShared x={x} />
            {q.node ? <NodePanel id={q.node} x={x} /> : null}
            <AllGridsNodes columns={nodeColumns(nodeTable(SITING_DC, SITING_FILES, x))} pkey={profileKey(x)} datacenter={x.profile === "datacenter"} open={q.node ?? null}
              short={shortMonthsWords(nodeShortMonths(NODES))} find={q.nq ?? ""} cls={q.ncls ?? ""} county={q.ncounty ?? ""} zone={q.nzone ?? ""}
              csvHead={[`Energy Research Warehouse (ERW): the ERCOT nodes of the All grids view of /cost-of-power ("Datacenters"), ${sitingHref(x, { rows: "nodes" })}`,
                `${/^[aeiou]/i.test(p.label) ? "An" : "A"} ${p.label.toLowerCase()} load of ${x.mw} MW at a load factor of ${x.lf.toFixed(2)}; energy is ${NODE_HUB}'s day-ahead price over its twelve whole months plus the node's mean daily basis (node_basis_daily, ${NODES.first} to ${NODES.last}); USD per MWh`,
                `${NODES.places ? `County and zone: ${NODES.places.table}, ERCOT's Capacity, Demand and Reserves report's units at the node's station; ${NODES.places.matched} of ${NODES.places.of} nodes placed, the rest blank. ` : ""}Method: docs/methods/siting.md. Downloaded from the page: the rows shown, in the page's own figures.`]}
              sort={(NODE_SORTS as readonly string[]).includes(q.nsort ?? "") ? (q.nsort as NodeSort) : "node"} dir={q.ndir === "desc" ? "desc" : "asc"} />
          </>
        ) : (
        <div className="overflow-x-auto" role="region" aria-label="All grids" tabIndex={0} data-allgrids-table="1">
          <table className="w-full border-collapse text-left text-sm tabular-nums" style={{ minWidth: 960 }}>
            <caption className="sr-only">What a {p.label.toLowerCase()} load pays, when it connects and how clean the power is, at every hub and zone</caption>
            {/* chain 830 (window 3), Samuel's look: one "i" a column head (the shared Tip) in place of a dotted rule under
                every figure, the energy column split into day-ahead and real time, and rows 34 px high as CostTable's
                (a cell of several lines, as Time to connect or Headroom, still grows its row) */}
            <thead>
              <tr className="h-[34px] bg-accent text-white">
                <th scope="col" className="px-3 py-1.5 font-normal">Grid and region<Tip label="Grid and region" id="allgrids-col-region">{ROW_TIP}</Tip></th>
                {heads.map((c) => (
                  <th key={c.key} scope="col" className="px-3 py-1.5 text-right font-normal" data-col={c.key}>
                    {c.head}<Tip label={c.head} id={`allgrids-col-${c.key}`}>{c.tip} {CELL_TIP}</Tip>
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {shown.map((r) => r.blank ? (
                // ruling B2: a held grid, one row: its name and "license needed" beside it, why on hover, the columns empty;
                // no figure. The words stand in the row's head, so a phone, which scrolls the columns sideways, reads them
                <tr key={r.id} className="h-[34px] border-b border-rule" data-allgrids-row={r.id} data-allgrids-heldgrid={r.grid}>
                  <th scope="row" className="px-3 py-1.5 text-left font-normal" data-row={r.id}>{GRID_NAMES[r.grid]}{" "}<span className="ml-1" data-held-words="1"><Words words={r.blank.words} why={r.blank.why} /></span></th>
                  <td colSpan={heads.length} className="px-3 py-1.5" data-cell="held" />
                </tr>
              ) : (
                <tr key={r.id} className="h-[34px] border-b border-rule" data-allgrids-row={r.id}>
                  <RowHead r={r} />
                  {heads.map((c, ci) => <td key={c.key} className="px-3 py-1.5 text-right" data-cell={c.key} data-opens={ci < 4 ? "right" : undefined}>{c.key === "energy-rt" ? <EnergyRtTd r={r} e={energyCell(SITING_DC, SITING_FILES, r)} />
                    : c.key === "energy" ? (x.profile === "datacenter" ? <EnergyTd r={r} e={energyCell(SITING_DC, SITING_FILES, r)} /> : <ProfileTd r={r} x={x} />)
                    : c.key === "transmission" ? <TxTd r={r} x={x} /> : c.key === "capacity" ? <CapTd r={r} x={x} /> : c.key === "connect" ? <ConnectTd r={r} x={x} /> : c.key === "headroom" ? <HeadroomTd r={r} /> : c.key === "carbon" ? <CarbonTd r={r} x={x} /> : c.key === "utility" ? <UtilityTd r={r} x={x} /> : c.key === "allin" ? <AllInTd r={r} x={x} /> : null}</td>)}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        )}
        {/* session 14000 (look B, the mockup "AllGrids"): the sort line and the download stand under the table, as the
            mockup's "17 of 48 rows ... Download" does, so the figure and the table are read first */}
        {x.rows === "hubs" ? (
          <p className="mb-2 mt-3 text-sm" role="status" data-allgrids-sort={`${x.sort}|${x.dir}`}>
            Sorted by {SORT_WORDS[x.sort]}{x.sort === "name" ? (x.dir === "asc" ? ", A to Z" : ", Z to A") : x.dir === "desc" ? ", largest first; a row with no figure after them, the held grids last" : ", smallest first; a row with no figure after them, the held grids last"}.
            {" "}{shown.length} of {table.length} rows shown{x.grids.length ? `, in ${x.grids.map((g) => GRID_NAMES[g]).join(", ")}` : ""}{x.kind !== "all" ? `, ${x.kind === "zone" ? "load zones" : "hubs"} only` : ""}{x.band ? `, energy from USD ${x.band[0]} to ${x.band[1]} per MWh` : ""}{x.held ? ", every cost part held" : ""}. The order is the column&apos;s, not a ranking of sites.
          {x.sort === "utility" ? <> {UTILITY_KINDS_LINE}</> : null}
          </p>
        ) : null}
        {/* session 793 (chain 065): the rows shown, downloaded in the page's own figures and words */}
        {x.rows === "hubs" ? (
          <AllGridsDownload
            head={[`Energy Research Warehouse (ERW): the All grids view of /cost-of-power ("Datacenters"), ${sitingHref(x)}`,  // session 14000 (question 18): the page's name and "view", as the menu and the cards say
              `${/^[aeiou]/i.test(p.label) ? "An" : "A"} ${p.label.toLowerCase()} load of ${x.mw} MW at a load factor of ${x.lf.toFixed(2)}; USD per MWh unless a column says otherwise; a cell the page draws in words is written as those words`,
              `Tables: ${[...new Set(COLUMNS.flatMap((c) => c.tables))].join(", ")}. Method: docs/methods/siting.md.`]}
            columns={["row", "grid", "region", ...COLUMNS.map((c) => ({ energy: "energy_usd_mwh", transmission: "transmission_usd_mwh", capacity: "capacity_usd_mwh", connect: "connect_months", headroom: "demand_growth_pct", carbon: "carbon_kg_mwh", utility: "utility_usd_mwh", allin: "allin_usd_mwh" } as Record<string, string>)[c.id] ?? c.id), "utility_kind"]}
            rows={shown.map((r) => r.blank ? [r.id, GRID_NAMES[r.grid], "", ...COLUMNS.map(() => r.blank!.words), ""] : [r.id, GRID_NAMES[r.grid], r.region, ...COLUMNS.map((c) => columnWords(SITING_DC, SITING_FILES, r, x, c.id) ?? columnValue(SITING_DC, SITING_FILES, r, x, c.id)),
              ({ Bundled: "bundled", Delivery: "delivery only", Energy: "energy only" } as Record<string, string>)[utilityKind(SITING_FILES, r) ?? ""] ?? ""])} />
        ) : null}
        <p className="mt-2 max-w-3xl text-xs" data-allgrids-method="1">
          One row a hub, zone or node; one column a question. Each column is computed from the warehouse&apos;s own tables, by the same arithmetic as &quot;Your load&quot;.
          {" "}<Link href="/data/methods/siting">Method note</Link>.
        </p>
        {/* chain 1010, Part 2 (QRY-11): the tab holds two carbon rates that are not the same measure, and says so between
            them: the table above draws EPA's (the plants of the area, the year of data/siting/carbon.json), the section
            below the ERW's (CO2 of the power consumed over demand, EIA's hourly estimates, the regions files' period) */}
        {SITING_FILES.carbon ? (
          <p className="mt-2 max-w-3xl text-sm" role="note" data-two-carbon={SITING_FILES.carbon.data_year}>
            Two carbon rates stand on this page. The one above is EPA&apos;s for the area&apos;s plants in {SITING_FILES.carbon.data_year}. The one below is ERW&apos;s for the power used there in the last twelve months, imports included.
          </p>
        ) : null}
      </div>
      {/* chain 780 (session 11600): the places side by side, a row a region, an operator or a large balancing authority and a
          column a count, from the data machine's regions files (docs/state/page_files_siting_regions.md) */}
      <RegionsSection q={q} />
      {/* chain 302 (session 7201): US utilities' large-load rules, the 90 days of changes, and the way to the states' laws */}
      <LargeLoadSection q={q} x={x} />
    </div>
  );
}
