// Chain 1001 (session 43000): the home page as the front page of a newspaper of record. The spec: docs/design/front_spec.md. Design only:
// it lands only if Samuel picks it. The words' figures come from facts.ts; the looks are in front.css.
import type { Metadata } from "next";
import { IBM_Plex_Mono, IBM_Plex_Sans, Source_Serif_4 } from "next/font/google";
import { todayPacific } from "@/lib/dailyrules";
import { Board } from "./Board";
import { Lead } from "./Lead";
import { OneDay, YearStrips } from "./Features";
import { HOURS, board14, cheapFirst, counts, day, dayYear, daysFrom, exchanges, faults, hours, index, lead, links, map, mix, month, mover, n0, n1, regions, stale, the, usDemand, week, weekday, years } from "./facts";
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
    ["/cost-of-power", "What a datacenter pays", "In north Texas, a load that never switched off paid {f} a MWh from {d}."], ["/board", "The price board", "prices on one screen, filled {d}"],
    ["/prices", "Power prices", "north Texas\u2019s dearest MWh, {d}"], ["/cost-of-power/seller", "What a generator earns", "the average Texas solar MWh, {d}"],
    ["/supply", "Tighter or looser", "barrels of crude in tanks, {d}"], ["/severance", "Severance tax", "of a barrel to Texas, {d}"]] },
  { group: "The grid, running", items: [
    ["/grid", "The grid", "On {d} the Lower 48 used {f}, the most of any hour on the map above."], ["/conditions", "Grid conditions", "tight spells to replay, as of {d}"],
    ["/congestion", "Congestion", "lines and transformers full on the Plains, {d}"], ["/demand", "Demand growth", "more power used in Texas, 2019 to {d}"],
    ["/forecast", "The ERW forecast", "average miss, Texas, {d}"], ["/curtailment", "Curtailment", "of California sun and wind, {d}"]] },
  { group: "Steel in the ground", items: [
    ["/storage", "Storage", "Batteries came to {f} in {d}. Here is where they stand and whose they are."], ["/map", "The project map", "generators and batteries, {d}"],
    ["/queues/places", "Queues", "waiting outside the seven big grids, {d}"], ["/companies", "Companies", "companies in the public record, {d}"],
    ["/states", "Every state", "of US power from gas, year {d}"], ["/industry", "Industry", "of energy used by industry, {d}"]] },
  { group: "To read, ask and play", items: [
    ["/research", "Research", "Our {f} studies so far. Each comes with its data and its code, so anyone can run it again."], ["/ask", "Ask", "{d}: California solar cut in 2024"],
    ["/policy", "Policy", "proceedings we follow, read {d}"], ["/ai-energy", "What AI uses", "published figures side by side, {d}"],
    ["/play/battery", "The battery game", "famous days to play, {d}"], ["/learn/bill", "What is on a bill", "real bills, line by line, {d}"]] },
];
/** A tool's sentence with its figure set in. A lead entry shows the figure on its own line first. */
function when(t: string, year: string) {
  const s = t.replace(/^newest /, "to ").replace(/, \d+ days held$/, ""), all = s.match(/\b\d{4}\b/g) ?? [];
  return (all.length && all.every((y) => y === year) && s !== year ? s.replaceAll(` ${year}`, "") : s).replace(/ (?=\d{4}\b)/g, "\u00a0");   // this year goes without saying
}
function say(href: string, words: string, year: string) {
  const x = index[href], f = x.figure.replace(/^\+/, "");
  return words.split(/(\{f\}|\{d\})/).map((w, i) => (w === "{f}" ? <b key={i}>{f}</b> : w === "{d}" ? <time key={i}>{when(x.when, year)}</time> : w));
}

const COUNT: Record<number, string> = { 12: "Twelve", 13: "Thirteen", 14: "Fourteen", 15: "Fifteen", 16: "Sixteen" };
const Mark = ({ color = "#8C1515", size = 18 }: { color?: string; size?: number }) => <svg viewBox="10 13 80 74" width={(size * 80) / 74} height={size} aria-hidden="true"><path fill={color} d="M10 13h80v17H10zM10 41.500h56v17H10zM10 70h80v17H10z" /></svg>;
const Note = ({ n }: { n: number }) => <sup><a href={`#note-${n}`} aria-label={`Note ${n}`}>{n}</a></sup>;

