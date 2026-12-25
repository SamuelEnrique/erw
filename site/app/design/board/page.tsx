// Chain 1001 (session 43700): the price board, a section page of the paper: every price the live board holds and may show, each with its history, its date and its source.
// Design only: it lands only if Samuel picks it. The figures and findings come from facts.ts; opening a price and finding one live in Desk.tsx.
import type { Metadata } from "next";
import type { ReactNode } from "react";
import { Note, Sheet } from "../grid/Sheet";
import { Desk, Find } from "./Desk";
import { Plot } from "./Plot";
import { States } from "./States";
import { built, count, day, gas, grids, isOld, lead, n0, oil, oldest, place, power, pump, sources, states, usual, world, type Cell } from "./facts";
import { move, say, unitOf, unitWords, when, type Move, type Row } from "./words";
import "./board.css";

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "Prices | Energy Research Warehouse" }, robots: { index: false, follow: false } };
const and = (a: string[]) => (a.length < 2 ? a.join("") : `${a.slice(0, -1).join(", ")} and ${a.at(-1)}`), WORD = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"];

/** A price is a button: it opens its own history. */
const P = ({ r, bare }: { r?: Row; bare?: boolean }) => (r ? <button type="button" data-price={r.id} title={`${r.l}, ${place(r)}: ${day(r)}`}>{bare ? say(r.v, unitOf(r)).replace("$", "") : say(r.v, unitOf(r))}</button> : null);
const M = ({ m, u }: { m?: Move; u: string }) => { const s = move(m, u); return <span className={s.startsWith("\u2212") ? "is-down" : undefined}>{s}</span>; };
function Trace({ r }: { r?: Row }) {
  if (!r?.sp) return null;
  const [, d, v] = r.sp, lo = Math.min(...v), hi = Math.max(...v), w = d[d.length - 1] - d[0] || 1, y = (x: number) => (hi === lo ? 12 : 22 - (20 * (x - lo)) / (hi - lo));
  return <svg className="b-trace" viewBox="0 0 100 24" preserveAspectRatio="none" aria-hidden="true"><path d={v.map((x, i) => `${i ? "L" : "M"}${((100 * (d[i] - d[0])) / w).toFixed(1)},${y(x).toFixed(1)}`).join("")} /></svg>;
}
/** What stretch of time a table's small lines cover: the same for nearly every row. */
const spans = (rows: Row[]) => { const d = rows.filter((r) => r.sp).map((r) => r.sp![1].at(-1)! - r.sp![1][0]).sort((a, b) => a - b), m = d[d.length >> 1]; return !m ? "" : m < 200 ? `${Math.round(m / 30.4)} months` : m < 500 ? "A year" : `${Math.round(m / 365)} years`; };
/** A list of prices as the stock page sets one: the name, the line, the price, what it did, and its date where that is not the table's. */
function Stock({ rows, title, name, week = false }: { rows: Row[]; title: ReactNode; name?: (r: Row) => [string, string?]; week?: boolean }) {
  const t = usual(rows), one = rows.find((r) => r.t === t)!, tally = rows.map(unitOf), u = [...tally].sort((a, b) => tally.filter((x) => x === b).length - tally.filter((x) => x === a).length)[0], other = (r: Row) => unitOf(r) !== u;
  return (
    <table className={`b-stock${week ? "" : " b-noweek"}`}>
      <caption><b>{title}</b><span>{`${u === "cents" ? "Cents " : /^USD/.test(u) ? "Dollars " : u === "percent" ? "Percent " : ""}${unitWords(u)}, `.replace(/^b/, "B")}{day(one)}</span></caption>
      <thead><tr><th scope="col"><span className="sr-only">Price of</span></th><th scope="col" className="c-line">{spans(rows)}</th><th scope="col">{u === "Bcf" || u === "MMcf" ? "Amount" : "Price"}</th>{week && <th scope="col">Week</th>}<th scope="col">Year</th></tr></thead>
      <tbody>{rows.map((r) => { const [a, b] = name ? name(r) : [r.l, place(r)]; return <tr key={r.id}>
        <th scope="row">{a.replace(/'/g, "\u2019")}{(b || other(r) || r.t !== t) && <small>{[b, other(r) ? unitWords(unitOf(r)) : ""].filter(Boolean).join(", ").replace(/'/g, "\u2019")}{r.t !== t && <>{(b || other(r)) && ", "}<time className={isOld(r) ? "is-old" : undefined}>{day(r)}</time></>}</small>}</th>
        <td className="c-line"><Trace r={r} /></td><td><P r={r} /></td>{week && <td><M m={r.w} u={r.u} /></td>}<td><M m={r.y} u={r.u} /></td></tr>; })}</tbody>
    </table>
  );
}
const Head = ({ id, kicker, children, text }: { id: string; kicker: string; children: ReactNode; text?: ReactNode }) => <header className="b-head"><p className="f-kicker">{kicker}</p><h2 id={id} className="f-head2">{children}</h2>{text && <p className="f-text">{text}</p>}</header>;

