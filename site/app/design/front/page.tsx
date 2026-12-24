// Chain 1001 (session 43000): the home page as the front page of a newspaper of record. The spec: docs/design/front_spec.md. Design only:
// it lands only if Samuel picks it. The words' figures come from facts.ts; the looks are in front.css.
import type { Metadata } from "next";
import { IBM_Plex_Mono, IBM_Plex_Sans, Source_Serif_4 } from "next/font/google";
import { todayPacific } from "@/lib/dailyrules";
import { Board } from "./Board";
import { Lead } from "./Lead";
import { OneDay, YearStrips } from "./Features";
import { HOURS, board14, boardBuilt, cheapFirst, counts, day, dayYear, daysFrom, exchanges, faults, hours, index, lead, links, map, mix, month, mover, n0, n1, hourWord, pictures, regions, stale, the, usDemand, week, weekday, years } from "./facts";
import "./front.css";

const serif = Source_Serif_4({ variable: "--f-serif", subsets: ["latin"], style: ["normal", "italic"], axes: ["opsz"] });
const sans = IBM_Plex_Sans({ variable: "--f-sans", subsets: ["latin"], weight: ["400", "500", "600"] });
const mono = IBM_Plex_Mono({ variable: "--f-mono", subsets: ["latin"], weight: ["400", "500"] });

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "Energy Research Warehouse" }, robots: { index: false, follow: false } };

