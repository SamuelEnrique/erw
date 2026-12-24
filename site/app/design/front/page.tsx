// Chain 1001 (session 43000): the home page as the front page of a newspaper of record. The spec: docs/design/front_spec.md. Design only:
// it lands only if Samuel picks it. The words' figures come from facts.ts; the looks are in front.css.
import type { Metadata } from "next";
import { IBM_Plex_Mono, IBM_Plex_Sans, Source_Serif_4 } from "next/font/google";
import { todayPacific } from "@/lib/dailyrules";
import { Board } from "./Board";
import { Lead } from "./Lead";
import { OneDay, YearStrips } from "./Features";
import { HOURS, REACH, board14, cheapFirst, cold, counts, day, dayYear, daysFrom, exchanges, faults, hours, index, lead, links, map, mix, month, mover, n0, n1, nameOf, hourWord, pictures, span, regions, stale, the, unseen, usDemand, week, weekday, years } from "./facts";
import "./front.css";

const serif = Source_Serif_4({ variable: "--f-serif", subsets: ["latin"], style: ["normal", "italic"], axes: ["opsz"] });
const sans = IBM_Plex_Sans({ variable: "--f-sans", subsets: ["latin"], weight: ["400", "500", "600"] });
const mono = IBM_Plex_Mono({ variable: "--f-mono", subsets: ["latin"], weight: ["400", "500"] });

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "Energy Research Warehouse" }, robots: { index: false, follow: false } };

const SECTIONS: [string, string][] = [["Prices", "/board"], ["The grid", "/grid"], ["Datacenters", "/cost-of-power"], ["Storage", "/storage"], ["Policy", "/policy"], ["Research", "/research"], ["Forecast", "/forecast"], ["Data", "/data"], ["About", "/about"]];
/** The hour at which the most days peaked: the chart's tallest bar. */
const commonest = (shares: number[]) => shares.indexOf(Math.max(...shares));