/** A price on a day of its own: the button opens its history at that day. */
const C = ({ c }: { c?: Cell }) => (c ? <button type="button" data-price={c.r.id} data-on={c.t} title={`${c.r.l}, ${place(c.r)}: ${when(c.t, c.r.f, built)}`}>{say(c.v, unitOf(c.r))}</button> : null);
const Pc = ({ v }: { v: number | null | undefined }) => (v === null || v === undefined ? null : <M m={[v, v, ""]} u="" />);
const HubHead = ({ zones }: { zones?: boolean }) => <thead><tr className="h-two"><td colSpan={2} /><th scope="colgroup" colSpan={5}>Set the day before, for {when(power[zones ? "zones" : "hubs"].flatMap((x) => ("hubs" in x ? x.hubs : [x]))[0].day, "D", built)}</th><th scope="colgroup" colSpan={4}>The last day with real-time prices</th></tr>
  <tr><th scope="col">{zones ? "Zone" : "Hub"}</th><th scope="col" className="c-line">Since September</th><th scope="col">Day-ahead</th><th scope="col">Week</th><th scope="col">Year</th><th scope="col">Battery</th><th scope="col">Gas plant</th><th scope="col">Day-ahead</th><th scope="col">Real time</th><th scope="col">Difference</th><th scope="col">Battery</th></tr></thead>;
const HubRows = ({ rows }: { rows: (typeof power.zones)[number][] }) => rows.map((x) => <tr key={x.key}><th scope="row">{x.name}{x.newer && <small>{day(x.newer)}: <P r={x.newer} /></small>}</th><td className="c-line"><Trace r={x.da} /></td>
    <td className="c-main" data-is="Day-ahead"><C c={{ r: x.da, v: x.ahead.v, t: x.day }} /></td><td data-is="In a week"><Pc v={x.ahead.w} /></td><td data-is="In a year"><Pc v={x.ahead.y} /></td><td data-is="Battery" data-more=""><C c={x.ahead.battery} /></td><td data-is="Gas plant" data-more=""><C c={x.ahead.gas} /></td>
    <td className="c-then" data-is="Day-ahead then" data-more=""><C c={x.then.da} /></td><td data-is="Real time"><C c={x.then.rt} /></td><td data-is="Difference" data-more=""><C c={x.then.gap} /></td><td data-is="Battery, real time" data-more=""><C c={x.then.battery} /></td></tr>);
const Real = ({ days }: { days: string[] }) => { const d = [...new Set(days.filter(Boolean))]; return <>{d.map((x) => when(x, "D", built)).join(" and ")}</>; };

