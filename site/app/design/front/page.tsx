// Chain 1001 (session 43000): the home page as the front page of a newspaper of record. The spec: docs/design/front_spec.md. Design only:
// it lands only if Samuel picks it. The words' figures come from facts.ts; the looks are in front.css.
import type { Metadata } from "next";
import { IBM_Plex_Mono, IBM_Plex_Sans, Source_Serif_4 } from "next/font/google";
import { todayPacific } from "@/lib/dailyrules";
import { Board } from "./Board";
import { Lead } from "./Lead";
import { OneDay, YearStrips } from "./Features";
import { HOURS, board14, counts, day, dayYear, daysFrom, exchanges, faults, hours, index, lead, links, map, mix, month, n0, n1, regions, stale, the, usDemand, week, weekday, years } from "./facts";
import "./front.css";

const serif = Source_Serif_4({ variable: "--f-serif", subsets: ["latin"], style: ["normal", "italic"], axes: ["opsz"] });
const sans = IBM_Plex_Sans({ variable: "--f-sans", subsets: ["latin"], weight: ["400", "500", "600"] });
const mono = IBM_Plex_Mono({ variable: "--f-mono", subsets: ["latin"], weight: ["400", "500"] });

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "Energy Research Warehouse" }, robots: { index: false, follow: false } };

const SECTIONS: [string, string][] = [["Prices", "/board"], ["The grid", "/grid"], ["Datacenters", "/cost-of-power"], ["Storage", "/storage"], ["Policy", "/policy"], ["Research", "/research"], ["Games", "/play/battery"], ["Data", "/data"], ["About", "/about"]];
// [address, name, what we say of it: {f} is the tool's own figure and {d} its date, both from front.json]
const TOOLS: { group: string; items: [string, string, string][] }[] = [
  { group: "What power costs", items: [
    ["/cost-of-power", "What a datacenter pays", "{f} a MWh, for a load in north Texas that never switched off, {d}."], ["/board", "The price board", "{f} prices, rates and spreads on one screen, {d}."],
    ["/prices", "Power prices", "Every hub and zone by the hour. North Texas\u2019s dearest of the year: {f} a MWh, {d}."], ["/cost-of-power/seller", "What a generator earns", "Texas solar was paid {f} a MWh in {d}."],
    ["/supply", "Tighter or looser", "{f} barrels of crude in commercial tanks on {d}, against the five years before."], ["/severance", "Severance tax", "Texas takes {f} of the value of a barrel, and has {d}."]] },
  { group: "The grid, running", items: [
    ["/grid", "The grid", "{f}: the most the Lower 48 used in any hour of the week on the map, {d}."], ["/conditions", "Grid conditions", "{f} tight spells to replay by the hour, from COVID-19 to this January\u2019s cold. {d}."],
    ["/congestion", "Congestion", "{f} lines and transformers ran full on the Plains, {d}."], ["/demand", "Demand growth", "Texas used {f} more power in {d} than in 2019."],
    ["/forecast", "The ERW forecast", "Tomorrow\u2019s demand. For Texas we miss by {f} on average, {d}."], ["/curtailment", "Curtailment", "{f} of California\u2019s sun and wind switched off, {d}."]] },
  { group: "Steel in the ground", items: [
    ["/storage", "Storage", "{f} of batteries running in {d}, and whose they are."], ["/map", "The project map", "{f} generators and batteries, each at its own place, {d}."],
    ["/queues/places", "Queues", "{f} waiting to plug in outside the seven big grids, {d}."], ["/companies", "Companies", "{f} of them, each with the public rows that name it, {d}."],
    ["/states", "Every state", "Natural gas made {f} of the country\u2019s power in the twelve months {d}. Yours will differ."], ["/industry", "Industry", "American industry used {f} of energy in {d}."]] },
  { group: "To read, ask and play", items: [
    ["/research", "Research", "{f} studies so far, each with its data and its code."], ["/ask", "Ask", "How much solar did California switch off in 2024? {f}, {d}."],
    ["/policy", "Policy", "{f} federal and state proceedings, followed to their end. {d}."], ["/ai-energy", "What AI uses", "{f} published figures side by side, the {d}."],
    ["/play/battery", "The battery game", "Run a battery through {f} famous days, Winter Storm Uri among them, {d}."], ["/learn/bill", "What is on a bill", "{f} real bills taken apart line by line, by the {d}."]] },
];
/** A tool's sentence with its figure set in. A lead entry shows the figure on its own line first. */
function say(href: string, words: string) {
  const x = index[href], f = x.figure.replace(/^\+/, "");
  return words.split(/(\{f\}|\{d\})/).map((w, i) => (w === "{f}" ? <b key={i}>{f}</b> : w === "{d}" ? <time key={i}>{x.when.replace(/ (?=\d{4}\b)/g, "\u00a0")}</time> : w));
}