// [address, name, what it does with one figure of its own: {f} the figure, {d} its date, {e} the last month of its span, {y} the year it is set against, all from front.json].
// The first of a group leads it, with a small picture drawn from its own file.
const TOOLS: { group: string; items: [string, string, string][] }[] = [
  { group: "What power costs", items: [
    ["/cost-of-power", "A datacenter\u2019s power", "Bought around the clock in north Texas, power averaged {f} a MWh wholesale in the year to {e}, before delivery and taxes."],
    ["/board", "The price board", "{f} prices, rates and volumes on one page, to {t}."],
    ["/prices", "Power prices", `The newest price at each hub and zone we may publish, and its last 30 days. North Texas’s dearest hour in the year to ${month(years[0].to)}: {f} a MWh, on {t}.`],
    ["/cost-of-power/seller", "What a generator earns", "At the market\u2019s price, Texas solar was worth {f} a MWh in {t}. Set that against the debt on a new plant."],
    ["/supply", "Tighter or looser", "On {t} the country had {f} barrels of crude in commercial stocks. Oil, gas and power against last week, last year and normal for the season."],
    ["/severance", "Severance tax", "Texas has kept {f} of a barrel\u2019s value since {t}. Louisiana and New Mexico have other ideas."]] },
  { group: "The grid, running", items: [
    ["/grid", "The grid", "The Lower 48 used {f} in the week\u2019s highest hour, on {d}. See who makes it, who moves it and who uses it."],
    ["/conditions", "Grid conditions", "{n} hard spells, from COVID\u201119 on, replayed hour by hour, beside the grid\u2019s latest days, to {t}."],
    ["/congestion", "Congestion", "Where the grid runs out of room, and what that does to prices. In the Plains\u2019 day-ahead market {f} limits were reached in {y}, to {t}."],
    ["/demand", "Demand growth", "Texas\u2019s main grid used {f} more power in {t} than in {y}, weather and all. A second view takes the weather out."],
    ["/forecast", "The ERW forecast", "Tomorrow\u2019s demand and price, with our record beside it. On two years of demand, to {t}, it missed by {q}, its best and worst regions."],
    ["/curtailment", "Curtailment", "California\u2019s main grid switched off at least {f} of sun and wind from {t}. Counted by grid, day and hour."]] },
  { group: "Steel in the ground", items: [
    ["/storage", "Storage", "Batteries had reached {f} by {d}. Where they stand, how big they are, and whose."],
    ["/map", "The project map", "{f} generators and batteries on EIA\u2019s operating list in {t}, each in its place, with those being built and, on the grids we may show, those waiting."],
    ["/queues/places", "Queues", "By the end of {t}, {f} was waiting to connect in the West and the Southeast, outside the seven big grids."],
    ["/companies", "Companies", "On {t}, {f} companies, with their plants, their plans and the projects we can match to them in Texas\u2019s queue."],
    ["/states", "Every state", "Gas made {f} of the country\u2019s power in the year to {t}. One state, or two side by side."],
    ["/industry", "Industry", "In {t} American industry used {f} of energy. By industry, by fuel and by state."]] },
  { group: "To read and ask", items: [
    ["/research", "Research", `In ${pictures.peakHour.from} the price of a Texas day most often peaked at ${hourWord(commonest(pictures.peakHour.then))}; in ${pictures.peakHour.to}, ${hourWord(commonest(pictures.peakHour.now))}. One of {n} studies, each with its data.`],
    ["/ask", "Ask", "Type a question, get an answer with its sources. One we asked on {t}: \u201c{q}\u201d {f}."],
    ["/policy", "Policy", "What regulators have proposed, decided and scheduled: {f} records by {t}, nearly all federal."],
    ["/ai-energy", "What AI uses", "{f} published figures, from one query to a company\u2019s whole use, AI or not, each as printed, the latest from {t}."],
    ["/play/battery", "The battery game", "Buy low and sell high on {n} real days of Texas and California prices. The first is {t}, in Winter Storm Uri."],
    ["/learn/bill", "What is on a bill", "{n} sample bills from California and Texas, line by line: published rates, as read by {t}, and in Texas an assumed energy charge."]] },
];
/** A lead entry's picture, each from its own tool's file. */
function Picture({ href }: { href: string }) {
  const { hours: h, peak, batteries: b, peakHour: q } = pictures;
  if (href === "/cost-of-power") { const top = Math.max(...h), hi = h.indexOf(top), lo = h.indexOf(Math.min(...h));
    return <figure><figcaption>Dollars a MWh by hour: ${n0(h[lo])} at {hourWord(lo)}, ${n0(top)} at {hourWord(hi)}</figcaption><svg viewBox="0 0 240 60" preserveAspectRatio="none" aria-hidden="true">{h.map((v, i) => <rect key={i} x={i * 10} width="9" y={60 - (60 * v) / top} height={(60 * v) / top} className={i === hi ? "p-hot" : undefined} />)}</svg><p className="p-axis" aria-hidden="true"><span>midnight</span><span>noon, standard time</span><span>11 pm</span></p></figure>; }
  if (href === "/grid") return peak.length === 0 ? null : <figure><figcaption>Gigawatts at the week&rsquo;s peak, five largest regions</figcaption><ol className="p-bars">{peak.slice(0, 5).map((r, i) => <li key={r.name}><span>{r.name}</span><i><i className={i ? undefined : "p-hot"} style={{ width: `${(100 * r.gw) / peak[0].gw}%` }} /></i><b>{n0(r.gw)}</b></li>)}</ol></figure>;
  if (href === "/storage") { const top = b[b.length - 1][1];
    return <figure><figcaption>Today&rsquo;s batteries: running total of GW by start year</figcaption><svg viewBox={`0 0 ${b.length * 10} 60`} preserveAspectRatio="none" aria-hidden="true">{b.map(([y, v], i) => <rect key={y} x={i * 10} width="9" y={60 - (60 * v) / top} height={(60 * v) / top} className={i === b.length - 1 ? "p-hot" : undefined} />)}</svg><p className="p-axis" aria-hidden="true"><span>{b[0][0]}: {n1(b[0][1] / 1000)}</span><span>{b[b.length - 1][0]}, to {index["/storage"].when.split(" ")[0]}: {n1(top / 1000)}</span></p></figure>; }
  const top = Math.max(...q.then, ...q.now);
  return <figure><figcaption>When the day&rsquo;s price peaked, by share of days</figcaption><p className="p-key"><span><i />{q.from}: {n0(Math.max(...q.then))}% at {hourWord(q.then.indexOf(Math.max(...q.then)))}</span><span><i className="p-hot" />{q.to}: {n0(Math.max(...q.now))}% at {hourWord(q.now.indexOf(Math.max(...q.now)))}</span></p><svg viewBox="0 0 240 60" preserveAspectRatio="none" aria-hidden="true">{q.then.map((v, i) => <g key={i}><rect x={i * 10} width="4.4" y={60 - (60 * v) / top} height={(60 * v) / top} /><rect x={i * 10 + 4.6} width="4.4" y={60 - (60 * q.now[i]) / top} height={(60 * q.now[i]) / top} className="p-hot" /></g>)}</svg><p className="p-axis" aria-hidden="true"><span>midnight</span><span>noon, clock time</span><span>11 pm</span></p></figure>;
}
/** A tool's sentence with its figure set in. A lead entry shows the figure on its own line first. */
function when(t: string, year: string) {
  const s = t.replace(/^newest /, "to ").replace(/, \d+ days held$/, ""), all = s.match(/\b\d{4}\b/g) ?? [];
  return (all.length && all.every((y) => y === year) && s !== year ? s.replaceAll(` ${year}`, "") : s).replace(/ (?=\d{4}\b)/g, "\u00a0").replace(/(\d) (?=[A-Z])/g, "$1\u00a0");   // this year goes without saying
}
const SMALL = ["None", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve"];
function say(href: string, words: string, year: string) {
  const x = index[href], f = x.figure.replace(/ /, "\u00a0");
  return words.split(/(\{[fdyentoq]\})/).map((w, i) => (w === "{f}" ? <b key={i}>{f.replace(/^\+/, "")}</b> : w === "{n}" ? <b key={i} className="say-n">{words.startsWith(w) ? SMALL[Number(f)] ?? f : (SMALL[Number(f)] ?? f).toLowerCase()}</b> : w === "{t}" ? <time key={i}>{when(x.when.replace(/^(asked|newest|rules of|rates read by|from|since|through|to|two years to) /, ""), year)}</time> : w === "{q}" ? x.question ?? (x.range && <>{x.range[0].by} in {the(nameOf(x.range[0].id))} and {x.range[1].by} in {the(nameOf(x.range[1].id))}</>) : w === "{o}" ? <b key={i}>{x.operator}</b> : w === "{y}" ? x.what.match(/\b\d{4}\b/)![0] : w === "{d}" || w === "{e}" ? <time key={i}>{when(w === "{e}" ? x.when.split(" to ").pop()! : x.when, year)}</time> : w));
}

const COUNT: Record<number, string> = { 2: "Two", 3: "Three", 12: "Twelve", 13: "Thirteen", 14: "Fourteen", 15: "Fifteen", 16: "Sixteen" };
const Mark = ({ color = "#8C1515", size = 18 }: { color?: string; size?: number }) => <svg viewBox="10 13 80 74" width={(size * 80) / 74} height={size} aria-hidden="true"><path fill={color} d="M10 13h80v17H10zM10 41.500h56v17H10zM10 70h80v17H10z" /></svg>;
const Note = ({ n }: { n: number }) => <sup><a href={`#note-${n}`} aria-label={`Note ${n}`}>{n}</a></sup>;

export default function Front() {
  const today = todayPacific(), six = exchanges.slice(0, 6), first = six[0], { taker, source, past } = lead, told = past?.swing ? exchanges.slice(6).find((x) => x.from === past.swing!.name && x.to === taker.name) : undefined, Cap = (s: string) => s[0].toUpperCase() + s.slice(1), storage = mix.sources.find((s) => s.id === "storage")!.mw;
  const other = years.find((y) => y.id === "spp" && y.id !== cheapFirst[0].id) ?? cheapFirst[1], at = (y: { id: string; place: string }) => (y.id === "spp" ? "on the northern Plains" : `in ${y.place}`);
  const thing = mover.name.startsWith("Oil") ? mover.where.split(",")[0] : mover.name, per = mover.unit.startsWith("USD/") ? ({ bbl: " a barrel", gal: " a gallon", MMBtu: " a million Btu", "t CO2e": " a metric ton" } as Record<string, string>)[mover.unit.slice(4)] ?? "" : "", usd = mover.unit.startsWith("USD") ? "$" : "",
    beside = mover.name.startsWith("Oil") ? board14.find((r) => r.name.startsWith("Oil") && r.id !== mover.id && r.week && r.last.t === mover.last.t) : undefined;   // the other oil, over the same week
  const isLast = daysFrom(week.to, today) <= 7 && daysFrom(week.to, today) > new Date(`${today}T12:00:00Z`).getUTCDay();   // the calendar week before this one
  const tall = past?.swing ? Math.max(...past.all.map((y) => Math.max(0, y.by[past.swing!.id] ?? 0) + Math.max(0, y.by[past.other.id] ?? 0))) : 1;
  const peak = usDemand.indexOf(Math.max(...usDemand));
  const cheap = cheapFirst[0], src = [...mix.sources].sort((a, b) => b.gwh - a.gwh), sun = mix.sources.find((s) => s.id === "solar")!;
  const firstLink = links.find((l) => [regions.find((r) => r.name === first.from)?.id, regions.find((r) => r.name === first.to)?.id].every((id) => id === l.a || id === l.b))!;
  return (
    <div className={`front ${serif.variable} ${sans.variable} ${mono.variable}`} data-design="front">
      <a href="#lead" className="f-skip">Skip to the lead story</a>
      <div className="f-wrap f-edition">
        <p><Mark size={15} /><span><i className="f-dl">Stanford, </i>{weekday(today)}, {dayYear(today)}</span></p>
        <p><span>{n0(counts.tables)} tables<em>, {n0(counts.rows)} rows</em></span></p>
        <p>Every number has a source</p>
      </div>
      <header className="f-wrap f-mast">
        <p className="f-ear">The live, citable record of the US energy system, for those who buy, build, report on or study power</p>
        <h1>Energy Research Warehouse</h1>
        <form action="/ask" className="f-ear f-ask" role="search">
          <label htmlFor="q">Ask the warehouse</label>
          <div><input id="q" name="q" type="text" placeholder="Solar in Texas?" autoComplete="off" /><button type="submit">Ask</button></div>
        </form>
        <nav aria-label="Sections"><ul>{SECTIONS.map(([n, h]) => <li key={h}><a href={h}>{n}</a></li>)}</ul></nav>
      </header>

      <div id="lead" className="f-wrap f-lead">
        <article>
          <p className="f-kicker">The week on the wires</p>
          <h2 className="f-head">{Cap(the(taker.name))} imported {n0(taker.share * 100)}% of its power {isLast ? "last week" : `in the week to ${day(week.to)}`}{past?.swing && past.swing.gw > 0 && (past.swing.rank <= 0.35 ? `, with little from ${the(past.swing.name)}` : past.swing.rank >= 0.65 ? `, with plenty from ${the(past.swing.name)}` : "")}</h2>
          <p className="f-deck">{past ? <>That is net of what it sent out, and the {past.place} share for this week of the year since {past.since}. A year ago it was {n0(past.before.share)}%{past.before.share === past.hi ? ", the highest" : past.before.share === past.lo ? ", the lowest" : ""}.<Note n={1} /> {past.swing ? <>{Cap(the(past.swing.name))}{REACH[past.swing.id] && `, ${REACH[past.swing.id]},`} sent {the(taker.name)} {n1(past.swing.gw)} gigawatts on average, against {n1(past.before.by[past.swing.id] ?? 0)} a year ago. In the same week since {past.since} it has sent anything from {n1(past.swing.lo)} to {n1(past.swing.hi)}. {Cap(the(past.other.name))} sent {n1(past.other.gw)} gigawatts, {Number(n1(past.other.gw)) >= Number(n1(past.other.lo)) && Number(n1(past.other.gw)) <= Number(n1(past.other.hi)) ? "within" : "outside"} its range of earlier years. These figures show the change, not its cause.</> : <>This time {the(source.name)} sent the most, {n1(taker.gw * source.part)} gigawatts on average.</>}</> : <>It took in more than it sent out in {taker.hoursIn === HOURS ? `every one of the ${HOURS} hours` : `${taker.hoursIn} of ${HOURS} hours`}, {n1(taker.gw)} gigawatts on average.<Note n={1} /> {source.part > 0.5 ? "Most of it" : "The largest part"} came from {the(source.name)}.</>}</p>
          {past?.swing && <div className="f-net">
            <h3>{taker.name}&rsquo;s net imports in this week of each year, average gigawatts</h3>
            <p className="n-key"><i className="n-swing" />{past.swing.name}<i className="n-other" />{past.other.name}<span>Percent: share of its use</span></p>
            <ol>{past.all.map((w, i) => { const y = i === past.all.length - 1 && past.like ? { ...w, share: past.like.share, by: { ...w.by, ...past.like.by } } : w, a = Math.max(0, y.by[past.swing!.id] ?? 0), b = Math.max(0, y.by[past.other.id] ?? 0); return <li key={y.year} className={i === past.all.length - 1 ? "n-now" : undefined}><b>{n0(y.share)}%</b>{a > 0 && a < 1 && <u>{n1(a)}</u>}<i className="n-swing" style={{ height: `${(a / tall) * 142}px` }}>{a >= 1 && n1(a)}</i><i className="n-other" style={{ height: `${(b / tall) * 142}px` }}>{b >= 1 && n1(b)}</i><span>{y.year}</span><em className="sr-only">: {past.swing!.name} {n1(a)}, {past.other.name} {n1(b)} gigawatts</em></li>; })}</ol>
            <p className="f-src">{past.like ? <>Eastern days in every year. The map&rsquo;s week is in UTC days, by which {the(past.other.name)} sent {n1(past.other.gw)}.</> : <>This week is counted in UTC days, earlier years in Eastern days.</>}<Note n={1} /></p>
          </div>}
        </article>
        <Lead outline={map.outline} states={map.states} regions={regions} links={links} hours={hours} demand={usDemand} start={peak} first={[firstLink.a, firstLink.b]} home={taker.id} story={past?.swing ? past.swing.id : null} title={`Power between regions, ${span(week.from, week.to)}`} />
        <div className="f-under">
          <h3 className="f-label">The six largest between US regions, average gigawatts</h3>
          <ol className="f-rank">{six.map((x) => <li key={x.id}><button type="button" data-pair={x.id} aria-label={`${x.from} to ${x.to}, ${n1(x.gw)} gigawatts: show it on the map`}><span>{x.from} to {x.to}</span><i><i style={{ width: `${(100 * x.gw) / first.gw}%` }} /></i><b>{n1(x.gw)}</b></button></li>)}{told && <li key={told.id} className="r-told"><button type="button" data-pair={told.id} aria-label={`${told.from} to ${told.to}, ${n1(told.gw)} gigawatts: show it on the map`}><span><em>For comparison</em>{told.from} to {told.to}</span><i><i style={{ width: `${(100 * told.gw) / first.gw}%` }} /></i><b>{n1(told.gw)}</b></button></li>}</ol>
          <p className="f-src">{span(week.from, week.to)} {week.to.slice(0, 4)}, in UTC days.<Note n={1} /> EIA, Form EIA&#8209;930.</p>
        </div>
      </div>

      <section className="f-fog" aria-labelledby="board">
        <div className="f-wrap">
          <header className="f-sec"><h2 id="board">The price board</h2><p>{thing === mover.name ? thing.replace(/^Refining/, "The refining") : thing} {mover.week!.ch < 0 ? "fell" : "rose"} from {usd}{mover.week!.v.toFixed(2)} to {usd}{mover.last.v.toFixed(2)}{per} in the week to {day(mover.last.t)}{beside && <>; {beside.where.split(",")[0] === "WTI at Cushing" ? "US oil" : "Brent"} went from {usd}{beside.week!.v.toFixed(2)} to {usd}{beside.last.v.toFixed(2)}, and the gap between them from {usd}{Math.abs(mover.week!.v - beside.week!.v).toFixed(2)} to {usd}{Math.abs(mover.last.v - beside.last.v).toFixed(2)}</>}{stale.length > 0 && <>; {stale.map((s) => s.name).join(" and ")}, dated in red, {stale.length > 1 ? "are" : "is"} weeks old</>}.</p><a href="/board">Every price</a></header>
          <Board rows={board14} />
          {unseen && <p className="f-gap">{unseen} have no power price here: we do not hold a license or permission to publish one.</p>}<p className="f-src">Lines run three months, or a year where marked; the shaded end is the last week. A power price&rsquo;s change is between seven-day means. EIA posts the oil and fuel prices once a week, some days behind.<Note n={3} /></p>
        </div>
      </section>

      <div className="f-wrap f-two">
        <section aria-labelledby="year">
          <p className="f-kicker">A year of prices</p>
          <h2 id="year" className="f-head2">Wholesale power {at(cheap)} fell below zero for {n0(cheap.below)} hours of the year</h2>
          <p className="f-text">That is {n0((100 * cheap.below) / cheap.held)}% of its hours from {month(years[0].from)} to {month(years[0].to)}. Each column is a day, each row an hour of real-time prices, midnight at the top. Green is an hour below zero, when a generator selling at that price paid to have its power taken. {n0(cheap.noon * 100)}% of those hours {at(cheap)} fell between 8&nbsp;am and 5&nbsp;pm; {at(other)}, {n0(100 - other.noon * 100)}% fell outside them.<Note n={4} /></p>
          <YearStrips years={cheapFirst} cold={cold} />
          <p className="f-src">Real-time prices, {month(years[0].from)} to {month(years[0].to)}, at one trading hub or zone for each place. Hours are each grid&rsquo;s standard time. <i className="f-miss" />Hours missing.{cold.on.length > 0 && " The cold spell is dated by the ERW from the demand of six grids."}{unseen && <> {unseen} are left out, as on the price board.</>}</p>
        </section>
        <section aria-labelledby="mix">
          <p className="f-kicker">One day of generation</p>
          <h2 id="mix" className="f-head2">{src[0].name} made {n0(src[0].share * 100)}% of {daysFrom(mix.date, today) <= 6 ? weekday(mix.date) : day(mix.date)}&rsquo;s power, the sun {n0(sun.share * 100)}%</h2>
          <p className="f-text">The Lower 48 on {day(mix.date)}. Storage took in {n0(-Math.min(...storage) / 1000)} gigawatts at {hourWord(storage.indexOf(Math.min(...storage)))} and gave back {n0(Math.max(...storage) / 1000)} at {hourWord(storage.indexOf(Math.max(...storage)))}.<Note n={5} /></p>
          <OneDay mix={mix} />
          <p className="f-src">Hours are Eastern standard time. The two small charts start at zero, on one scale. Shares are rounded. EIA, Form EIA&#8209;930.</p>
        </section>
      </div>

      <section className="f-wrap f-index" aria-labelledby="inside">
        <header className="f-sec f-sec-in"><h2 id="inside">Inside the warehouse</h2><p>{n0(TOOLS.reduce((a, g) => a + g.items.length, 0))} tools over one set of tables, with a figure for each.<Note n={6} /></p></header>
        <div>{TOOLS.map((g) => (
          <section key={g.group}><h3>{g.group}</h3><ul>{g.items.map(([href, name, line], i) => (i === 0
            ? <li key={href}><a href={href}>{name}</a><Picture href={href} /><p>{say(href, line, today.slice(0, 4))}</p></li>
            : <li key={href}><p><a href={href}>{name}</a> {say(href, line, today.slice(0, 4))}</p></li>))}</ul></section>))}
        </div>
      </section>

      <footer>
        <div className="f-fog f-col">
          <div className="f-wrap">
            <section aria-labelledby="notes"><h2 id="notes">Sources and methods</h2>
              <ol>
                <li id="note-1">The hourly power each grid operator reports to EIA on Form EIA&#8209;930, {span(week.from, week.to)} {week.to.slice(0, 4)}, in UTC days. {taker.name}&rsquo;s imports are what came in over its borders, less what went out, as a share of what it used. We count each exchange once, as the operator first in the alphabet reports it, and add the operators up to EIA&rsquo;s {(COUNT[regions.length] ?? String(regions.length)).toLowerCase()} regions.{past && <> Earlier years are the same form&rsquo;s daily totals, seven Eastern days to the same date, from {taker.name}&rsquo;s own side{past.like && <> (this week counted that way: {n1(past.like.share)}%, with {n1(past.like.by[past.other.id])} gigawatts from {the(past.other.name)})</>}{past.rest.length > 0 && <>; {past.rest.map((r) => `${r.name}, at most ${r.at.toFixed(2)} gigawatts either way,`).join(" and ")} {past.rest.length > 1 ? "are" : "is"} in the share and not in the bars</>}.</>}</li>
                <li id="note-2">The map draws the hours of note 1, first as the average of the week&rsquo;s hours, then one by one on an Eastern clock, where a UTC day begins the evening before. The demand line is EIA&rsquo;s own total for the Lower 48, {usDemand.every((v) => v !== null) ? "held for every hour" : "with hours missing"}. Where a region&rsquo;s own use is missing for some hours, its note says so. A region is the ground of its balancing authorities as the Homeland Infrastructure Foundation-Level Data drew them, most in 2021.</li>
                <li id="note-3">Prices as their publishers post them, except power, which is our mean of a day&rsquo;s hourly day-ahead prices. Power swings by the day, so its move compares the mean of seven days with the seven before. Power is from each grid&rsquo;s operator; oil, fuels and gas from EIA, whose spot prices come from Refinitiv; fuel credits from the California Air Resources Board; the Treasury rate from the Federal Reserve. The refining margin is our own sum: two barrels of gasoline and one of diesel, less three of WTI, for each barrel of crude.</li>
                <li id="note-4">Real-time prices averaged to the hour, from each grid&rsquo;s operator: {years.map((y) => `${y.place[0].toLowerCase() === "t" ? y.place.replace("The ", "the ") : y.place}, ${y.grid}&rsquo;s ${y.node}`).join("; ").replaceAll("&rsquo;", "\u2019")}. {years.some((y) => y.missing) && <>{years.filter((y) => y.missing).map((y) => `${n0(y.missing)} hours of ${y.grid}`).join(" and ")} are missing; they are striped grey.</>}</li>
                <li id="note-5">Form EIA&#8209;930 again, by source. &ldquo;Everything else&rdquo; is EIA&rsquo;s total less the seven named: oil, geothermal, what the authorities call other, and any output given no source. Storage is batteries, pumped water and storage whose type EIA does not give; it is below zero while it fills.</li>
                <li id="note-6">Each figure is from the ERW&rsquo;s own files, and each tool&rsquo;s page names its source. The price by hour is the year&rsquo;s real-time average in north Texas, as in note 4, in standard time; the hour a day&rsquo;s price peaked is at ERCOT&rsquo;s hub average, real-time, by the clock on the wall; regions are EIA&rsquo;s, in Queues Berkeley Lab&rsquo;s; Texas is ERCOT&rsquo;s grid, except in Severance tax; California&rsquo;s curtailment is CAISO&rsquo;s; batteries are from Form EIA&#8209;860M.</li>
              </ol>
              <details className="f-tables"><summary>The tables behind the notes</summary><p>Note 1: <code>eia930_all_interchange</code>, <code>eia930_ba_demand_hourly</code>{past && <>, <code>eia930_daily_interchange</code>, <code>eia930_daily_demand</code></>}. Note 2: <code>eia930_all_demand</code>, <code>ba_boundaries</code>. Note 3: power, <code>iso_hub_prices_history</code> and <code>ercot_all_hub_prices_history</code>, with the newest days from the rolling hub tables; oil and natural gas, <code>eia_fuel_spot_prices</code>; fuels, <code>eia_product_spot_prices</code>; gas in storage, <code>eia_gas_storage_weekly</code>; credits, <code>carb_lcfs_credit_prices</code>; the Treasury rate, <code>frb_treasury_yields</code>. Note 4: <code>ercot_zone_prices_history</code> for North Texas, <code>iso_hub_prices_history</code> for the other two, and the rolling tables for the newest days. Note 5: <code>eia930_all_generation</code>. Note 6: each tool&rsquo;s page names its own.</p></details>
            </section>
            <div className="f-aside">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <section className="f-char" aria-label="ERW" data-slot="designer-character"><img src="/brand/erw-character.svg" alt="ERW, the warehouse's mascot" width="120" height="150" /></section>
            <section aria-labelledby="conf"><h2 id="conf">A confession</h2>
              <p className="f-confess">We forecast how much power Texas&rsquo;s main grid will use the next day. Tested on the {index["/forecast"].when.replace(/(\d) /, "$1\u00a0")}, we were wrong by {index["/forecast"].figure} on average{index["/forecast"].operator ? <>, and the company that runs the grid by {index["/forecast"].operator}. It had that morning&rsquo;s demand and a weather forecast. Ours had neither.</> : ". The grid is large and we are not."}</p>
            </section>
            <section aria-labelledby="corr"><h2 id="corr">Faults in our sources</h2>
              {faults.one && <p className="f-fault">{faults.one.title.replace(/'/g, "\u2019")}, {faults.one.when.replace(" ", "\u00a0")}. That day had {faults.one.hours}.</p>}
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