export default function Page() {
  const { ranked, pct, far, oil: brent, gas: hh, oilHigh, gasHigh, head, lines, band } = lead;
  return (
    <Sheet at="/board" title="Prices" line={<>{count.toLocaleString("en-US")} prices of energy, each with its history, its date and its source</>}
      notes={[
        <>Spot prices of oil, fuels and gas are EIA&rsquo;s daily series, which come out some days late: the newest here is {day(brent.r)}. A change is counted from the last price held a week, a month or a year before. The board was read on {when(built.slice(0, 10), "D", "0000")}.</>,
        <>A hub&rsquo;s price is the mean of its day&rsquo;s hours, local time. Day-ahead is the price set the day before; real time is what the hour then cost. Of the seven grids that run markets this page shows three, and its dearest and cheapest are of those three: the prices of {and(grids)} are not shown, because their publishers&rsquo; terms ask for a permission that is not yet recorded.</>,
        <>Battery: the four dearest hours of the day less the four cheapest, before losses. Gas plant margin (the spark spread): the hub&rsquo;s day-ahead price less the cost of the gas a plant burns for it, at Henry Hub&rsquo;s price and seven million Btu a megawatt-hour. Coal plant margin (the dark spread) is the same for coal, by the month. Gas costs more or less than that at each hub, in California above all, so the margin is an indication. California burns almost no coal; its coal figure is only the same sum. Reserves: California&rsquo;s price is that of its system with its interties; a price inside it is added in the few hours it is not zero.</>,
        <>A crack spread is what a refiner&rsquo;s products fetch less what its crude costs, a barrel. Three-two-one: three barrels of crude into two of gasoline and one of diesel.</>,
        <>Storage is EIA&rsquo;s weekly count of working gas. Prices and volumes of liquefied gas are EIA&rsquo;s, by the terminal it left from, monthly.</>,
        <>EIA&rsquo;s weekly survey of filling stations, taxes included, for the regions, nine states and ten cities it covers.</>,
        <>Electricity: EIA-861M, what customers paid on average, taxes and fixed charges included. Gas: EIA&rsquo;s Natural Gas Monthly. Fuel at power plants: EIA-923. Heating: EIA&rsquo;s weekly survey, taken from October to March, so a summer has no price. {oldest} of the page&rsquo;s {count.toLocaleString("en-US")} prices are old for their kind, and print their date.</>,
        <>World prices: the World Bank&rsquo;s Pink Sheet and the IMF&rsquo;s commodity prices, monthly averages; Japan&rsquo;s is what its imports cost, contracts included, not a spot price. The board holds no futures. Yields: Federal Reserve, release H.15; their changes are in percentage points. Carbon: California Air Resources Board.</>,
      ]}
      tables={<p>The board&rsquo;s own file, built from the warehouse&rsquo;s tables every day. Its sources, each with its table: {sources.join("; ")}.</p>}>
      <Desk>
        <div className="f-wrap b-bar"><nav aria-label="On this page"><ul>{[["Power", "power"], ["Oil", "oil"], ["Gas", "gas"], ["Pump", "pump"], ["States", "states"], ["World", "world"]].map(([w, h]) => <li key={h}><a href={`#${h}`}>{w}</a></li>)}</ul></nav><Find count={count} /></div>
        <div id="lead" className="f-wrap b-lead">
          <section aria-labelledby="b-l">
            <p className="f-kicker">The week to {day(brent.r)}</p>
            <h2 id="b-l" className="f-head">{head}</h2>
            <p className="f-deck">Brent, the world&rsquo;s benchmark, closed at {say(brent.r.v, brent.r.u)} a barrel; its high of the past year was {say(oilHigh[1], brent.r.u)}, on {when(oilHigh[0], "D", built)}. Gas at Henry Hub closed at {say(hh.r.v, hh.r.u)} a million Btu. Its high was {say(gasHigh[1], hh.r.u)}, on {when(gasHigh[0], "D", built)}.<Note n={1} /></p>
            <figure className="b-fig"><figcaption>Each price against its own on {when(brent.r.w![2], "D", built)}, percent; the week since is shaded</figcaption><Plot lines={lines} pct band={band} zero={band[0]} label="Crude oil and natural gas, percent change: use the arrow keys to read a day" /></figure>
          </section>
          <section className="b-week" aria-labelledby="b-w">
            <h2 id="b-w">The week&rsquo;s moves</h2><p className="f-src">Spot prices, {day(brent.r)} against a week before</p>
            <ol><li className="b-cols" aria-hidden="true"><span /><b>Price</b><i /><b>Week</b><b>Year</b></li>{ranked.map((q) => <li key={q.r.id}><span>{q.name}<small>{q.at}, {unitWords(q.r.u)}</small></span><P r={q.r} /><i aria-hidden="true"><i className={pct(q) < 0 ? "is-fall" : undefined} style={{ width: `${(50 * Math.abs(pct(q))) / far}%` }} /></i><b><M m={q.r.w} u="" /></b><b><M m={q.r.y} u="" /></b></li>)}</ol>
            <p className="f-src">Any price on this page opens its history, date and source. {oldest} of the {count.toLocaleString("en-US")} have had no new figure for some time; each prints its date.</p>
          </section>
        </div>

        <section className="f-wrap b-sec" aria-labelledby="power">
          <Head id="power" kicker="Power" text={<>Of the hubs of three grids, day-ahead for {when(power.t, "D", built)}: {say(power.dear.v, "USD/MWh")} against {say(power.cheap.v, "USD/MWh")} a megawatt-hour, {power.ratio} as much.<Note n={2} /></>}>Power cost most in {power.dear.name} and least {/Plains/.test(power.cheap.name) ? "on" : "in"} {power.cheap.name}</Head>
          <label className="b-all"><input type="checkbox" />Batteries, gas plants and the rest</label>
          <table className="b-hubs"><caption className="sr-only">Power prices by hub, dollars a megawatt-hour</caption><HubHead />
            {power.hubs.map((g) => <tbody key={g.grid}><tr className="h-grid"><th colSpan={7} scope="colgroup">{g.where}<span>{g.grid}</span></th><td colSpan={4}><Real days={g.hubs.map((x) => x.real)} /></td></tr><HubRows rows={g.hubs} /></tbody>)}</table>
          <p className="f-src">Dollars a megawatt-hour. Battery: a day&rsquo;s four dearest hours less its four cheapest. Gas plant: what is left after buying gas at Henry Hub&rsquo;s price.<Note n={3} /></p>
          <details className="b-more"><summary>{power.zones.length} load zones in Texas</summary><table className="b-hubs"><HubHead zones /><tbody><tr className="h-grid"><th colSpan={7} scope="colgroup">Texas<span>ERCOT</span></th><td colSpan={4}><Real days={power.zones.map((x) => x.real)} /></td></tr><HubRows rows={power.zones} /></tbody></table></details>
          <div className="b-flow">
            <table className="b-grid"><caption><b>On and off the peak</b><span>Dollars a megawatt-hour</span></caption><thead><tr><th scope="col"><span className="sr-only">Measure</span></th>{power.near.map(([k, w]) => <th key={k} scope="col">{w}</th>)}</tr></thead>
              {power.close.map((g) => <tbody key={g.title}><tr className="h-in"><th scope="rowgroup" colSpan={g.days ? 1 : 4}>{g.title}</th>{g.days?.map((t, i) => <td key={i}>{when(t, g.monthly ? "M" : "D", built, true)}</td>)}</tr>{g.rows.map((x) => <tr key={x.name}><th scope="row">{x.name}</th>{x.cells.map((c, k) => <td key={k}><C c={c} /></td>)}</tr>)}</tbody>)}</table>
            <table className="b-grid"><caption><b>From one hub to another</b><span>Dollars a megawatt-hour, the first less the second</span></caption><thead><tr><th scope="col"><span className="sr-only">Hubs</span></th><th scope="col">Day-ahead {when(power.t, "D", built, true)}</th><th scope="col" colSpan={2}>Real time, its last day</th></tr></thead>
              <tbody>{power.apart.map((x) => <tr key={x.name}><th scope="row">{x.name.replace(/(CAISO|ERCOT|SPP) /g, "").replace("Hub average", "Texas").replace("North hub less South hub", "Plains, north less south").replace("Texas less North hub", "Texas less the northern Plains").replace(/ \((NP15|SP15)\)/g, "")}</th><td><C c={x.da} /></td><td><C c={x.rt} /></td><td className="c-day">{x.rt && when(x.rt.t, "D", built, true)}</td></tr>)}</tbody></table>
            <Stock rows={power.more} title="Where the plants stand, in Texas" name={(r) => [/nodes/.test(r.id) ? `${r.a.split(",")[0].replace("every point", "All pricing points").replace("gas plants' points", "Gas plants").replace("solar plants' points", "Solar farms").replace("wind plants' points", "Wind farms").replace("storage points", "Batteries").replace("storage", "Batteries")}, against the hub` : r.l.replace("ERCOT ", "").replace(" (RTRDPA)", "").replace(/^./, (c) => c.toUpperCase()), /cp4/.test(r.id) ? "at the summer month\u2019s peak" : undefined]} />
          </div>
          <div className="b-two">{power.reserves.map((p, i) => <table key={i} className="b-grid b-keep"><caption><b>{i ? "The same in Texas and on the Plains" : "Keeping California\u2019s grid steady"}</b><span>{i ? "Not updated since October, dollars" : "Dollars to hold a megawatt ready for an hour, day-ahead"}</span></caption><thead><tr><th scope="col"><span className="sr-only">Service</span></th>{p.systems.map((s) => <th key={s.name} scope="col">{s.name}<small>{when(s.t.t, "D", built, true)}</small></th>)}</tr></thead>
            <tbody>{p.rows.map((x) => <tr key={x.name}><th scope="row">{x.name}</th>{x.cells.map((r, k) => <td key={k}><P r={r} /></td>)}</tr>)}</tbody></table>)}</div>
        </section>

        <section className="f-wrap b-sec" aria-labelledby="oil">
          <Head id="oil" kicker="Oil">{oil.head}</Head>
          <div className="b-three">
            <div><Stock rows={oil.daily} title="Crude oil" week />
            <table className="b-grid"><caption><b>What refiners paid for crude</b><span>Dollars a barrel, {day(oil.refiners[0].cells[2]!)} for the country, {day(oil.refiners[1].cells[2]!)} for regions</span></caption><thead><tr><th scope="col"><span className="sr-only">Region</span></th><th scope="col">Domestic</th><th scope="col">Imported</th><th scope="col">Both</th></tr></thead>
              <tbody>{oil.refiners.map((x) => <tr key={x.name}><th scope="row">{x.name}</th>{x.cells.map((r, k) => <td key={k}><P r={r} /></td>)}</tr>)}</tbody></table></div>
            <Stock rows={oil.products} title="Fuels at wholesale" week />
            <Stock rows={oil.spreads} title={<>What refining adds<Note n={4} /></>} week />
          </div>
          <details className="b-more"><summary>Crude by its grade: {oil.wells.length} at the well, {oil.landed.length + oil.fob.length} imported</summary><div className="b-three"><Stock rows={oil.wells} title="First sale, at the well" name={(r) => [r.l]} /><Stock rows={oil.landed} title="Imported, landed" name={(r) => [r.l]} /><Stock rows={oil.fob} title="Imported, as loaded abroad" name={(r) => [r.l]} /></div></details>
        </section>

        <section className="f-wrap b-sec" aria-labelledby="gas">
          <Head id="gas" kicker="Natural gas" text={<>{n0(gas.us.v)} billion cubic feet on {day(gas.us)}, {n0(Math.abs(gas.us.w![1]))} {gas.us.w![1] < 0 ? "less" : "more"} than a week before and {n0(Math.abs(gas.five[1]))}% {gas.five[1] < 0 ? "below" : "above"} the five-year average for the week.<Note n={5} /></>}>{gas.head}</Head>
          <div className="b-three">
            <div><Stock rows={gas.hub} title="At the hub" week name={(r) => ["Henry Hub", place(r)]} /><Stock rows={gas.spreads} title="Abroad less at home" name={(r) => [r.l.replace("Natural gas, ", "")]} /></div>
            <div><Stock rows={gas.store} title="Gas in storage" week name={(r) => [place(r).replace("South Central, salt", "South Central, in salt").replace("South Central, nonsalt", "South Central, elsewhere")]} />
            <Stock rows={gas.flows} title="Across the border" name={(r) => [r.l.replace("LNG exports, United States", "Liquefied gas, all terminals").replace("Pipeline exports", "By pipe").replace("Pipeline imports", "By pipe")]} /></div>
            <table className="b-grid"><caption><b>Gas shipped as liquid</b><span>{day(gas.ports[0].sent!)}</span></caption><thead><tr><th scope="col"><span className="sr-only">Terminal</span></th><th scope="col">Billion cubic feet</th><th scope="col">Dollars a thousand</th></tr></thead>
              <tbody>{gas.ports.map((x) => <tr key={x.name}><th scope="row">{x.name}<small>{x.state}</small></th><td><P r={x.sent} /></td><td><P r={x.price} /></td></tr>)}</tbody></table>
          </div>
        </section>

        <section className="f-wrap b-sec" aria-labelledby="pump">
          <Head id="pump" kicker="At the pump" text={<>The country&rsquo;s average is {say(pump.us.gas!.v, "USD/gal")} for regular and {say(pump.us.diesel!.v, "USD/gal")} for diesel, {day(pump.us.gas!)}.<Note n={6} /></>}>{pump.head}</Head>
          <div className="b-three b-pump">{pump.groups.map((g, k) => <table key={g.title} className="b-grid"><caption><b>{g.title}</b><span>Dollars a gallon</span></caption><thead><tr><th scope="col"><span className="sr-only">Place</span></th><th scope="col" className="c-bar"><span className="sr-only">Regular, drawn</span></th><th scope="col">Regular</th>{k < 2 && <th scope="col">Diesel</th>}</tr></thead>
            <tbody>{(k === 0 ? [pump.us, ...g.rows] : g.rows).map((x) => <tr key={x.name} className={x === pump.us ? "is-us" : undefined}><th scope="row">{x.name}</th><td className="c-bar"><i style={{ width: `${(100 * x.gas!.v) / pump.far}%` }} /></td><td><P r={x.gas} bare /></td>{k < 2 && <td><P r={x.diesel} bare /></td>}</tr>)}</tbody></table>)}</div>
          <p className="f-src">All grades of gasoline together, the country: {pump.grades.map((r) => <P key={r.id} r={r} />)}</p>
        </section>

        <section className="f-fog b-states" aria-labelledby="states"><div className="f-wrap">
          <States list={states.list} names={states.names}><p className="f-text">Choose a price; open a square for the state&rsquo;s own history.<Note n={7} /></p></States>
        </div></section>

        <section className="f-wrap b-sec" aria-labelledby="world">
          <Head id="world" kicker="Abroad, metals and money" text={<>{say(world.eu.v, world.eu.u)} a million Btu against {say(world.us.v, world.us.u)}.<Note n={8} /></>}>{world.head}</Head>
          <div className="b-flow"><Stock rows={world.rows} title="Energy abroad" name={(r) => [r.l]} /><Stock rows={world.metals} title="Metals" name={(r) => [r.l]} /><Stock rows={world.rates} title="What borrowing costs" week name={(r) => [r.l.replace("US Treasury yield, ", "Treasury, ")]} /><Stock rows={world.carbon} title="Carbon in California" name={(r) => [r.l.replace("California ", "").replace(/^./, (c) => c.toUpperCase()), r.a.split(",")[0]]} /></div>
        </section>
        <p className="f-wrap f-src b-held">The prices of {WORD[grids.length]} grids, {and(grids)}, are left off until their publishers&rsquo; permission is recorded.<Note n={2} /></p>
      </Desk>
    </Sheet>
  );
}
