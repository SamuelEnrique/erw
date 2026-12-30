// Chain 1001 (session 43000): the home page as the front page of a newspaper of record. The spec: docs/design/front_spec.md. Design only:
// it lands only if Samuel picks it. The words' figures come from facts.ts; the looks are in front.css.
import Link from "next/link";
import type { Metadata } from "next";
import { IBM_Plex_Mono, IBM_Plex_Sans, Source_Serif_4 } from "next/font/google";
import { todayPacific } from "@/lib/dailyrules";
import { Board } from "./Board";
import { Edition } from "./Edition";
import { Lead } from "./Lead";
import { OneDay, YearStrips } from "./Features";
import { type Row, HOURS, REACH, before, board14, cheapFirst, cold, counts, day, daysFrom, exchanges, edges, faults, hours, index, lead, links, map, mix, month, mover, spike, n0, n1, nameOf, hourWord, pictures, span, regions, stale, the, unseen, usDemand, week, weekday, years } from "./facts";
import "./front.css";

const serif = Source_Serif_4({ variable: "--f-serif", subsets: ["latin"], style: ["normal", "italic"], axes: ["opsz"] });
const sans = IBM_Plex_Sans({ variable: "--f-sans", subsets: ["latin"], weight: ["400", "500", "600"] });
const mono = IBM_Plex_Mono({ variable: "--f-mono", subsets: ["latin"], weight: ["400", "500"] });

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "Energy Research Warehouse" }, robots: { index: false, follow: false } };

// Chain 1011 (session 49200, Samuel's word of 30 December 2026: games stay): "Games" is the tenth link. Main's Games menu is a list whose
// first entry is the battery game (lib/pages.ts), so the link leads there.
const SECTIONS: [string, string][] = [["Prices", "/board"], ["The grid", "/grid"], ["Datacenters", "/cost-of-power"], ["Storage", "/storage"], ["Policy", "/policy"], ["Research", "/research"], ["Forecast", "/forecast"], ["Games", "/play/battery"], ["Data", "/data"], ["About", "/about"]];
/** Chain 1011, while the three designs are previews to click through: this page's own doors to the grid and the price board open their
 *  previews, as the two section pages open each other (grid/Sheet.tsx). The index below still names the tools at their real addresses.
 *  When a design lands as the real page, its entry goes from this list. */
const PREVIEW: Record<string, string> = { "/board": "/design/board", "/grid": "/design/grid" };
/** The price strips' places, in words; a place not named here keeps its publisher's code. */
const HUB: Record<string, string> = { LZ_NORTH: "north load zone", "TH_SP15_GEN-APND": "SP15 trading hub", SPPNORTH_HUB: "North hub" };
/** The hour at which the most days peaked: the chart's tallest bar. */
const commonest = (shares: number[]) => shares.indexOf(Math.max(...shares));

