// Chain 1001 (session 43700): the price board, a section page of the paper: every price the live board holds and may show, each with its history, its date and its source.
// Design only: it lands only if Samuel picks it. The figures and findings come from facts.ts; opening a price and finding one live in Desk.tsx.
import type { Metadata } from "next";
import type { ReactNode } from "react";
import { Note, Sheet } from "../grid/Sheet";
import { Desk, Find } from "./Desk";
import { Plot } from "./Plot";
import { States } from "./States";
import { built, count, day, gas, grids, isOld, lead, n0, oil, oldest, place, power, pump, sources, states, usual, world } from "./facts";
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
/** A list of prices as the stock page sets one: the name, the line, the price, what it did, and its date where that is not the table's. */
function Stock({ rows, title, name, week = false, unit }: { rows: Row[]; title: ReactNode; name?: (r: Row) => [string, string?]; week?: boolean; unit?: boolean }) {
  const t = usual(rows), one = rows.find((r) => r.t === t)!, u = unitOf(rows[0]), same = rows.every((r) => unitOf(r) === u);
  return (
    <table className={`b-stock${week ? "" : " b-noweek"}`}>
      <caption><b>{title}</b><span>{same && !unit ? `${u === "cents" ? "Cents " : /^USD/.test(u) ? "Dollars " : ""}${unitWords(u)}, `.replace(/^b/, "B") : ""}{day(one)}</span></caption>
      <thead><tr><th scope="col"><span className="sr-only">Price of</span></th><th scope="col" className="c-line"><span className="sr-only">Its line</span></th><th scope="col">{u === "Bcf" || u === "MMcf" ? "Amount" : "Price"}</th>{week && <th scope="col">Week</th>}<th scope="col">Year</th></tr></thead>
      <tbody>{rows.map((r) => { const [a, b] = name ? name(r) : [r.l, place(r)]; return <tr key={r.id}>
        <th scope="row">{a}{(b || !same || unit || r.t !== t) && <small>{[b, !same || unit ? unitWords(unitOf(r)) : ""].filter(Boolean).join(", ")}{r.t !== t && <>{(b || !same || unit) && ", "}<time className={isOld(r) ? "is-old" : undefined}>{day(r)}</time></>}</small>}</th>
        <td className="c-line"><Trace r={r} /></td><td><P r={r} /></td>{week && <td><M m={r.w} u={r.u} /></td>}<td><M m={r.y} u={r.u} /></td></tr>; })}</tbody>
    </table>
  );
}
const Head = ({ id, kicker, children, text }: { id: string; kicker: string; children: ReactNode; text?: ReactNode }) => <header className="b-head"><p className="f-kicker">{kicker}</p><h2 id={id} className="f-head2">{children}</h2>{text && <p className="f-text">{text}</p>}</header>;

const HUBS = [["Day-ahead", "da"], ["Real time", "rt"], ["Day-ahead less real time", "gap"], ["Battery, day-ahead", "bda"], ["Battery, real time", "brt"], ["Gas plant", "spark"]] as const;
const Hubs = ({ rows, t }: { rows: (typeof power.zones)[number][]; t: string }) => rows.map((x) => <tr key={x.key}><th scope="row">{x.name}{x.da && x.da.t !== t && <small><time>{day(x.da)}</time></small>}</th><td className="c-line"><Trace r={x.da} /></td>
    <td className="c-main" data-is="Day-ahead"><P r={x.da} /></td><td data-is="In a week"><M m={x.da?.w} u="" /></td><td data-is="In a year"><M m={x.da?.y} u="" /></td>{HUBS.slice(1).map(([w, k]) => <td key={k} data-is={w}><P r={x[k]} /></td>)}</tr>);