const SECTIONS: [string, string][] = [["Prices", "/board"], ["The grid", "/grid"], ["Datacenters", "/cost-of-power"], ["Storage", "/storage"], ["Policy", "/policy"], ["Research", "/research"], ["Forecast", "/forecast"], ["Data", "/data"], ["About", "/about"]];
// [address, name, what it does with one figure of its own: {f} the figure, {d} its date, {y} the year it is set against, all from front.json].
// The first of a group leads it, with a small picture drawn from its own file.
const TOOLS: { group: string; items: [string, string, string][] }[] = [
  { group: "What power costs", items: [
    ["/cost-of-power", "What a datacenter pays", "In north Texas, a load that never switched off paid {f} a MWh from {d}."],
    ["/board", "The price board", "All {f} prices and rates we hold, on one screen, to {d}."],
    ["/prices", "Power prices", "What power costs now at every public hub and zone. North Texas\u2019s dearest hour: {f}, {d}."],
    ["/cost-of-power/seller", "What a generator earns", "Whether a solar farm, wind farm or battery would cover its debt. Texas solar was paid {f} a MWh in {d}."],
    ["/supply", "Tighter or looser", "Oil, gas and fuel stocks against last year and the season: {f} barrels of crude in tanks on {d}."],
    ["/severance", "Severance tax", "What Texas, Louisiana and New Mexico take from oil and gas. Texas has asked {f} of a barrel {d}."]] },
  { group: "The grid, running", items: [
    ["/grid", "The grid", "On {d} the Lower 48 used {f}, the most of any hour on the map above."],
    ["/conditions", "Grid conditions", "Tight or congested, on one time axis, with {f} hard spells to replay as of {d}."],
    ["/congestion", "Congestion", "Where the wires were full, and what that did to prices: {f} lines and transformers on the Plains in {d}."],
    ["/demand", "Demand growth", "How much more power each grid uses than in {y}, with and without the weather. Texas: {f} by {d}."],
    ["/forecast", "The ERW forecast", "Tomorrow\u2019s demand and price, scored against what happened. We miss Texas by {f}, over {d}."],
    ["/curtailment", "Curtailment", "Sun and wind switched off, by grid, day and hour. California: {f}, {d}."]] },
  { group: "Steel in the ground", items: [
    ["/storage", "Storage", "Batteries came to {f} in {d}. Here is where they stand and whose they are."],
    ["/map", "The project map", "{f} generators and batteries on file in {d}, and every project waiting for a grid."],
    ["/queues/places", "Queues", "What waits to connect in the West and the Southeast: {f}, {d}."],
    ["/companies", "Companies", "The plants, plans and queue positions of {f} companies, as of {d}."],
    ["/states", "Every state", "What a state runs on, pays and is building. The country ran {f} on natural gas in the year {d}."],
    ["/industry", "Industry", "Which industries use the energy, and of which fuels: {f} in {d}."]] },
  { group: "To read and ask", items: [
    ["/research", "Research", "Our {f} studies so far. Each comes with its data and its code, so anyone can run it again."],
    ["/ask", "Ask", "Put a question to the tables and see its sources. California solar switched off in {y}: {f}, {d}."],
    ["/policy", "Policy", "{f} federal and state proceedings, followed from first notice to final rule, read to {d}."],
    ["/ai-energy", "What AI uses", "The energy of a query or a training run, in each publisher\u2019s own words: {f} figures, {d}."],
    ["/play/battery", "The battery game", "Charge cheap and sell dear through {f} famous days of Texas prices, {d}."],
    ["/learn/bill", "What is on a bill", "{f} real California and Texas bills, taken apart line by line under the {d}."]] },
];
/** A lead entry's picture, each from its own tool's file. */
function Picture({ href }: { href: string }) {
  const { hours: h, peak, batteries: b, studies } = pictures;
  if (href === "/cost-of-power") { const top = Math.max(...h), hi = h.indexOf(top), lo = h.indexOf(Math.min(...h));
    return <figure><svg viewBox="0 0 240 60" preserveAspectRatio="none" aria-hidden="true">{h.map((v, i) => <rect key={i} x={i * 10} width="9" y={60 - (60 * v) / top} height={(60 * v) / top} className={i === hi ? "p-hot" : undefined} />)}</svg><figcaption>The hour decides: ${n0(h[lo])} at {hourWord(lo)}, ${n0(top)} at {hourWord(hi)}</figcaption></figure>; }
  if (href === "/grid") { const all = peak.reduce((a, r) => a + r.gw, 0), at = peak.map((_, i) => peak.slice(0, i).reduce((a, r) => a + r.gw, 0));
    return <figure><svg viewBox={`0 0 ${all} 60`} preserveAspectRatio="none" aria-hidden="true">{peak.map((r, i) => <rect key={r.name} x={at[i]} width={Math.max(0, r.gw - 2)} y="0" height="60" className={i ? undefined : "p-hot"} style={i ? { opacity: Math.max(0.28, 1 - i * 0.09) } : undefined} />)}</svg><figcaption>That hour by region: {peak.slice(0, 3).map((r) => `${r.name} ${n0(r.gw)}`).join(", ")} GW</figcaption></figure>; }
  if (href === "/storage") { const top = b[b.length - 1][1];
    return <figure><svg viewBox={`0 0 ${b.length * 10} 60`} preserveAspectRatio="none" aria-hidden="true">{b.map(([y, v], i) => <rect key={y} x={i * 10} width="9" y={60 - (60 * v) / top} height={(60 * v) / top} className={i === b.length - 1 ? "p-hot" : undefined} />)}</svg><figcaption>Today&rsquo;s fleet by year started, added up, {b[0][0]} to {b[b.length - 1][0]}</figcaption></figure>; }
  return <ul className="p-list">{studies.slice(0, 3).map((s) => <li key={s}>{s}</li>)}</ul>;
}
/** A tool's sentence with its figure set in. A lead entry shows the figure on its own line first. */
function when(t: string, year: string) {
  const s = t.replace(/^newest /, "to ").replace(/, \d+ days held$/, ""), all = s.match(/\b\d{4}\b/g) ?? [];
  return (all.length && all.every((y) => y === year) && s !== year ? s.replaceAll(` ${year}`, "") : s).replace(/ (?=\d{4}\b)/g, "\u00a0");   // this year goes without saying
}
function say(href: string, words: string, year: string) {
  const x = index[href], f = x.figure.replace(/ /g, "\u00a0");
  return words.split(/(\{[fdy]\})/).map((w, i) => (w === "{f}" ? <b key={i}>{f}</b> : w === "{y}" ? x.what.match(/\b\d{4}\b/)![0] : w === "{d}" ? <time key={i}>{when(x.when, year)}</time> : w));
}