// [address, name, what it does with one figure of its own: {f} the figure, {d} its date, {e} the last month of its span, {y} the year it is set against, all from front.json].
// The first of a group leads it, with a small picture drawn from its own file.
const TOOLS: { group: string; items: [string, string, string][] }[] = [
  { group: "What energy costs", items: [
    ["/cost-of-power", "A datacenter\u2019s power", "Bought around the clock in north Texas, power averaged {f} a MWh wholesale in the year to {e}, before delivery and taxes. The dearest hour, {m}, averaged {p}."],
    ["/board", "The price board", "{f} prices, rates and volumes on one page."],
    ["/prices", "Power prices", `Hubs in Texas, California and the Plains. North Texas\u2019s dearest hour in the year to ${month(years[0].to).split(" ")[0]} cost {f} a MWh.`],
    ["/cost-of-power/seller", "What a generator earns", "See whether a new plant would cover its debt at market prices. Texas solar earned {f} a MWh in {t}."],
    ["/learn/bill", "What is on a bill", "{n} sample bills from California and Texas, explained line by line at rates read by {t}."],
    ["/severance", "Severance tax", "What three oil states take. In Texas the base rate has been {f} of a barrel\u2019s value since {t}."]] },
  { group: "Supply and demand", items: [
    ["/grid", "The grid", "The Lower 48 used {f} in the week\u2019s highest hour, on {d}, {p} of it in {m}. See who makes it, who moves it and who uses it."],
    ["/congestion", "Congestion", "Where the wires were full, and what it did to prices: {f} limits reached in SPP\u2019s day-ahead market in {y}."],
    ["/demand", "Demand growth", "Growth by grid, with the weather and without it. Texas\u2019s main grid used {f} more power in {t} than in {y}."],
    ["/forecast", "The ERW forecast", "Our forecast of the next day\u2019s demand. On average it misses by {q}."],
    ["/curtailment", "Curtailment", "Sun and wind switched off: on California\u2019s main grid, at least {f} from {t}."],
    ["/supply", "Tighter or looser", "Stocks against past years. Commercial crude: {f} barrels on {t}, {y} than a year before."]] },
  { group: "Plants, owners, places", items: [
    ["/storage", "Storage", "Batteries had reached {f} by {d}. The page shows where they are, how fast they came and who owns the most."],
    ["/map", "The project map", "Find any of {f} generators and batteries on EIA\u2019s {t} list of operating units, or any of those planned."],
    ["/queues/places", "Queues", "At the end of {t}, {f} was waiting to connect in the West and the Southeast, outside the seven big grids."],
    ["/companies", "Companies", "Look up any of {f} companies and read the public records that name it, gathered by {t}."],
    ["/states", "Every state", "What makes each state\u2019s power, by month and by year. Gas made {f} of the country\u2019s in the year to {t}."],
    ["/industry", "Industry", "Use by state and by trade. Industry, farms, mines and builders took {f} in {t}, electricity losses aside."]] },
  { group: "To read, ask and replay", items: [
    ["/research", "Research", `In ${pictures.peakHour.from} Texas power was most often at its dearest at ${hourWord(commonest(pictures.peakHour.then))}; in ${pictures.peakHour.to}, at {h}. One of {n} studies, each with its data.`],
    ["/ask", "Ask", "On {t} we asked how much solar California\u2019s main grid switched off in 2024. The answer: {f}."],
    ["/policy", "Policy", "What companies file and what regulators propose, decide or announce: {f} records, nearly all federal."],
    ["/ai-energy", "What AI uses", "{f} published figures side by side, from one query to all the power a company uses. The newest is from {t}."],
    ["/conditions", "Grid conditions", "Replay {n} hard spells hour by hour, or the days just past."],
    ["/play/battery", "The battery game", "Buy low and sell high on a recent day in Texas, or on {n} famous ones there and in California since {t}."]] },
];
/** A lead entry's picture, each from its own tool's file. */
function Picture({ href }: { href: string }) {
  const { hours: h, peak, batteries: b, peakHour: q } = pictures;
  if (href === "/cost-of-power") { const top = Math.max(...h), hi = h.indexOf(top);
    return <figure><figcaption>North Texas power price by hour, average $ a MWh</figcaption><p className="p-top" aria-hidden="true"><span style={{ left: `${(100 * (hi + 0.5)) / 24}%` }}>{hourWord(hi)}: {n0(top)}</span></p><svg viewBox="0 0 239 60" preserveAspectRatio="none" aria-hidden="true">{h.map((v, i) => <rect key={i} x={i * 10} width="9" y={60 - (60 * v) / top} height={(60 * v) / top} className={i === hi ? "p-hot" : undefined} />)}</svg><p className="p-axis" aria-hidden="true"><span>midnight</span><span>noon, local time</span><span>11 pm</span></p></figure>; }
  if (href === "/grid") return peak.length === 0 ? null : <figure><figcaption>Gigawatts used in the Lower 48&rsquo;s peak hour, top five</figcaption><ol className="p-bars">{peak.slice(0, 5).map((r, i) => <li key={r.name}><span>{r.name}</span><i><i className={i ? undefined : "p-hot"} style={{ width: `${(100 * r.gw) / peak[0].gw}%` }} /></i><b>{n0(r.gw)}</b></li>)}</ol></figure>;
  if (href === "/storage") { const top = b[b.length - 1][1];
    return <figure><figcaption>Batteries on EIA&rsquo;s list, GW, added up by start year</figcaption><svg viewBox={`0 0 ${b.length * 10 - 1} 60`} preserveAspectRatio="none" aria-hidden="true">{b.map(([y, v], i) => <rect key={y} x={i * 10} width="9" y={60 - (60 * v) / top} height={(60 * v) / top} className={i === b.length - 1 ? "p-hot" : undefined} />)}</svg><p className="p-axis" aria-hidden="true"><span>{b[0][0]}: {n1(b[0][1] / 1000)}</span><span>{b[b.length - 1][0]}, to {index["/storage"].when.split(" ")[0]}: {n1(top / 1000)}</span></p></figure>; }
  const top = Math.max(...q.then, ...q.now);
  return <figure><figcaption>When Texas&rsquo;s daily price peaked, share of days</figcaption><p className="p-key"><span><i className="p-line" />{q.from}: {n0(Math.max(...q.then))}% at {hourWord(q.then.indexOf(Math.max(...q.then)))}</span><span><i className="p-pale" />{q.to}: <b>{n0(Math.max(...q.now))}% at {hourWord(q.now.indexOf(Math.max(...q.now)))}</b></span></p><svg viewBox="0 0 239 60" preserveAspectRatio="none" aria-hidden="true">{q.now.map((v, i) => <rect key={i} x={i * 10} width="9" y={60 - (58 * v) / top} height={(58 * v) / top} className={v === Math.max(...q.now) ? "p-hot" : "p-now"} />)}<path className="p-then" d={`M0,60${q.then.map((v, i) => `V${(60 - (58 * v) / top).toFixed(1)}H${Math.min(239, i * 10 + 9.5)}`).join("")}V60`} /></svg><p className="p-axis" aria-hidden="true"><span>midnight</span><span>noon, local time</span><span>11 pm</span></p></figure>;
}
/** A tool's sentence with its figure set in. A lead entry shows the figure on its own line first. */
function when(t: string, year: string) {
  const s = t.replace(/^newest /, "to ").replace(/, \d+ days held$/, ""), all = s.match(/\b\d{4}\b/g) ?? [];
  return (all.length && all.every((y) => y === year) && s !== year ? s.replaceAll(` ${year}`, "") : s).replace(/ (?=\d{4}\b)/g, "\u00a0").replace(/(\d) (?=[A-Z])/g, "$1\u00a0");   // this year goes without saying
}
/** The tools whose entry gives no date: the days their figures run to, said once at the head of the section. */
if (index["/ask"].question !== "How much solar did CAISO curtail in total in 2024, in MWh?") throw new Error("front: Ask's entry puts another question into words");
const UNDATED = ["/board", "/congestion", "/forecast", "/policy", "/conditions"].map((h) => new Date(`${index[h].when.match(/\d+ [A-Z][a-z]+ \d{4}$/)![0]} UTC`).toISOString().slice(0, 10)).sort();
const TO: Record<string, string> = { "/policy": "/policy?view=monitor&sig=all" };   // the tool's bare address opens on a list held back; the records counted here are in this view
const SMALL = ["None", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve"];
function say(href: string, words: string, year: string) {
  const x = index[href], less = /^[-\u2212]/.test(x.figure) && words.includes("{f} more"), f = (href === "/grid" ? x.figure.replace(/\d+\.\d+/, (v) => n0(Number(v))) : x.figure).replace(/ /, "\u00a0").replace(less ? /^./ : "", ""); if (less) words = words.replace("{f} more", "{f} less");
  return words.split(/(\{[fdyentoqhsmp]\})/).map((w, i) => (w === "{p}" ? <b key={i}>{href === "/grid" ? `${n0(pictures.peak[0].gw)}\u00a0GW` : `$${n0(Math.max(...pictures.hours))}`}</b> : w === "{m}" ? <span key={i}>{href === "/grid" ? the(pictures.peak[0].name) : hourWord(pictures.hours.indexOf(Math.max(...pictures.hours))).replace(" ", "\u00a0")}</span> : w === "{f}" && words.includes("{p}") ? <span key={i}>{f}</span> : w === "{h}" ? <b key={i}>{hourWord(commonest(pictures.peakHour.now)).replace(" ", "\u00a0")}</b> : w === "{s}" ? <time key={i} className="say-d">{when(x.when.replace(/^(asked|newest|rules of|rates read by|from|since|through|to|two years to) /, "").split(" to ").pop()!, year).replace(/([A-Z][a-z]{2})[a-z]+/, "$1")}</time> : w === "{f}" ? <b key={i}>{f.replace(/^\+/, "")}</b> : w === "{n}" ? <b key={i} className="say-n">{words.startsWith(w) ? SMALL[Number(f)] ?? f : (SMALL[Number(f)] ?? f).toLowerCase()}</b> : w === "{t}" ? <time key={i}>{when(x.when.replace(/^(asked|newest|rules of|rates read by|from|since|through|to|two years to) /, ""), year)}</time> : w === "{q}" ? x.question ?? (x.range && <span key={i}>{x.range[0].by} in {the(nameOf(x.range[0].id))} and by {x.range[1].by} in {the(nameOf(x.range[1].id))}</span>) : w === "{o}" ? <b key={i}>{x.operator}</b> : w === "{y}" ? x.than ?? x.what.match(/\b\d{4}\b/)![0] : w === "{d}" || w === "{e}" ? <time key={i}>{when(w === "{e}" ? x.when.split(" to ").pop()! : x.when, year)}</time> : w));
}

/** Whose: "the Carolinas'", "California's". */
const whose = (n: string) => `${the(n)}\u2019${n.endsWith("s") ? "" : "s"}`, big = (s: string) => s[0].toUpperCase() + s.slice(1);
const COUNT: Record<number, string> = { 2: "Two", 3: "Three", 12: "Twelve", 13: "Thirteen", 14: "Fourteen", 15: "Fifteen", 16: "Sixteen" };
const Mark = ({ color = "#8C1515", size = 18 }: { color?: string; size?: number }) => <svg viewBox="10 13 80 74" width={(size * 80) / 74} height={size} aria-hidden="true"><path fill={color} d="M10 13h80v17H10zM10 41.500h56v17H10zM10 70h80v17H10z" /></svg>;
const Note = ({ n }: { n: number }) => <sup><a href={`#note-${n}`} aria-label={`Note ${n}`}>{n}</a></sup>;

const shortDay = (t: string) => { const [n, m] = day(t).split(/\s/); return `${n}\u00a0${m.slice(0, 3)}`; };
/** The two oils on one scale, over the three months their cells draw: the picture of the board's headline. */
function Two({ rows }: { rows: [Row, Row] }) {
  const all = rows.flatMap((r) => r.v), lo = Math.floor((Math.min(...all) - 3) / 5) * 5, hi = Math.max(...all) + 14, t0 = Date.parse(rows[0].days[0]), t1 = Date.parse(rows[0].last.t);
  const x = (t: string) => (100 * (Date.parse(t) - t0)) / (t1 - t0), y = (v: number) => (100 * (hi - v)) / (hi - lo), called = (r: Row) => (r.where.startsWith("WTI") ? "US oil" : "Brent");
  const [up, down] = rows[0].v[0] > rows[1].v[0] ? rows : [rows[1], rows[0]], top = up.v.indexOf(Math.max(...up.v)), low = Math.floor(down.v.length * 0.24), under = Math.min(...down.v.slice(low - 5, low + 6));
  const rules = Array.from({ length: 12 }, (_, i) => i * 20).filter((v) => v > lo && v < hi - 14);
  return (
    <figure className="f-oils"><figcaption>Brent and US oil, $ a barrel; scale starts at {lo}</figcaption>
      <div aria-hidden="true">
        <svg viewBox="0 0 100 100" preserveAspectRatio="none"><rect x={x(new Date(t1 - 7 * 864e5).toISOString().slice(0, 10))} y="0" width={(100 * 7 * 864e5) / (t1 - t0)} height="100" />{rules.map((v) => <line key={v} x1="0" x2="100" y1={y(v)} y2={y(v)} />)}{rows.map((r) => <path key={r.id} className={r.id === rows[0].id ? "t-first" : undefined} d={r.v.map((v, i) => `${i ? "L" : "M"}${x(r.days[i]).toFixed(2)},${y(v).toFixed(2)}`).join("")} />)}</svg>
        {rules.map((v) => <span key={v} style={{ top: `${y(v)}%` }}>{v}</span>)}
        <em style={{ right: `calc(${((100 * 7 * 864e5) / (t1 - t0)).toFixed(2)}% + 6px)` }}>week to {shortDay(rows[0].last.t)}</em>
        <b style={{ left: `${x(up.days[top]) + 1}%`, top: `calc(${y(Math.max(...up.v.slice(top, top + Math.ceil(up.v.length * 0.16))))}% - 9px)` }}>{called(up)}</b><b style={{ left: `${x(down.days[low])}%`, top: `calc(${y(under)}% + 9px)` }}>{called(down)}</b>
      </div>
      <p aria-hidden="true"><span>{day(rows[0].days[0])}</span><span>{day(rows[0].last.t)}</span></p>
    </figure>);
}

export default function Front() {
  const today = todayPacific(), { taker, source, past } = lead, seat = past?.swing ? exchanges.findIndex((x) => x.from === past.swing!.name && x.to === taker.name) : -1, six = exchanges.slice(0, past?.swing ? (seat >= 6 && seat <= 8 ? seat + 1 : 6) : 12), first = six[0], told = seat > 8 ? exchanges[seat] : undefined, far = Math.max(...six.map((x) => x.high), told?.high ?? 0), Cap = (s: string) => s[0].toUpperCase() + s.slice(1), storage = mix.sources.find((s) => s.id === "storage")!.mw;
  const other = years.find((y) => y.id === "spp" && y.id !== cheapFirst[0].id) ?? cheapFirst[1], at = (y: { id: string; place: string }) => (y.id === "spp" ? "on the northern Plains" : `in ${y.place}`);
  const thing = mover.name.startsWith("Oil") ? mover.where.split(",")[0] : mover.name, per = mover.unit.startsWith("USD/") ? ({ bbl: " a barrel", gal: " a gallon", MMBtu: " a million Btu", "t CO2e": " a metric ton" } as Record<string, string>)[mover.unit.slice(4)] ?? "" : "", usd = mover.unit.startsWith("USD") ? "$" : "",
    beside = mover.name.startsWith("Oil") ? board14.find((r) => r.name.startsWith("Oil") && r.id !== mover.id && r.week && r.last.t === mover.last.t) : undefined;   // the other oil, over the same week
  const isLast = daysFrom(week.to, today) <= 7 && daysFrom(week.to, today) > new Date(`${today}T12:00:00Z`).getUTCDay();   // the calendar week before this one
  const tall = past?.swing ? Math.max(...past.all.map((y) => Math.max(0, y.by[past.swing!.id] ?? 0) + Math.max(0, y.by[past.other.id] ?? 0))) : 1;
  const peak = usDemand.indexOf(Math.max(...usDemand));
  const cheap = cheapFirst[0], ago = before[cheap.id] ?? [], src = [...mix.sources].sort((a, b) => b.gwh - a.gwh), sun = mix.sources.find((s) => s.id === "solar")!;
  const wasAt = spike && beside ? beside.days.indexOf(spike.on) : -1, gapWas = wasAt < 0 ? null : Math.abs(spike!.from - beside!.v[wasAt]);   // the gap on the day before the jump
  const turned = spike !== null && edges !== null && mover.last.v === Math[edges.what === "lows" ? "min" : "max"](...mover.v);   // the week's change is partly a jump undone: the headline says where the price stands instead
  // natural gas in the morning, at its lowest and in the evening, when its lowest hour is a daylight one: the hours the headline's two sources trade places
  const gasMw = mix.sources.find((s) => s.id === "gas")!.mw, dip = gasMw.indexOf(Math.min(...gasMw)), most = (a: number, b: number) => gasMw.indexOf(Math.max(...gasMw.slice(a, b)), a), gasDay = dip >= 9 && dip <= 17 ? [most(5, dip), dip, most(dip, 24)] : null;
  const firstLink = links.find((l) => [regions.find((r) => r.name === first.from)?.id, regions.find((r) => r.name === first.to)?.id].every((id) => id === l.a || id === l.b))!;
  return (
    <div className={`front ${serif.variable} ${sans.variable} ${mono.variable}`} data-design="front">
      <a href="#lead" className="f-skip">Skip to the lead story</a>
      <div className="f-wrap f-edition">
        <Edition day={today} />
        <p><span>{n0(counts.tables)} tables<em>, {n0(counts.rows / 1e6)} million rows</em></span></p>
        <p>Every number has a source</p>
      </div>
      <header className="f-wrap f-mast">
        <p className="f-ear">The live, citable record of the US energy system, for those who buy, build, report on or study power</p>
        <h1>Energy Research Warehouse</h1>
        <form action="/ask" className="f-ear f-ask" role="search">
          <label htmlFor="q">Ask the warehouse</label>
          <div><input id="q" name="q" type="text" placeholder="Solar in Texas?" autoComplete="off" /><button type="submit">Ask</button></div>
        </form>
        <nav aria-label="Sections"><ul>{SECTIONS.map(([n, h]) => <li key={h}><a href={PREVIEW[h] ?? TO[h] ?? h}>{n}</a></li>)}</ul></nav>
      </header>

      <div id="lead" className="f-wrap f-lead">
        <article>
          <p className="f-kicker">The week on the wires</p>
          <h2 className="f-head">{Cap(the(taker.name))} imported {n0(past ? past.share : taker.share * 100)}% of {the(taker.name).endsWith("s") ? "their" : "its"} power {isLast ? "last week" : `in the week to ${day(week.to)}`}{past?.swing && past.swing.gw > 0 && (past.swing.rank <= 0.35 ? `, with little from ${the(past.swing.name)}` : past.swing.rank >= 0.65 ? `, with plenty from ${the(past.swing.name)}` : "")}</h2>
          <p className="f-deck">{past ? <>{past.swing ? <>That is the {past.place} share for {isLast ? "this week" : "that week"} {past.gone.length > 0 ? "in the years we hold" : "of the year"} since {past.since}, counting what came in less what went out; {past.ago} it was {n0(past.before.share)}%.<Note n={1} /> {Cap(the(past.swing.name))}{REACH[past.swing.id] && `, ${REACH[past.swing.id]},`} sent {the(taker.name)} {n1(past.swing.gw)} gigawatts on average, {(past.before.by[past.swing.id] ?? 0) <= -0.05 ? `where it took ${n1(-past.before.by[past.swing.id])} ${past.ago.replace(/ago$/, "earlier")}` : `against ${n1(Math.abs(past.before.by[past.swing.id] ?? 0))} ${past.ago.replace(/ago$/, "earlier")}`}; {the(past.other.name)} {past.other.gw <= -0.05 ? "took" : "sent"} {n1(Math.abs(past.other.gw))}{Number(n1(past.other.gw)) >= Number(n1(past.other.lo)) && Number(n1(past.other.gw)) <= Number(n1(past.other.hi)) ? "" : `, outside its range since ${past.since}`}.</> : <>That is net of what it sent out, and the {past.place} share for {isLast ? "this week" : "that week"} {past.gone.length > 0 ? "in the years we hold" : "of the year"} since {past.since}. {Cap(past.ago)} it was {n0(past.before.share)}%.<Note n={1} /> This time {the(source.name)} sent the most, {n1(taker.gw * source.part)} gigawatts on average.</>}</> : <>It took in more than it sent out in {taker.hoursIn === HOURS ? `every one of the ${HOURS} hours` : `${taker.hoursIn} of ${HOURS} hours`}, {n1(taker.gw)} gigawatts on average.<Note n={1} /> {source.part > 0.5 ? "Most of it" : "The largest part"} came from {the(source.name)}.</>}</p>
          <p className="f-on"><Link href={PREVIEW["/grid"]} prefetch={false}>Continued: The grid</Link></p>
          {past?.swing && <div className="f-net">
            <h3>{big(whose(taker.name))} net imports in the same week of each year, average gigawatts</h3>
            <p className="n-key"><i className="n-other" />{past.other.name}<i className="n-swing" />{past.swing.name}</p>
            <ol>{past.span.map((year) => { const y = past.all.find((w) => w.year === year); if (!y) return <li key={year}><u>not held</u><span>{year}</span><b>&nbsp;</b></li>; const a = Math.max(0, y.by[past.swing!.id] ?? 0), b = Math.max(0, y.by[past.other.id] ?? 0); return <li key={y.year} className={y === past.all[past.all.length - 1] ? "n-now" : undefined}><strong>{n1(y.gw)}</strong><i className="n-other" style={{ height: `${(b / tall) * 142}px` }}>{b >= 1 && n1(b)}</i><i className="n-swing" style={{ height: `${(a / tall) * 142}px` }}>{a >= 1 ? n1(a) : a > 0 && <u>{n1(a)}</u>}</i><span>{y.year}</span><b>{n0(y.share)}%</b><em className="sr-only">: {past.swing!.name} {n1(a)}, {past.other.name} {n1(b)}, in all {n1(y.gw)} gigawatts</em></li>; })}</ol>
            <p className="n-row">Share of {whose(taker.name)} use</p>
            <p className="f-src">The seven days to {day(week.to)} of each year, from the daily totals that EIA, the federal energy agency, makes of grid operators&rsquo; reports. They do not say why flows change.{past.rest.length > 0 && <> Totals count small net flows with {past.rest.map((r) => r.name).join(" and ")}.</>}<Note n={1} /></p>
          </div>}
        </article>
        <Lead outline={map.outline} states={map.states} regions={regions} links={links} hours={hours} demand={usDemand} start={peak} first={[firstLink.a, firstLink.b]} home={taker.id} story={past?.swing ? past.swing.id : null} other={past?.swing ? past.other.id : null} listed={six.map((x) => x.id)} apart={past?.map && n1(past.map.gw) !== n1(past.all[past.all.length - 1].gw) ? n1(past.all[past.all.length - 1].gw) : null} title={`Power between regions, ${span(week.from, week.to)}`} />
        <div className="f-under">
          <h3 className="f-label">The {SMALL[six.length].toLowerCase()} largest net flows between US regions, gigawatts; the thin line runs to each flow&rsquo;s own highest hour</h3>
          <p className="r-head" aria-hidden="true"><span>Average</span><span>Highest</span></p><p className="r-head r-two" aria-hidden="true"><span>Average</span><span>Highest</span></p>
          <ol className="f-rank">{(told ? [...six, told] : six).map((x) => <li key={x.id} className={x === told ? "r-told" : x === exchanges[seat] ? "r-told r-in" : undefined}><button type="button" data-pair={x.id} aria-label={`${x.from} to ${x.to}, ${n1(x.gw)} gigawatts, ${n1(x.high)} in the highest hour: show it on the map`}><span>{x === told && <em>For comparison</em>}{x.from} to {x.to}</span><i><i style={{ width: `${(100 * x.gw) / far}%` }} /><u style={{ left: `${(100 * x.gw) / far}%`, width: `${(100 * (x.high - x.gw)) / far}%` }} /></i><b>{n1(x.gw)}<small>{n1(x.high)}</small></b></button></li>)}</ol>
          <p className="f-src">{span(week.from, week.to)} {week.to.slice(0, 4)}.<Note n={1} /> EIA, Form EIA&#8209;930.</p>
        </div>
      </div>

      <section className="f-fog" aria-labelledby="board">
        <div className="f-wrap">
          <header className="f-sec f-sec-b"><h2 id="board">The price board</h2><p><b className="b-news">{thing === mover.name ? thing.replace(/^Refining/, "The refining") : thing} {turned ? <>{mover.week!.ch < 0 ? "fell" : "rose"} to {usd}{mover.last.v.toFixed(2)}{per} on {day(mover.last.t)}, a three-month {edges!.what.slice(0, -1)}</> : <>{mover.week!.ch < 0 ? "fell" : "rose"} {usd}{Math.abs(mover.week!.ch).toFixed(2)} in the week to {day(mover.last.t)}, to {usd}{mover.last.v.toFixed(2)}{per}</>}</b> {spike && <>A week earlier it had {spike.to > spike.from ? "jumped" : "fallen"} from {usd}{spike.from.toFixed(2)} to {usd}{spike.to.toFixed(2)} in a day. </>}{beside && (gapWas !== null ? <>The gap with {beside.where.split(",")[0] === "WTI at Cushing" ? "US oil" : "Brent"} was {usd}{gapWas.toFixed(2)} before that {spike!.to > spike!.from ? "jump" : "fall"} and {usd}{Math.abs(mover.last.v - beside.last.v).toFixed(2)} on {day(mover.last.t)}. </> : <>{spike ? "The" : "Its"} gap with {beside.where.split(",")[0] === "WTI at Cushing" ? "US oil" : "Brent"} went from {usd}{Math.abs(mover.week!.v - beside.week!.v).toFixed(2)} to {usd}{Math.abs(mover.last.v - beside.last.v).toFixed(2)}. </>)}{edges && <>{turned ? <>{((o) => { const s = [...o.slice(0, -2), o.slice(-2).join(" and ")].join(", "); return s[0].toUpperCase() + s.slice(1); })(edges.on.slice(1))} stood at three-month {edges.what} too.</> : <>{((o) => { const s = [...o.slice(0, -2), o.slice(-2).join(" and ")].join(", "); return s[0].toUpperCase() + s.slice(1); })(edges.on)} stood at three-month {edges.what}.</>}</>}{stale.length > 0 && <> {stale.map((s) => s.name).join(" and ")}, dated in red, {stale.length > 1 ? "are" : "is"} weeks old.</>}</p><p className="b-when">Power is priced each day. EIA posts oil, gas and fuel prices once a week, some days behind.{unseen && <> {unseen.names} {unseen.many ? "have" : "has"} no power price here: we do not hold a license or permission to publish one.</>}</p>{beside && <Two rows={[mover, beside]} />}<a href={PREVIEW["/board"]}>Every price</a></header>
          <Board rows={board14} />
          <p className="f-src f-gap">The change in a 7-day mean is from the seven days before.<Note n={3} /> Lines run three months, or a year where marked; the shaded end is the last week.</p>
        </div>
      </section>

      <div className="f-wrap f-two">
        <section aria-labelledby="year">
          <p className="f-kicker">A year of prices</p>
          <h2 id="year" className="f-head2">Wholesale power {at(cheap)} fell below zero for {n0(cheap.below)} hours of the year</h2>
          <p className="f-text">From {month(years[0].from)} to {month(years[0].to)}, {n0((100 * cheap.below) / cheap.held)}% of hours there were priced below zero.{ago.length > 0 && <> The year before had {n0(ago[0].below)} such hours{ago.length > 1 && <>, and the year before that {n0(ago[1].below)}</>}.</>} In the latest year, {n0(cheap.noon * 100)}% of those hours came between 8&nbsp;am and 5&nbsp;pm, standard time; {at(other)}, {n0(100 - other.noon * 100)}% of such hours came at other times.<Note n={4} /></p>
          <p className="f-on"><Link href="/prices/compare?period=year&market=rtm&sort=neg" prefetch={false}>Continued: Where power is cheap</Link></p>
          <p className="f-how">Each column is a day, each row an hour of standard time, midnight at the top; from March to November clocks ran an hour ahead. Green is an hour below zero, when a generator selling at that price paid to have its power taken.</p>
          <YearStrips years={cheapFirst} cold={cold} />
          <p className="f-src">Real-time prices, {month(years[0].from)} to {month(years[0].to)}, at one trading hub or zone for each place.</p>
        </section>
        <section aria-labelledby="mix">
          <p className="f-kicker">One day of generation</p>
          <h2 id="mix" className="f-head2">{src[0].name} made {n0(src[0].share * 100)}% of {daysFrom(mix.date, today) <= 6 ? weekday(mix.date) : day(mix.date)}&rsquo;s power, the sun {n0(sun.share * 100)}%</h2>
          <p className="f-text">{gasDay ? <>In the Lower 48 on {day(mix.date)}, natural gas made {gasDay.map((h, i) => <span key={h}>{i === 2 ? " and " : i ? ", " : ""}{n0(gasMw[h] / 1000)}{i ? "" : " gigawatts"} at {hourWord(h).replace(" ", "\u00a0")}{i === 1 && <>, when the sun made {n0(sun.mw[h] / 1000)},</>}</span>)}, Eastern time.</> : <>The Lower 48 on {day(mix.date)}, Eastern time.</>} Panels on rooftops are not counted.<Note n={5} /></p>
          <p className="f-on"><Link href="/states?a=US" prefetch={false}>Continued: Every state, by year</Link></p>
          <OneDay mix={mix} aside={<>Storage took in {n0(-Math.min(...storage) / 1000)} gigawatts at {hourWord(storage.indexOf(Math.min(...storage)))} and gave back {n0(Math.max(...storage) / 1000)} at {hourWord(storage.indexOf(Math.max(...storage)))}. Some grids do not list it separately.<Note n={5} /></>} />
        </section>
      </div>

      <section className="f-wrap f-index" aria-labelledby="inside">
        <header className="f-sec f-sec-in"><h2 id="inside">Inside the warehouse</h2><p>{n0(TOOLS.reduce((a, g) => a + g.items.length, 0))} tools over one set of tables.<Note n={6} /></p></header>
        <div style={{ ["--rows" as string]: Math.max(...TOOLS.map((g) => g.items.length)) + 1 }}>{TOOLS.map((g) => (
          <section key={g.group}><h3>{g.group}</h3><ul>{g.items.map(([href, name, line], i) => (i === 0
            ? <li key={href}><a href={href}>{name}</a><Picture href={href} /><p>{say(href, line, today.slice(0, 4))}</p></li>
            : <li key={href}><p><a href={TO[href] ?? href}>{name}</a> {say(href, line, today.slice(0, 4))}</p></li>))}</ul></section>))}
        </div>
      </section>

      <footer>
        <div className="f-fog f-col">
          <div className="f-wrap">
            <section aria-labelledby="notes"><h2 id="notes">Sources and methods</h2>
              <ol>
                <li id="note-1">The hourly power each grid operator reports to EIA on Form EIA&#8209;930, {span(week.from, week.to)} {week.to.slice(0, 4)}, each day midnight to midnight, Eastern time. {big(whose(taker.name))} imports are what came in over the borders, less what went out, as a share of what was used there.{past && <> The bars, and the words beside them, are the same form&rsquo;s daily totals from {whose(taker.name)} own side, one method for every year.{past.map && n1(past.map.gw) !== n1(past.all[past.all.length - 1].gw) && <> A line on the map adds up ties between pairs of operators, each tie from one side&rsquo;s report, not always {whose(taker.name)}: it has {n1(past.map.gw)} gigawatts for {isLast ? "this week" : "that week"} where the bars have {n1(past.all[past.all.length - 1].gw)}.</>}</>}</li>
                <li id="note-2">The map draws the hours of note 1, first as their average, then one by one. A circle&rsquo;s area is the net flow. The demand line is EIA&rsquo;s own total for the Lower 48, {usDemand.every((v) => v !== null) ? "with no hour missing" : "with hours missing"}; where a region has hours missing, its note says so. The regions&rsquo; outlines follow the balancing authorities&rsquo; boundaries in the Homeland Infrastructure Foundation-Level Data, most drawn in 2021.</li>
                <li id="note-3">Prices as their publishers post them, except power, which is our mean of a day&rsquo;s hourly day-ahead prices. Power swings by the day, so its move compares the mean of seven days with the seven before. Power is from each grid&rsquo;s operator; oil, fuels and gas from EIA, whose spot prices come from Refinitiv; fuel credits from the California Air Resources Board; the Treasury rate from the Federal Reserve. The refining margin is our own sum: two barrels of gasoline and one of diesel, less three of WTI, divided by three.</li>
                <li id="note-4">Real-time prices averaged to the hour, from each grid&rsquo;s operator: {years.map((y) => `${y.place[0].toLowerCase() === "t" ? y.place.replace("The ", "the ") : y.place}, ${y.grid}\u2019s ${HUB[y.node] ?? y.node}`).join("; ")}. {years.some((y) => y.missing) && <>{years.filter((y) => y.missing).map((y) => `${n0(y.missing)} hours of ${y.grid}`).join(" and ")} are missing; they are striped grey.</>}{cold.on.length > 0 && <> We dated the cold spell from the days of high demand on the grids it covers, six in all{cold.on.length < years.length && <>, {years.filter((y) => (cold.on as string[]).includes(y.id)).map((y) => y.grid).join(" and ")} among them</>}{years.filter((y) => !(cold.on as string[]).includes(y.id)).map((y) => <span key={y.id}>, so it is not marked for {y.place}{y.hot > 0 && <>, which had {n0(y.hot)} hours at $80 or more on the same days</>}</span>)}.</>}</li>
                <li id="note-5">Form EIA&#8209;930 again, by source. &ldquo;Everything else&rdquo; is EIA&rsquo;s total less the seven named: oil, geothermal, what the grid operators put under other, and any output given no source. Storage is batteries, pumped water and storage whose type EIA does not give; it is below zero while it fills. California&rsquo;s main grid reports its batteries under other, so they are in &ldquo;Everything else&rdquo;, and those of New York and the Mid&#8209;Atlantic report no battery series.</li>
                <li id="note-6">Each figure is from the ERW&rsquo;s own files, and each tool&rsquo;s page names its source. Where an entry gives no date, its figure is from {UNDATED[0] === UNDATED[4] ? day(UNDATED[0]) : span(UNDATED[0], UNDATED[4])}. Texas means ERCOT&rsquo;s grid, except in Severance tax. Storage adds up the batteries on EIA&rsquo;s latest list by the year each started, so those retired since are not in it.</li>
              </ol>
              <details className="f-tables"><summary>Tables and fine print</summary><p>Note 1: <code>eia930_all_interchange</code>, <code>eia930_ba_demand_hourly</code>{past && <>, <code>eia930_daily_interchange</code>, <code>eia930_daily_demand</code></>}. Note 2: <code>eia930_all_demand</code>, <code>ba_boundaries</code>. Note 3: power, <code>iso_hub_prices_history</code> and <code>ercot_all_hub_prices_history</code>, with the newest days from the rolling hub tables; oil and natural gas, <code>eia_fuel_spot_prices</code>; fuels, <code>eia_product_spot_prices</code>; gas in storage, <code>eia_gas_storage_weekly</code>; credits, <code>carb_lcfs_credit_prices</code>; the Treasury rate, <code>frb_treasury_yields</code>. Note 4: <code>ercot_zone_prices_history</code> for North Texas, <code>iso_hub_prices_history</code> for the other two, and the rolling tables for the newest days, at {years.map((y, i) => <span key={y.id}>{i > 0 && (i === years.length - 1 ? " and " : ", ")}<code>{y.node}</code></span>)}. Note 5: <code>eia930_all_generation</code>. Note 6: each tool&rsquo;s page names its own.</p><p>Two operators report each exchange. The map uses the one first in the alphabet, and adds the operators up to EIA&rsquo;s {(COUNT[regions.length] ?? String(regions.length)).toLowerCase()} regions.{past?.map && <> Its count of {isLast ? "this week" : "that week"} is {n1(past.map.share)}%, with {n1(past.map.by[past.other.id])} gigawatts from {the(past.other.name)}.</>}{past && past.rest.length > 0 && <> {big(past.rest.map((r) => `${r.name}, at most ${r.at.toFixed(2)} gigawatts either way,`).join(" and "))} {past.rest.length > 1 ? "are" : "is"} in each year&rsquo;s total and share, and has no bar of its own.</>} Only the largest flows have their figures written on the map; the others give theirs when pointed at or tapped. Very small flows share one smallest circle.</p><p>The Texas prices on the price board, in What a generator earns, The battery game and What is on a bill, and in the study that Research shows, are ERCOT&rsquo;s average of its hubs. Those in the year of prices, A datacenter&rsquo;s power and Power prices are for the north, as in note 4. The forecast&rsquo;s misses are over two years, by EIA region. Congestion counts a line once for each outage it guards against, on the grid SPP runs, which since April 2026 reaches into the West. Queues uses Berkeley Lab&rsquo;s regions. The Texas sample bills assume an energy charge.</p></details>
            </section>
            <div className="f-aside">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <section className="f-char" aria-label="ERW" data-slot="designer-character"><img src="/brand/erw-character.svg" alt="ERW, the warehouse's mascot" width="120" height="150" /></section>
            <section aria-labelledby="conf"><h2 id="conf">A confession</h2>
              <p className="f-confess">We forecast how much power Texas&rsquo;s main grid will use the next day. Tested on the {index["/forecast"].when.replace(/(\d) /, "$1\u00a0")}, we were wrong by {index["/forecast"].figure} on average{index["/forecast"].operator ? <>, and the company that runs the grid by {index["/forecast"].operator}. It had that morning&rsquo;s demand and a weather forecast. Ours had neither.</> : ". The grid is large and we are not."}</p>
            </section>
            <section aria-labelledby="corr"><h2 id="corr">Faults in our sources</h2>
              {faults.one && <p className="f-fault">{faults.one.title.replace(/'/g, "\u2019")}, {faults.one.when.replace(" ", "\u00a0")}. That day had&nbsp;{faults.one.hours}.</p>}
              <p>We keep a list of the errors we find in published data. It had {faults.figure} on {faults.when}: {faults.fixed} settled, {faults.held > 0 && <>{faults.held} with a correction proposed, </>}{faults.open}&nbsp;open. <a href="/data/faults">Read the list</a></p>
            </section>
            </div>
          </div>
        </div>
        <div className="f-card"><div className="f-wrap"><p><Mark color="#FFFFFF" size={26} /><span>The Energy Research Warehouse is the live, citable record of the US energy system.<small>Built at Stanford by Samuel Enrique Camacho, with Ben Domingue and Khalid Osman.</small></span></p><nav aria-label="Foot"><a href="/data">Data and methods</a><a href="/terms">Terms</a><a href="/privacy">Privacy</a></nav></div></div>
      </footer>
    </div>
  );
}