export default function Front() {
  const today = todayPacific(), six = exchanges.slice(0, 6), first = six[0], { taker, giver } = lead;
  const into = regions.find((r) => r.id === taker.id)!.net.map((v) => -v);
  const peak = usDemand.indexOf(Math.max(...usDemand));
  const cheap = cheapFirst[0], plains = years.find((y) => y.id === "spp")!, src = [...mix.sources].sort((a, b) => b.gwh - a.gwh), sun = mix.sources.find((s) => s.id === "solar")!;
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
        <p className="f-ear">The live, citable record of the US energy system, built at Stanford</p>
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
          <ol className="f-rank">{six.map((x) => <li key={x.from + x.to}><span>{x.from} to {x.to}</span><i><i style={{ width: `${(100 * x.gw) / first.gw}%` }} /></i><b>{n1(x.gw)}</b></li>)}</ol>
          <p className="f-src">{day(week.from)} to {dayYear(week.to)}. EIA, Form EIA&#8209;930.</p>
        </article>
        <Lead outline={map.outline} states={map.states} regions={regions} links={links} hours={hours} demand={usDemand} start={peak} first={[firstLink.a, firstLink.b]} home={taker.id} title="Power crossing between regions, hour by hour" />
      </div>

      <section className="f-fog" aria-labelledby="board">
        <div className="f-wrap">
          <header className="f-sec"><h2 id="board">The price board</h2><p>{COUNT[board14.length] ?? n0(board14.length)} figures as last published. The week&rsquo;s largest move outside power: {mover.where.split(",")[0]}, from {mover.week!.v.toFixed(2)} on {day(mover.week!.t)} to {mover.last.v.toFixed(2)} on {day(mover.last.t)}.{stale.length > 0 && <> Late: {stale.map((s, i) => <b key={s.name}>{i ? " and " : ""}{s.name}, {daysFrom(s.t, today)} days old</b>)}.</>}</p><a href="/board">Every price</a></header>
          <Board rows={board14} today={today} />
          <p className="f-src">Power from each grid&rsquo;s operator; oil, fuels and gas from EIA, whose spot prices come from Refinitiv; fuel credits from the California Air Resources Board; the Treasury rate from the Federal Reserve.<Note n={3} /></p>
        </div>
      </section>

      <div className="f-wrap f-two">
        <section aria-labelledby="year">
          <p className="f-kicker">A year of prices</p>
          <h2 id="year" className="f-head2">In {cheap.place === "The northern Plains" ? "the northern Plains" : cheap.place}, power cost less than nothing for {n0(cheap.below)} hours of the year</h2>
          <p className="f-text">Each column is a day, each row an hour, midnight at the top. Green is an hour when a generator paid to have its power taken. {n0(cheap.noon * 100)}% of those hours in {cheap.place} fell between 8 am and 5 pm; on the northern Plains, {n0(100 - plains.noon * 100)}% fell outside them.<Note n={4} /></p>
          <YearStrips years={cheapFirst} />
          <p className="f-src">Real-time prices, {month(years[0].from)} to {month(years[0].to)}: {years.map((y) => `${y.grid} ${y.node}`).join(", ")}. Hours are each grid&rsquo;s standard time.</p>
        </section>
        <section aria-labelledby="mix">
          <p className="f-kicker">One day of generation</p>
          <h2 id="mix" className="f-head2">{src[0].name} made {n0(src[0].share * 100)}% of {weekday(mix.date)}&rsquo;s power, the sun {n0(sun.share * 100)}%</h2>
          <p className="f-text">What the Lower 48&rsquo;s power plants ran on through {day(mix.date)}, hour by hour.<Note n={5} /></p>
          <OneDay mix={mix} />
          <p className="f-src">Hours are Eastern standard time. Shares are rounded, so they may not add to 100. EIA, Form EIA&#8209;930.</p>
        </section>
      </div>

      <section className="f-wrap f-index" aria-labelledby="inside">
        <header className="f-sec"><h2 id="inside">Inside the warehouse</h2><p>The tools read the same tables, so a price in one of them is the price in all of them.</p></header>
        <div>{TOOLS.map((g) => (
          <section key={g.group}><h3>{g.group}</h3><ul>{g.items.map(([href, name, line], i) => i === 0
            ? <li key={href}><a href={href}>{name}</a><p>{say(href, line, today.slice(0, 4))}</p></li>
            : <li key={href}><a href={href}><span>{name}</span><i aria-hidden="true" /><b>{index[href].figure}</b></a><p>{say(href, line, today.slice(0, 4))}</p></li>)}</ul></section>))}
        </div>
      </section>

      <footer>
        <div className="f-fog f-col">
          <div className="f-wrap">
            <section aria-labelledby="notes"><h2 id="notes">Sources and methods</h2>
              <ol>
                <li id="note-1">EIA, Form EIA-930, <code>eia930_all_interchange</code>, {day(week.from)} to {dayYear(week.to)}, UTC days; the map&rsquo;s clock is Eastern. Each pair of balancing authorities is counted once and summed to EIA&rsquo;s thirteen regions; {taker.name}&rsquo;s share is what came in, less what went out, over what it used.</li>
                <li id="note-2">Demand by region: <code>eia930_ba_demand_hourly</code>, summed from the authorities&rsquo; own reports. Regions with an hour missing are left out of the ranking.</li>
                <li id="note-3"><code>iso_hub_prices_history</code>, <code>ercot_all_hub_prices_history</code>, <code>eia_fuel_spot_prices</code>, <code>eia_product_spot_prices</code>, <code>eia_gas_storage_weekly</code>, <code>carb_lcfs_credit_prices</code>, <code>frb_treasury_yields</code>. The refining margin is our own sum: two barrels of gasoline and one of diesel, less three of WTI, for each barrel of crude.</li>
                <li id="note-4">ERCOT, CAISO and SPP, real-time prices averaged to the hour. {years.filter((y) => y.missing).map((y) => `${n0(y.missing)} hours of ${y.grid}`).join(" and ")} are not held; they are cross-hatched.</li>
                <li id="note-5">EIA, Form EIA-930, <code>eia930_all_generation</code>. &ldquo;Everything else&rdquo; is EIA&rsquo;s total less the six named: oil, geothermal, storage and what the authorities call other.</li>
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
        <div className="f-card"><div className="f-wrap"><p><Mark color="#FFFFFF" size={26} /><span>The Energy Research Warehouse is the live, citable record of the US energy system. Built at Stanford by Samuel Enrique Camacho, with Ben Domingue and Khalid Osman.</span></p><nav aria-label="Foot"><a href="/data">Data and methods</a><a href="/terms">Terms</a><a href="/privacy">Privacy</a></nav></div></div>
      </footer>
    </div>
  );
}
