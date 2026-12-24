// Chain 1001 (session 43000): the home page as the front page of a newspaper of record. The spec: docs/design/front_spec.md. Design only:
// it lands only if Samuel picks it. The words' figures come from facts.ts; the looks are in front.css.
import type { Metadata } from "next";
import { IBM_Plex_Mono, IBM_Plex_Sans, Source_Serif_4 } from "next/font/google";
import { todayPacific } from "@/lib/dailyrules";
import { Lead } from "./Lead";
import { OneDay, YearStrips } from "./Features";
import { HOURS, board14, counts, day, dayYear, exchanges, faults, hours, lead, links, map, mix, month, n0, n1, regions, stale, the, usDemand, week, weekday, years } from "./facts";
import "./front.css";

const serif = Source_Serif_4({ variable: "--f-serif", subsets: ["latin"], style: ["normal", "italic"], axes: ["opsz"] });
const sans = IBM_Plex_Sans({ variable: "--f-sans", subsets: ["latin"], weight: ["400", "500", "600"] });
const mono = IBM_Plex_Mono({ variable: "--f-mono", subsets: ["latin"], weight: ["400", "500"] });

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "Energy Research Warehouse" }, robots: { index: false, follow: false } };

const SECTIONS: [string, string][] = [["Prices", "/board"], ["The grid", "/grid"], ["Datacenters", "/cost-of-power"], ["Storage", "/storage"], ["Policy", "/policy"], ["Research", "/research"], ["Games", "/play/battery"], ["Data", "/data"], ["About", "/about"]];
const TOOLS: { group: string; items: [string, string, string][] }[] = [
  { group: "What power costs", items: [
    ["/board", "The price board", "Every price we hold, on one screen."], ["/prices", "Power prices", "Each hub and zone, hour by hour."], ["/cost-of-power", "What a datacenter pays", "The bill for a load that never sleeps."],
    ["/cost-of-power/seller", "What a generator earns", "Solar, wind and gas, month by month."], ["/supply", "Tighter or looser", "Oil and gas stocks against five years."], ["/severance", "Severance tax", "What a state takes from a barrel."]] },
  { group: "The grid, running", items: [
    ["/grid", "The grid", "What each region burns, trades and emits."], ["/conditions", "Grid conditions", "Is it tight? The signs on one clock."], ["/congestion", "Congestion", "Where the wires were full."],
    ["/demand", "Demand growth", "How much more each grid uses than in 2019."], ["/forecast", "The ERW forecast", "Tomorrow's demand, and how we have scored."], ["/curtailment", "Curtailment", "Sun and wind nobody could take."]] },
  { group: "Steel in the ground", items: [
    ["/map", "The project map", "Every power plant, built and planned."], ["/storage", "Storage", "The country's batteries, and whose they are."], ["/queues/places", "Queues", "Who is waiting to plug in."],
    ["/companies", "Companies", "Who owns what, by the public record."], ["/states", "Every state", "What it runs on, buys and builds."], ["/industry", "Industry", "What factories burn, and where."]] },
  { group: "To read, ask and play", items: [
    ["/research", "Research", "One question, one chart, the data beside it."], ["/ask", "Ask", "A question in plain words, answered with rows."], ["/policy", "Policy", "Rules and dockets, followed to their end."],
    ["/ai-energy", "What AI uses", "The published figures, side by side."], ["/play/battery", "The battery game", "Run a battery through a famous day."], ["/learn/bill", "What is on a bill", "Five real bills, line by line."]] },
];

const UNIT: Record<string, string> = { "USD/MWh": "$ a MWh", "USD/MMBtu": "$ a million Btu", Bcf: "billion cubic feet", "USD/bbl": "$ a barrel", "USD/gal": "$ a gallon", "USD/t CO2e": "$ a ton", percent: "percent" };
const figure = (v: number) => (Math.abs(v) >= 1000 ? n0(v) : v.toFixed(2));
function Spark({ v }: { v: number[] }) {
  const lo = Math.min(...v), hi = Math.max(...v), x = (i: number) => 2 + (i / (v.length - 1)) * 132, y = (q: number) => 32 - ((q - lo) / (hi - lo || 1)) * 28;
  return <svg viewBox="0 0 140 36" className="f-spark" aria-hidden="true"><path d={v.map((q, i) => `${i ? "L" : "M"}${x(i).toFixed(1)},${y(q).toFixed(1)}`).join("")} /><circle cx={x(v.length - 1)} cy={y(v[v.length - 1])} r="3" /></svg>;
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
        <p><b>{n0(counts.tables)} tables</b>, {n0(counts.rows)} rows</p>
        <p>Every number has a source</p>
      </div>
      <header className="f-wrap f-mast">
        <p className="f-ear">The live, citable record of the US energy system</p>
        <h1>Energy Research Warehouse</h1>
        <form action="/ask" className="f-ear f-ask" role="search">
          <label htmlFor="q">Ask the warehouse</label>
          <div><input id="q" name="q" type="text" placeholder="Solar in Texas, 2025?" autoComplete="off" /><button type="submit">Ask</button></div>
        </form>
        <nav aria-label="Sections"><ul>{SECTIONS.map(([n, h]) => <li key={h}><a href={h}>{n}</a></li>)}</ul></nav>
      </header>

      <div id="lead" className="f-wrap f-lead">
        <article>
          <p className="f-kicker">The week on the wires</p>
          <h2 className="f-head">{taker.name} drew {n0(taker.share * 100)}% of its power from its neighbors last week</h2>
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
          <header className="f-sec"><h2 id="board">The price board</h2><p>Fourteen prices, each on the day it was last held, with its last ninety days and its move over a week.</p><a href="/board">Every price</a></header>
          <ol className="f-board">{board14.map((r) => (
            <li key={r.id}>
              <h3>{r.name}</h3><p className="b-where">{r.where}</p>
              <p className="b-value">{figure(r.last.v)}</p><p className="b-unit">{UNIT[r.unit] ?? r.unit}</p>
              <Spark v={r.v} />
              <p className="b-move">{r.week ? <><svg viewBox="0 0 10 9" width="10" height="9" aria-label={r.week.ch >= 0 ? "up" : "down"} role="img"><path d={r.week.ch >= 0 ? "M5 0 10 9H0z" : "M5 9 0 0h10z"} /></svg>{figure(Math.abs(r.week.ch))} <span>in a week</span></> : null}</p>
              <p className="b-date"><time dateTime={r.last.t}>{dayYear(r.last.t)}</time></p>
            </li>))}
          </ol>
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
          <section key={g.group}><h3>{g.group}</h3><ul>{g.items.map(([href, name, line]) => <li key={href}><a href={href}>{name}</a><p>{line}</p></li>)}</ul></section>))}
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
              <p className="f-confess">{stale.length ? <>{stale.map((s, i) => <span key={s.name}>{i ? " and " : ""}{s.name} ({day(s.t)})</span>)} are older on the board above than they should be. We print the date beside a price so you can catch us.</> : <>Every price above is less than two weeks old today. It will not always be, which is why the date is printed beside it.</>}</p>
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