const Mark = ({ color = "#8C1515", size = 18 }: { color?: string; size?: number }) => <svg viewBox="10 13 80 74" width={(size * 80) / 74} height={size} aria-hidden="true"><path fill={color} d="M10 13h80v17H10zM10 41.500h56v17H10zM10 70h80v17H10z" /></svg>;
const Note = ({ n }: { n: number }) => <sup><a href={`#note-${n}`} aria-label={`Note ${n}`}>{n}</a></sup>;

export default function Front() {
  const today = todayPacific(), six = exchanges.slice(0, 6), first = six[0], { taker, giver } = lead;
  const into = regions.find((r) => r.id === taker.id)!.net.map((v) => -v);
  const peak = usDemand.indexOf(Math.max(...usDemand));
  const cheap = [...years].sort((a, b) => b.below - a.below)[0], src = [...mix.sources].sort((a, b) => b.gwh - a.gwh), sun = mix.sources.find((s) => s.id === "solar")!;
  const firstLink = links.find((l) => [regions.find((r) => r.name === first.from)?.id, regions.find((r) => r.name === first.to)?.id].every((id) => id === l.a || id === l.b))!;
  return (
    <div className={`front ${serif.variable} ${sans.variable} ${mono.variable}`} data-design="front">
      <a href="#lead" className="f-skip">Skip to the lead story</a>
      <div className="f-wrap f-edition">
        <p><Mark size={15} /><span>{weekday(today)}, {dayYear(today)}</span></p>
        <p><span>{n0(counts.tables)} tables<em>, {n0(counts.rows)} rows</em></span></p>
        <p>Every number has a source</p>
      </div>
      <header className="f-wrap f-mast">
        <p className="f-ear">The live, citable record of the US energy system</p>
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
          <h2 className="f-head">{taker.name} drew {n0(taker.share * 100)}% of its power from its neighbors {daysFrom(week.to, today) <= 8 ? "last week" : `in the week to ${day(week.to)}`}</h2>
          <p className="f-deck">It took in more than it sent out in {taker.hoursIn === HOURS ? `every one of the ${HOURS} hours` : `${taker.hoursIn} of ${HOURS} hours`}, {n1(taker.gw)} gigawatts on average.<Note n={1} /> Most of it came from {the(first.from)}, which sent away power worth {n0(-giver.share * 100)}% of its own use.<Note n={2} /></p>
          <div className="f-net">
            <h3>Gigawatts into {taker.name}, less what it sent out, each hour</h3>
            <svg viewBox={`0 0 ${HOURS} 100`} preserveAspectRatio="none" role="img" aria-label={`Between ${n1(taker.least)} and ${n1(taker.most)} gigawatts, in every hour of the week`}><path d={`M0,100${into.map((v, i) => `V${(100 - (100 * v) / Math.max(...into)).toFixed(1)}H${i + 1}`).join("")}V100Z`} /></svg>
            <p><span>{day(week.from)}</span><span>least {n1(taker.least)}, most {n1(taker.most)}</span><span>{day(week.to)}</span></p>
          </div>
          <h3 className="f-label">The six largest exchanges, average gigawatts</h3>
          <ol className="f-rank">{six.map((x) => <li key={x.from + x.to}><span>{x.from} to {x.to}</span><b>{n1(x.gw)}</b><i style={{ width: `${(100 * x.gw) / first.gw}%` }} /></li>)}</ol>
          <p className="f-src">{day(week.from)} to {dayYear(week.to)}, UTC. EIA, Form EIA-930.</p>
        </article>
        <Lead outline={map.outline} states={map.states} regions={regions} links={links} hours={hours} demand={usDemand} start={peak} first={[firstLink.a, firstLink.b]} title="Power crossing between regions, hour by hour" />
      </div>

      <section className="f-fog" aria-labelledby="board">
        <div className="f-wrap">
          <header className="f-sec"><h2 id="board">The price board</h2><p>Fourteen prices as last published, each with its own span, high and low.{stale.length > 0 && <> Late today: {stale.map((s, i) => <b key={s.name}>{i ? " and " : ""}{s.name}, {daysFrom(s.t, today)} days old</b>)}.</>}</p><a href="/board">Every price</a></header>
          <Board rows={board14} today={today} />
        </div>
      </section>

      <div className="f-wrap f-two">
        <section aria-labelledby="year">
          <p className="f-kicker">A year of prices</p>
          <h2 id="year" className="f-head2">In {cheap.place === "The northern Plains" ? "the northern Plains" : cheap.place}, power cost less than nothing for {n0(cheap.below)} hours</h2>
          <p className="f-text">Each column is a day, each row an hour, midnight at the top. Green is an hour when a generator paid to have its power taken.<Note n={3} /></p>
          <YearStrips years={years} />
          <p className="f-src">Real-time prices, {month(years[0].from)} to {month(years[0].to)}: {years.map((y) => `${y.grid} ${y.node}`).join(", ")}. Hours are each grid&rsquo;s standard time.</p>
        </section>
        <section aria-labelledby="mix">
          <p className="f-kicker">One day of generation</p>
          <h2 id="mix" className="f-head2">{src[0].name} made {n0(src[0].share * 100)}% of {weekday(mix.date)}&rsquo;s power, the sun {n0(sun.share * 100)}%</h2>
          <p className="f-text">What the Lower 48&rsquo;s power plants ran on through {day(mix.date)}, hour by hour.<Note n={4} /></p>
          <OneDay mix={mix} />
          <p className="f-src">Hours are Eastern standard time. EIA, Form EIA-930, net generation.</p>
        </section>
      </div>

      <section className="f-wrap f-index" aria-labelledby="inside">
        <header className="f-sec"><h2 id="inside">Inside the warehouse</h2><p>The tools read the same tables, so a price in one of them is the price in all of them.</p></header>
        <div>{TOOLS.map((g) => (
          <section key={g.group}><h3>{g.group}</h3><ul>{g.items.map(([href, name, line]) => <li key={href}><a href={href}>{name}</a><p>{say(href, line)}</p></li>)}</ul></section>))}
        </div>
      </section>

      <footer>
        <div className="f-fog f-col">
          <div className="f-wrap">
            <section aria-labelledby="notes"><h2 id="notes">Sources and methods</h2>
              <ol>
                <li id="note-1">EIA, Form EIA-930, <code>eia930_all_interchange</code>, {day(week.from)} to {dayYear(week.to)}. Each pair of balancing authorities is counted once and summed to EIA&rsquo;s thirteen regions; {taker.name}&rsquo;s share is what came in, less what went out, over what it used.</li>
                <li id="note-2">Demand by region: <code>eia930_ba_demand_hourly</code>, summed from the authorities&rsquo; own reports. Regions with an hour missing are left out of the ranking.</li>
                <li id="note-3">ERCOT, CAISO and SPP, real-time prices averaged to the hour. An hour not held is left white.</li>
                <li id="note-4">EIA, Form EIA-930, <code>eia930_all_generation</code>. &ldquo;Everything else&rdquo; is EIA&rsquo;s total less the six named: oil, geothermal, storage and what the authorities call other.</li>
              </ol>
            </section>
            <section aria-labelledby="conf"><h2 id="conf">A confession</h2>
              <p className="f-confess">We say each evening how much power Texas will use the next day. Over {index["/forecast"].when} we were wrong by {index["/forecast"].figure} on average. The grid is large and we are not.</p>
            </section>
            <section aria-labelledby="corr"><h2 id="corr">Corrections</h2>
              <p>We keep a list of the faults we find in published data: {faults.figure} so far, {faults.fixed} mended, {faults.open} still open, as of {faults.when}. <a href="/data/faults">Read the list</a></p>
            </section>
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <section className="f-char" aria-label="ERW" data-slot="designer-character"><img src="/brand/erw-character.svg" alt="ERW, the warehouse's mascot" width="96" height="120" /></section>
          </div>
        </div>
        <div className="f-card"><div className="f-wrap"><p><Mark color="#FFFFFF" size={26} /><span>The Energy Research Warehouse is the live, citable record of the US energy system.</span></p><nav aria-label="Foot"><a href="/data">Data and methods</a><a href="/terms">Terms</a><a href="/privacy">Privacy</a></nav></div></div>
      </footer>
    </div>
  );
}