const COUNT: Record<number, string> = { 2: "Two", 3: "Three", 12: "Twelve", 13: "Thirteen", 14: "Fourteen", 15: "Fifteen", 16: "Sixteen" };
const Mark = ({ color = "#8C1515", size = 18 }: { color?: string; size?: number }) => <svg viewBox="10 13 80 74" width={(size * 80) / 74} height={size} aria-hidden="true"><path fill={color} d="M10 13h80v17H10zM10 41.500h56v17H10zM10 70h80v17H10z" /></svg>;
const Note = ({ n }: { n: number }) => <sup><a href={`#note-${n}`} aria-label={`Note ${n}`}>{n}</a></sup>;

export default function Front() {
  const today = todayPacific(), six = exchanges.slice(0, 6), first = six[0], { taker, source } = lead;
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
          <p className="f-deck">It took in more than it sent out in {taker.hoursIn === HOURS ? `every one of the ${HOURS} hours` : `${taker.hoursIn} of ${HOURS} hours`}, {n1(taker.gw)} gigawatts on average.<Note n={1} /> {source.part > 0.5 ? "Most of it" : "The largest part"} came from {the(source.name)}{source.sent > 0.005 && <>, which sent away power worth {n0(source.sent * 100)}% of its own use</>}.<Note n={2} /> It leaned hardest at {hourWord(lead.hard)} and least at {hourWord(lead.soft)}, {lead.clock}.</p>
          <div className="f-net">
            <h3>Gigawatts into {taker.name}, less what it sent out, each hour</h3>
            <svg viewBox={`0 0 ${HOURS} 100`} preserveAspectRatio="none" role="img" aria-label={`Between ${n1(taker.least)} and ${n1(taker.most)} gigawatts, in every hour of the week`}><path d={`M0,100${into.map((v, i) => `V${(100 - (100 * v) / Math.max(...into)).toFixed(1)}H${i + 1}`).join("")}V100Z`} />{lead.noons.map((i) => <line key={i} x1={i + 0.5} x2={i + 0.5} y1="100" y2="108" />)}</svg>
            <p><span>{day(week.from)}</span><span>least {n1(taker.least)}, most {n1(taker.most)}; ticks at noon</span><span>{day(week.to)}</span></p>
          </div>
          <h3 className="f-label">The six largest exchanges, average gigawatts</h3>
          <ol className="f-rank">{six.map((x) => <li key={x.id}><button type="button" data-pair={x.id} aria-label={`${x.from} to ${x.to}, ${n1(x.gw)} gigawatts: show it on the map`}><span>{x.from} to {x.to}</span><i><i style={{ width: `${(100 * x.gw) / first.gw}%` }} /></i><b>{n1(x.gw)}</b></button></li>)}</ol>
          <p className="f-src">{day(week.from)} to {dayYear(week.to)}. EIA, Form EIA&#8209;930.</p>
        </article>
        <Lead outline={map.outline} regions={regions} links={links} hours={hours} demand={usDemand} start={peak} first={[firstLink.a, firstLink.b]} home={taker.id} title={`Power between regions, ${Number(week.from.slice(8, 10))} to ${day(week.to)}`} />
      </div>

      <section className="f-fog" aria-labelledby="board">
        <div className="f-wrap">
          <header className="f-sec"><h2 id="board">The price board</h2><p>In the week to {day(mover.last.t)} {mover.where.split(",")[0]} {mover.week!.ch < 0 ? "fell" : "rose"} from {mover.week!.v.toFixed(2)} to {mover.last.v.toFixed(2)}, the board&rsquo;s largest move outside power. The newest prices come first{stale.length > 0 && <>; {stale.map((s) => s.name).join(" and ")}, dated in red, {stale.length > 1 ? "are" : "is"} weeks old</>}.</p><a href="/board">Every price</a></header>
          <Board rows={board14} />
          <p className="f-src">Each figure is its publisher&rsquo;s newest when the board was filled, on {day(boardBuilt)}. Power from each grid&rsquo;s operator; oil, fuels and gas from EIA, whose spot prices come from Refinitiv; fuel credits from the California Air Resources Board; the Treasury rate from the Federal Reserve.<Note n={3} /></p>
        </div>
      </section>

      <div className="f-wrap f-two">
        <section aria-labelledby="year">
          <p className="f-kicker">A year of prices</p>
          <h2 id="year" className="f-head2">Wholesale power in {cheap.place === "The northern Plains" ? "the northern Plains" : cheap.place} fell below zero for {n0(cheap.below)} hours of the year</h2>
          <p className="f-text">Each column is a day, each row an hour, midnight at the top. Green is an hour when a generator paid to have its power taken. {n0(cheap.noon * 100)}% of those hours in {cheap.place} fell between 8 am and 5 pm; on the northern Plains, {n0(100 - plains.noon * 100)}% fell outside them.<Note n={4} /></p>
          <YearStrips years={cheapFirst} />
          <p className="f-src">Real-time prices, {month(years[0].from)} to {month(years[0].to)}: {years.map((y) => `${y.grid} ${y.node}`).join(", ")}. Hours are each grid&rsquo;s standard time. Grey stripes: hours not held.</p>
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
        <header className="f-sec f-sec-in"><h2 id="inside">Inside the warehouse</h2><p>{n0(TOOLS.reduce((a, g) => a + g.items.length, 0))} tools for people who buy, build, report on or study energy. All read the same tables, so a price in one is the price in all.</p></header>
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
                <li id="note-1">EIA, Form EIA-930, <code>eia930_all_interchange</code>, {day(week.from)} to {dayYear(week.to)}, UTC days; the map&rsquo;s clock is Eastern. Each pair of balancing authorities is counted once and summed to EIA&rsquo;s {(COUNT[regions.length] ?? String(regions.length)).toLowerCase()} regions; {taker.name}&rsquo;s share is what came in, less what went out, over what it used.</li>
                <li id="note-2">Demand by region: <code>eia930_ba_demand_hourly</code>, summed from the authorities&rsquo; own reports. Regions with an hour missing are left out of the ranking. The map joins the areas of each region&rsquo;s balancing authorities as the Homeland Infrastructure Foundation-Level Data drew them in 2021.</li>
                <li id="note-3"><code>iso_hub_prices_history</code>, <code>ercot_all_hub_prices_history</code>, <code>eia_fuel_spot_prices</code>, <code>eia_product_spot_prices</code>, <code>eia_gas_storage_weekly</code>, <code>carb_lcfs_credit_prices</code>, <code>frb_treasury_yields</code>. The refining margin is our own sum: two barrels of gasoline and one of diesel, less three of WTI, for each barrel of crude.</li>
                <li id="note-4">ERCOT, CAISO and SPP, real-time prices averaged to the hour. {years.filter((y) => y.missing).map((y) => `${n0(y.missing)} hours of ${y.grid}`).join(" and ")} are not held; they are striped grey.</li>
                <li id="note-5">EIA, Form EIA-930, <code>eia930_all_generation</code>. &ldquo;Everything else&rdquo; is EIA&rsquo;s total less the six named: oil, geothermal, storage and what the authorities call other.</li>
              </ol>
            </section>
            <div className="f-aside">
            <section aria-labelledby="conf"><h2 id="conf">A confession</h2>
              <p className="f-confess">We say each evening how much power Texas will use the next day. Over {index["/forecast"].when} we were wrong by {index["/forecast"].figure} on average. The grid is large and we are not.</p>
            </section>
            <section aria-labelledby="corr"><h2 id="corr">Corrections</h2>
              <p>We keep a list of the faults we find in published data: {faults.figure} so far, {faults.fixed} mended, {faults.open} still open, as of {faults.when}. <a href="/data/faults">Read the list</a></p>
            </section>
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <section className="f-char" aria-label="ERW" data-slot="designer-character"><img src="/brand/erw-character.svg" alt="ERW, the warehouse's mascot" width="120" height="150" /></section>
            </div>
          </div>
        </div>
        <div className="f-card"><div className="f-wrap"><p><Mark color="#FFFFFF" size={26} /><span>The Energy Research Warehouse is the live, citable record of the US energy system.<small>Built at Stanford by Samuel Enrique Camacho, with Ben Domingue and Khalid Osman.</small></span></p><nav aria-label="Foot"><a href="/data">Data and methods</a><a href="/terms">Terms</a><a href="/privacy">Privacy</a></nav></div></div>
      </footer>
    </div>
  );
}