export default function Page() {
  const { ranked, pct, far, oil: brent, gas: hh, oilHigh, gasHigh, head, lines, band } = lead;
  const hubT = usual(power.hubs.flatMap((g) => g.hubs.map((x) => x.da!))), zoneT = usual(power.zones.map((x) => x.da!));
  const HubHead = <thead><tr><th scope="col">Hub</th><th scope="col" className="c-line">Since September</th><th scope="col">Day-ahead</th><th scope="col">Week</th><th scope="col">Year</th><th scope="col">Real time</th><th scope="col">Day-ahead less real time</th><th scope="col">Battery, day-ahead</th><th scope="col">Battery, real time</th><th scope="col">Gas plant margin</th></tr></thead>;
  return (
    <Sheet at="/board" title="Prices" line={<>{count.toLocaleString("en-US")} prices of energy, each with its history, its date and its source</>}
      notes={[
        <>Spot prices of oil, fuels and gas are EIA&rsquo;s daily series, which come out some days late: the newest here is {day(brent.r)}. A change is counted from the last price held a week, a month or a year before. The board was read on {when(built.slice(0, 10), "D", "0000")}.</>,
        <>A hub&rsquo;s price is the mean of its day&rsquo;s hours, local time. Day-ahead is the price set the day before; real time is what the hour then cost. Of the seven grids that run markets, this page shows three: the prices of {and(grids)} are not shown, because their publishers&rsquo; terms ask for a permission that is not yet recorded.</>,
        <>Battery: the four dearest hours of the day less the four cheapest, before losses. Gas plant margin (the spark spread): the hub&rsquo;s day-ahead price less the cost of the gas a plant burns for it, at Henry Hub&rsquo;s price and seven million Btu a megawatt-hour. Coal plant margin (the dark spread) is the same for coal, by the month. All are indications, not offers.</>,
        <>A crack spread is what a refiner&rsquo;s products fetch less what its crude costs, a barrel. Three-two-one: three barrels of crude into two of gasoline and one of diesel.</>,
        <>Storage is EIA&rsquo;s weekly count of working gas. Prices and volumes of liquefied gas are EIA&rsquo;s, by the terminal it left from, monthly.</>,
        <>EIA&rsquo;s weekly survey of filling stations, taxes included, for the regions, nine states and ten cities it covers.</>,
        <>Electricity: EIA-861M, what customers paid on average, taxes and fixed charges included. Gas: EIA&rsquo;s Natural Gas Monthly. Fuel at power plants: EIA-923. Heating: EIA&rsquo;s weekly survey, taken from October to March, so a summer has no price. {oldest} of the page&rsquo;s {count.toLocaleString("en-US")} prices are old for their kind, and print their date.</>,
        <>World prices: the World Bank&rsquo;s Pink Sheet and the IMF&rsquo;s commodity prices, monthly averages. Yields: Federal Reserve, release H.15; their changes are in percentage points. Carbon: California Air Resources Board.</>,
      ]}
      tables={<p>The board&rsquo;s own file, built from the warehouse&rsquo;s tables every day. Its sources, each with its table: {sources.join("; ")}.</p>}>
      <Desk>
        <div className="f-wrap b-bar"><nav aria-label="On this page"><ul>{[["Power", "power"], ["Oil", "oil"], ["Gas", "gas"], ["Pump", "pump"], ["States", "states"], ["World", "world"]].map(([w, h]) => <li key={h}><a href={`#${h}`}>{w}</a></li>)}</ul></nav><Find count={count} /></div>
        <div id="lead" className="f-wrap b-lead">
          <section aria-labelledby="b-l">
            <p className="f-kicker">The week to {day(brent.r)}</p>
            <h2 id="b-l" className="f-head">{head}</h2>
            <p className="f-deck">Brent, the world&rsquo;s benchmark, closed at {say(brent.r.v, brent.r.u)} a barrel; its high of the past year was {say(oilHigh[1], brent.r.u)}, on {when(oilHigh[0], "D", built)}. Gas at Henry Hub closed at {say(hh.r.v, hh.r.u)} a million Btu. Its high was {say(gasHigh[1], hh.r.u)}, on {when(gasHigh[0], "D", built)}.<Note n={1} /></p>
            <figure className="b-fig"><figcaption>Change in price since {when(new Date(lines[0].pts[0][0] * 86_400_000).toISOString().slice(0, 10), "D", built)}; the last week is shaded</figcaption><Plot lines={lines} pct band={band} label="Crude oil and natural gas, percent change: use the arrow keys to read a day" /></figure>
          </section>
          <section className="b-week" aria-labelledby="b-w">
            <h2 id="b-w">The week&rsquo;s moves</h2><p className="f-src">Spot prices, {day(brent.r)} against a week before</p>
            <p className="b-cols" aria-hidden="true"><span>Price</span><span>Week</span><span>Year</span></p><ol>{ranked.map((q) => <li key={q.r.id}><span>{q.name}<small>{q.at}, {unitWords(q.r.u)}</small></span><P r={q.r} /><i aria-hidden="true"><i className={pct(q) < 0 ? "is-fall" : undefined} style={{ width: `${(50 * Math.abs(pct(q))) / far}%` }} /></i><b><M m={q.r.w} u="" /></b><b><M m={q.r.y} u="" /></b></li>)}</ol>
            <p className="f-src">Any price on this page opens its history.</p>
          </section>
        </div>

        <section className="f-wrap b-sec" aria-labelledby="power">
          <Head id="power" kicker="Power" text={<>Day-ahead, {when(power.t, "D", built)}: {say(power.dear.v, "USD/MWh")} against {say(power.cheap.v, "USD/MWh")} a megawatt-hour, {power.ratio} as much.<Note n={2} /></>}>Power cost most in {power.dear.name} and least {/Plains/.test(power.cheap.name) ? "on" : "in"} {power.cheap.name}</Head>
          <table className="b-hubs"><caption className="sr-only">Power prices by hub, dollars a megawatt-hour</caption>{HubHead}
            {power.hubs.map((g) => <tbody key={g.grid}><tr className="h-grid"><th colSpan={10} scope="colgroup">{g.where}<span>{g.grid}</span></th></tr><Hubs rows={g.hubs} t={hubT} /></tbody>)}</table>
          <p className="f-src">Dollars a megawatt-hour, {when(hubT, "D", built)}; real time is the last whole day.<Note n={3} /></p>
          <details className="b-more"><summary>{power.zones.length} load zones in Texas</summary><table className="b-hubs">{HubHead}<tbody><Hubs rows={power.zones} t={zoneT} /></tbody></table><p className="f-src">Dollars a megawatt-hour, {when(zoneT, "D", built)}.</p></details>
          <div className="b-flow">
            <table className="b-grid"><caption><b>On and off the peak</b><span>Dollars a megawatt-hour; the heat rate in million Btu</span></caption><thead><tr><th scope="col"><span className="sr-only">Measure</span></th>{power.near.map(([k, w]) => <th key={k} scope="col">{w}</th>)}</tr></thead>
              <tbody>{power.close.map((x, i) => <tr key={i}><th scope="row">{x.name}</th>{x.cells.map((r, k) => <td key={k}><P r={r} /></td>)}</tr>)}</tbody></table>
            <table className="b-grid"><caption><b>From one hub to another</b><span>Dollars a megawatt-hour, the first less the second</span></caption><thead><tr><th scope="col"><span className="sr-only">Hubs</span></th><th scope="col">Day-ahead</th><th scope="col">Real time</th></tr></thead>
              <tbody>{power.apart.map((x) => <tr key={x.name}><th scope="row">{x.name.replace(/(CAISO|ERCOT|SPP) /g, "").replace("Hub average", "Texas").replace("North hub less South hub", "Plains, north less south").replace("Texas less North hub", "Texas less the northern Plains").replace(/ \((NP15|SP15)\)/g, "")}</th><td><P r={x.da} /></td><td><P r={x.rt} /></td></tr>)}</tbody></table>
            <Stock rows={power.more} title="Elsewhere in Texas" unit name={(r) => [/nodes/.test(r.id) ? `${r.a.split(",")[0].replace("every point", "Every point").replace("gas plants", "Gas plants").replace("solar plants", "Solar plants").replace("wind plants", "Wind plants").replace("storage", "Storage")}, less the hub` : r.l.replace("ERCOT ", "").replace(" (RTRDPA)", "").replace(/^./, (c) => c.toUpperCase()), /cp4/.test(r.id) ? "at the summer month\u2019s peak" : undefined]} />
          </div>
          <table className="b-grid b-wide"><caption><b>Keeping the grid steady</b><span>What each grid pays to hold a megawatt ready for an hour, day-ahead, dollars; a blank is a price the page does not hold</span></caption><thead><tr><th scope="col"><span className="sr-only">Service</span></th>{power.reserves.systems.map((s) => <th key={s.name} scope="col">{s.name}<small className={isOld(s.t) ? "is-old" : undefined}>{day(s.t)}</small></th>)}</tr></thead>
            <tbody>{power.reserves.rows.map((x) => <tr key={x.name}><th scope="row">{x.name}</th>{x.cells.map((r, k) => <td key={k}><P r={r} /></td>)}</tr>)}</tbody></table>
        </section>

        <section className="f-wrap b-sec" aria-labelledby="oil">
          <Head id="oil" kicker="Oil">{oil.head}</Head>
          <div className="b-flow">
            <Stock rows={oil.daily} title="Crude oil" week /><Stock rows={oil.products} title="Fuels at wholesale" week />
            <Stock rows={oil.spreads} title={<>What refining adds<Note n={4} /></>} week />
            <table className="b-grid"><caption><b>What refiners paid for crude</b><span>Dollars a barrel, {day(oil.refiners[0].cells[2]!)} for the country, {day(oil.refiners[1].cells[2]!)} for regions</span></caption><thead><tr><th scope="col"><span className="sr-only">Region</span></th><th scope="col">Domestic</th><th scope="col">Imported</th><th scope="col">Both</th></tr></thead>
              <tbody>{oil.refiners.map((x) => <tr key={x.name}><th scope="row">{x.name}</th>{x.cells.map((r, k) => <td key={k}><P r={r} /></td>)}</tr>)}</tbody></table>
          </div>
          <details className="b-more"><summary>Crude by its grade: {oil.wells.length} at the well, {oil.landed.length + oil.fob.length} imported</summary><div className="b-three"><Stock rows={oil.wells} title="First sale, at the well" name={(r) => [r.l]} /><Stock rows={oil.landed} title="Imported, landed" name={(r) => [r.l]} /><Stock rows={oil.fob} title="Imported, as loaded abroad" name={(r) => [r.l]} /></div></details>
        </section>

        <section className="f-wrap b-sec" aria-labelledby="gas">
          <Head id="gas" kicker="Natural gas" text={<>{n0(gas.us.v)} billion cubic feet on {day(gas.us)}.<Note n={5} /></>}>{gas.head}</Head>
          <div className="b-flow">
            <Stock rows={gas.hub} title="At the hub" week name={(r) => ["Henry Hub", place(r)]} /><Stock rows={gas.spreads} title="Abroad less at home" name={(r) => [r.l.replace("Natural gas, ", "")]} />
            <Stock rows={gas.store} title="Gas in storage" week name={(r) => [place(r).replace("South Central, salt", "South Central, in salt").replace("South Central, nonsalt", "South Central, elsewhere")]} />
            <table className="b-grid"><caption><b>Gas shipped as liquid</b><span>{day(gas.ports[0].sent!)}</span></caption><thead><tr><th scope="col"><span className="sr-only">Terminal</span></th><th scope="col">Billion cubic feet</th><th scope="col">Dollars a thousand</th></tr></thead>
              <tbody>{gas.ports.map((x) => <tr key={x.name}><th scope="row">{x.name}<small>{x.state}</small></th><td><P r={x.sent} /></td><td><P r={x.price} /></td></tr>)}</tbody></table>
              <Stock rows={gas.flows} title="Across the border" name={(r) => [r.l.replace("LNG exports, United States", "Liquefied gas, all terminals").replace("Pipeline exports", "By pipe").replace("Pipeline imports", "By pipe")]} />
          </div>
        </section>

        <section className="f-wrap b-sec" aria-labelledby="pump">
          <Head id="pump" kicker="At the pump" text={<>The country&rsquo;s average is {say(pump.us.gas!.v, "USD/gal")} for regular and {say(pump.us.diesel!.v, "USD/gal")} for diesel, {day(pump.us.gas!)}.<Note n={6} /></>}>{pump.head}</Head>
          <div className="b-three b-pump">{pump.groups.map((g, k) => <table key={g.title} className="b-grid"><caption><b>{g.title}</b><span>Dollars a gallon</span></caption><thead><tr><th scope="col"><span className="sr-only">Place</span></th><th scope="col" className="c-bar"><span className="sr-only">Regular, drawn</span></th><th scope="col">Regular</th>{k < 2 && <th scope="col">Diesel</th>}</tr></thead>
            <tbody>{(k === 0 ? [pump.us, ...g.rows] : g.rows).map((x) => <tr key={x.name} className={x === pump.us ? "is-us" : undefined}><th scope="row">{x.name}</th><td className="c-bar"><i style={{ width: `${(100 * x.gas!.v) / pump.far}%` }} /></td><td><P r={x.gas} bare /></td>{k < 2 && <td><P r={x.diesel} bare /></td>}</tr>)}</tbody></table>)}</div>
          <p className="f-src">All grades of gasoline together, the country: {pump.grades.map((r) => <P key={r.id} r={r} />)}</p>
        </section>

        <section className="f-fog b-states" aria-labelledby="states"><div className="f-wrap">
          <Head id="states" kicker="State by state" text={<>Choose a price; open a square for the state&rsquo;s own history.<Note n={7} /></>}>{states.head}</Head>
          <States list={states.list} names={states.names} />
        </div></section>

        <section className="f-wrap b-sec" aria-labelledby="world">
          <Head id="world" kicker="Abroad, metals and money" text={<>{say(world.eu.v, world.eu.u)} a million Btu against {say(world.us.v, world.us.u)}.<Note n={8} /></>}>{world.head}</Head>
          <div className="b-flow"><Stock rows={world.rows} title="Energy abroad" unit name={(r) => [r.l]} /><Stock rows={world.metals} title="Metals" unit name={(r) => [r.l]} /><Stock rows={world.rates} title="What borrowing costs" unit week name={(r) => [r.l.replace("US Treasury yield, ", "Treasury, ")]} /><Stock rows={world.carbon} title="Carbon in California" unit name={(r) => [r.l.replace("California ", "").replace(/^./, (c) => c.toUpperCase()), r.a.split(",")[0]]} /></div>
        </section>
        <p className="f-wrap f-src b-held">The prices of {WORD[grids.length]} grids, {and(grids)}, are left off until their publishers&rsquo; permission is recorded.<Note n={2} /></p>
      </Desk>
    </Sheet>
  );
}
