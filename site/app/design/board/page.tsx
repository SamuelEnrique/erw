// Chain 1001 (session 43700): the price board, a section page of the paper: every price the live board holds and may show, each with its history, its date and its source.
// Design only: it lands only if Samuel picks it. The figures and findings come from facts.ts; opening a price and finding one live in Desk.tsx.
import type { Metadata } from "next";
import type { ReactNode } from "react";
import { Note, Sheet } from "../grid/Sheet";
import { Desk, Find } from "./Desk";
import { Plot, type Line } from "./Plot";
import { States } from "./States";
import { built, count, day, gas, grids, isOld, lead, n0, oil, oldest, place, power, pump, sources, states, usual, world, type Cell } from "./facts";
import { isGap, move, say, step, unitOf, unitWords, when, type Move, type Row } from "./words";
import "./board.css";

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "Prices | Energy Research Warehouse" }, robots: { index: false, follow: false } };
const and = (a: string[]) => (a.length < 2 ? a.join("") : `${a.slice(0, -1).join(", ")} and ${a.at(-1)}`);

/** A price is a button: it opens its own history. */
const P = ({ r, bare }: { r?: Row; bare?: boolean }) => (r ? <button type="button" data-price={r.id} title={`${r.l}, ${place(r)}: ${day(r)}`}>{bare ? say(r.v, unitOf(r)).replace("$", "") : say(r.v, unitOf(r))}</button> : null);
const M = ({ m, u }: { m?: Move; u: string }) => { const s = move(m, u); return <span className={s.startsWith("\u2212") ? "is-down" : undefined}>{s}</span>; };
/** The line of a price: broken where a stretch of days is not held, not ruled across it. */
function Trace({ r }: { r?: Row }) {
  if (!r?.sp) return null;
  const [, d, v] = r.sp, lo = Math.min(...v), hi = Math.max(...v), w = d[d.length - 1] - d[0] || 1, y = (x: number) => (hi === lo ? 12 : 22 - (20 * (x - lo)) / (hi - lo)), gaps = d.slice(1).map((x, i) => x - d[i]).sort((a, b) => a - b), far = 4.5 * (gaps[gaps.length >> 1] ?? 1);
  return <span className="b-trace"><svg viewBox="0 0 100 24" preserveAspectRatio="none" aria-hidden="true"><path d={v.map((x, i) => `${i && d[i] - d[i - 1] <= far ? "L" : "M"}${((100 * (d[i] - d[0])) / w).toFixed(1)},${y(x).toFixed(1)}`).join("")} /></svg><i style={{ top: `${(100 * y(v[v.length - 1])) / 24}%` }} /></span>;
}
/** A price's change: percent, or dollars where the price is itself a difference. */
const Ch = ({ r, m }: { r: Row; m?: Move }) => { if (!isGap(r)) return <M m={m} u={r.u} />; const s = step(m, unitOf(r)); return <span className={s.startsWith("\u2212") ? "is-down" : undefined}>{s}</span>; };
/** What stretch of time a table's small lines cover: the same for nearly every row. */
const spans = (rows: Row[]) => { const d = rows.filter((r) => r.sp).map((r) => r.sp![1].at(-1)! - r.sp![1][0]).sort((a, b) => a - b), m = d[d.length >> 1]; return !m ? "" : m < 200 ? `${Math.round(m / 30.4)} months` : m < 500 ? "A year" : `${Math.round(m / 365)} years`; };
/** A list of prices as the stock page sets one: the name, the line, the price, what it did, and its date where that is not the table's. */
function Stock({ rows, title, name, week = false, groups }: { rows: Row[]; title: ReactNode; name?: (r: Row) => [string, string?]; week?: boolean; groups?: [string, (r: Row) => boolean][] }) {
  const t = usual(rows), one = rows.find((r) => r.t === t)!, tally = rows.map(unitOf), u = [...tally].sort((a, b) => tally.filter((x) => x === b).length - tally.filter((x) => x === a).length)[0], other = (r: Row) => unitOf(r) !== u;
  return (
    <table className={`b-stock${week ? "" : " b-noweek"}`}>
      <caption><b>{title}</b><span>{`${u === "cents" ? "Cents " : /^USD/.test(u) ? "Dollars " : u === "percent" ? "Percent " : ""}${unitWords(u)}, `.replace(/^b/, "B")}{day(one)}{one.f === "M" && u.startsWith("USD") && " average"}</span></caption>
      <thead><tr><th scope="col"><span className="sr-only">Price of</span></th><th scope="col" className="c-line">{spans(rows)}</th><th scope="col">{u === "Bcf" || u === "MMcf" ? "Amount" : rows.every(isGap) ? "Gap" : "Price"}</th>{week && <th scope="col">Week</th>}<th scope="col">Year</th></tr></thead>
      {(groups ?? [["", () => true] as [string, (r: Row) => boolean]]).map(([g, ok]) => <tbody key={g}>{g && <tr className="h-in"><th scope="rowgroup" colSpan={5}>{g}</th></tr>}{rows.filter(ok).map((r) => { const [a, b] = name ? name(r) : [r.l, place(r)]; return <tr key={r.id}>
        <th scope="row">{a.replace(/'/g, "\u2019")}{(b || other(r) || r.t !== t) && <small>{[b, other(r) ? unitWords(unitOf(r)) : ""].filter(Boolean).join(", ").replace(/'/g, "\u2019")}{r.t !== t && <>{(b || other(r)) && ", "}<time className={isOld(r) ? "is-old" : undefined}>{day(r)}{isOld(r) && ", old"}</time></>}</small>}</th>
        <td className="c-line"><Trace r={r} /></td><td><P r={r} /></td>{week && <td>{unitOf(r) === "Bcf" ? step(r.w, "Bcf") : <Ch r={r} m={r.w} />}</td>}<td><Ch r={r} m={r.y} /></td></tr>; })}</tbody>)}
    </table>
  );
}
const Head = ({ id, kicker, children, text, fig, f }: { id: string; kicker: string; children: ReactNode; text?: ReactNode; fig?: { title: ReactNode; lines: Line[]; label: string; pins?: [number, number, string][] }; f?: string }) => <header className={fig ? "b-head has-fig" : "b-head"}><div><p className="f-kicker">{kicker}</p><h2 id={id} className="f-head2">{children}</h2>{text && <p className="f-text">{text}</p>}</div>
  {fig && <figure className="b-fig"><figcaption>{fig.title}</figcaption><Plot lines={fig.lines} pins={fig.pins} f={f} ends label={`${fig.label}: use the arrow keys to read a day`} /></figure>}</header>;

/** A price on a day of its own: the button opens its history at that day. */
const C = ({ c }: { c?: Cell }) => (c ? <button type="button" data-price={c.r.id} data-on={c.t} title={`${c.r.l}, ${place(c.r)}: ${when(c.t, c.r.f, built)}`}>{say(c.v, unitOf(c.r))}</button> : null);
type Hub = (typeof power.zones)[number];
const ahead = power.hubs.flatMap((g) => g.hubs.filter((x) => x.newer).map((x) => ({ x, where: g.where })));
const HubHead = ({ what, d }: { what: string; d: string }) => <thead><tr className="h-two"><td colSpan={2} /><th scope="colgroup" colSpan={3}>The newest day</th><th scope="colgroup" colSpan={3} className="c-real">The last day that has run</th></tr><tr><th scope="col">{what}</th><th scope="col" className="c-line">Since September</th><th scope="col">Day-ahead<small>{when(d, "D", built, true)}</small></th><th scope="col" className="c-mean">Past 7 days</th><th scope="col" className="c-year">Same days, {Number(d.slice(0, 4)) - 1}</th><th scope="col" className="c-real c-then">Day-ahead</th><th scope="col">Real time</th><th scope="col" className="c-gap">Difference</th></tr></thead>;
const HubRows = ({ rows }: { rows: Hub[] }) => rows.map((x) => <tr key={x.key} data-same={x.then.rt ? "" : undefined}><th scope="row">{x.name}</th><td className="c-line"><Trace r={x.da} /></td>
    <td className="c-main"><C c={{ r: x.da, v: x.ahead.v, t: x.day }} /></td><td className="c-mean">{x.ahead.w !== null && say(x.ahead.w, "USD/MWh")}</td><td className="c-year">{x.ahead.y !== null && say(x.ahead.y, "USD/MWh")}</td><td className="c-real c-then"><C c={x.then.da} /></td><td><C c={x.then.rt} /></td><td className="c-gap"><C c={x.then.gap} /></td></tr>);
const Earn = ({ groups }: { groups: { where: string; hubs: Hub[] }[] }) => <table className="b-grid b-earn"><caption><b>A battery&rsquo;s spread and a gas plant&rsquo;s margin</b><span>Dollars a megawatt-hour, before losses and running costs<Note n={3} /></span></caption><thead><tr><th scope="col"><span className="sr-only">Hub</span></th><th scope="col">Battery, day&#8209;ahead</th><th scope="col">Battery, real time</th><th scope="col">Gas plant, day&#8209;ahead</th></tr></thead>
    {groups.map((g) => <tbody key={g.where}><tr className="h-in"><th scope="rowgroup">{g.where}</th><td>{when(g.hubs[0].day, "D", built, true)}</td><td>{g.hubs[0].real && when(g.hubs[0].real, "D", built, true)}</td><td>{when(g.hubs[0].day, "D", built, true)}</td></tr>{g.hubs.map((x) => <tr key={x.key}><th scope="row">{x.name}</th><td><C c={x.ahead.battery} /></td><td><C c={x.then.battery} /></td><td><C c={x.ahead.gas} /></td></tr>)}</tbody>)}</table>;
const Real = ({ days, short }: { days: string[]; short?: boolean }) => { const d = [...new Set(days.filter(Boolean))]; return <>{d.map((x) => when(x, "D", built, short)).join(" and ")}</>; };

export default function Page() {
  const auction = world.carbon.find((x) => x.id === "cca-auction"), carbon = auction && 7 * 0.05306 * auction.v;   // seven million Btu of gas, EPA's 53.06 kg of carbon dioxide each
  const { ranked, pct, far, oil: brent, gas: hh, oilHigh, was, gasWas, head, pair, band } = lead;
  return (
    <Sheet at="/board" title="Prices" line={<>{count.toLocaleString("en-US")} prices, spreads and volumes, each with its history, its date and its source</>}
      notes={[
        <>Spot prices of oil, fuels and gas are EIA&rsquo;s daily series, which come out some days late: the newest here is {day(brent.r)}. A change is counted from the last price held a week, a month or a year before. The board was read on {when(built.slice(0, 10), "D", "0000")}.</>,
        <>A hub&rsquo;s price is the mean of its day&rsquo;s hours, local time. Day-ahead is the price set the day before; real time is what the hour then cost. Of the seven grids that run markets this page shows three, and its dearest and cheapest are of those three: the prices of {and(grids)} are not shown, because their publishers&rsquo; terms ask for a permission that is not yet recorded.</>,
        <>Battery (TB4): the mean of the day&rsquo;s four dearest hours less the mean of its four cheapest, before losses; times four it is the dollars a megawatt of battery could earn in the day. Gas plant margin (the spark spread): the hub&rsquo;s day-ahead price less the cost of the gas a plant burns for it, at Henry Hub&rsquo;s price and seven million Btu a megawatt-hour. Coal plant margin (the dark spread) is the same for coal, by the month. Gas costs more or less than that at each hub, in California above all, so the margin is an indication, and in California a plant pays for its carbon besides{auction && carbon && `: at ${say(auction.v, auction.u)} a metric ton, the ${day(auction)} auction, and EPA\u2019s 53.06 kilograms of carbon dioxide a million Btu, about $${n0(carbon)} a megawatt-hour, not taken off here`}. California burns almost no coal; its coal figure is only the same sum.</>,
        <>On-peak is the sixteen hours to 10 pm, Monday to Friday (to Saturday in California), holidays apart; a day with no on-peak hours has no on-peak price. Texas is ERCOT&rsquo;s hub average, Southern California is SP15, the northern Plains are SPP&rsquo;s North hub. Reserves: California&rsquo;s price is that of its system with its interties; a price inside it is added in the few hours it is not zero.</>,
        <>A crack spread is what a refiner&rsquo;s products fetch less what its crude costs, a barrel. Three-two-one: three barrels of crude into two of gasoline and one of diesel.</>,
        <>Henry Hub is the one American gas price here; prices at regional hubs are not on this page. Storage is EIA&rsquo;s weekly count of working gas. Prices and volumes of liquefied gas are EIA&rsquo;s, by the terminal it left from, monthly.</>,
        <>EIA&rsquo;s weekly survey of filling stations, taxes included, for the regions, nine states and ten cities it covers.</>,
        <>Electricity: EIA-861M, what customers paid on average, taxes and fixed charges included. Gas: EIA&rsquo;s Natural Gas Monthly. Fuel at power plants: EIA-923. Heating: EIA&rsquo;s weekly survey, taken from October to March, so a summer has no price{(() => { const h = states.list.find((x) => x.key === "propane-homes"); return h?.old ? `; the weeks since ${h.t} are not loaded here yet` : ""; })()}. {oldest} of the page&rsquo;s {count.toLocaleString("en-US")} prices are old for their kind, and print their date.</>,
        <>World prices: the World Bank&rsquo;s Pink Sheet and the IMF&rsquo;s commodity prices, monthly averages; Japan&rsquo;s is what its imports cost, contracts included, not a spot price. The board holds no futures. Yields: Federal Reserve, release H.15; their changes are in percentage points. Carbon: California Air Resources Board.</>,
      ]}
      tables={<p>The board&rsquo;s own file, built from the warehouse&rsquo;s tables every day. Its sources, each with its table: {sources.join("; ")}.</p>}>
      <Desk>
        <div className="f-wrap b-bar"><nav aria-label="On this page"><ul>{[["Power", "power"], ["Oil", "oil"], ["Gas", "gas"], ["Pump", "pump"], ["States", "states"], ["World", "world", ", metals, money"]].map(([w, h, more]) => <li key={h}><a href={`#${h}`}>{w}{more && <span>{more}</span>}</a></li>)}</ul></nav><Find count={count} /></div>
        <div id="lead" className="f-wrap b-lead">
          <section aria-labelledby="b-l">
            <p className="f-kicker">The week to {day(brent.r)}</p>
            <h2 id="b-l" className="f-head">{head}</h2>
            <p className="f-deck">Brent, the world&rsquo;s benchmark, went from {say(was, brent.r.u)} a barrel to {say(brent.r.v, brent.r.u)}. {lead.low && <>The last day it cost less was {when(lead.low[0], "D", built)}, at {say(lead.low[1], brent.r.u)}. </>}It stands {n0(100 * (1 - brent.r.v / oilHigh[1]))}% below its high of the year, {say(oilHigh[1], brent.r.u)} on {when(oilHigh[0], "D", built)}.{gasWas !== undefined && <> Gas at Henry Hub went from {say(gasWas, hh.r.u)} a million Btu to {say(hh.r.v, hh.r.u)}{lead.cheaper && <>; it was lower on {when(lead.cheaper[0], "D", built)}, {say(lead.cheaper[1], hh.r.u)}</>}.</>}<Note n={1} /></p>
            <div className="b-pair">{pair.map((x, i) => <figure key={x.line.name} className="b-fig"><figcaption>{i ? "Natural gas at Henry Hub" : "Brent crude"}<span>{i ? "Dollars a million Btu" : "Dollars a barrel"}{x.low}</span></figcaption><Plot lines={[x.line]} ends band={band} pins={[x.pin]} marks={[x.line.pts[0][0], band[0], band[1]]} label={`${x.line.name}, dollars: use the arrow keys to read a day`} /></figure>)}</div>
            <p className="f-src">The week is shaded. Neither scale starts at zero.</p>
          </section>
          <section className="b-week" aria-labelledby="b-w">
            <h2 id="b-w">The week&rsquo;s moves</h2><p className="f-src">Spot prices, one place for each fuel, {day(brent.r)} against a week before</p>
            <ol><li className="b-cols" aria-hidden="true"><span /><b>Price</b><i /><b>Week</b><b>Year</b></li>{ranked.map((q) => <li key={q.r.id}><span>{q.name}<small>{q.at}, {unitWords(q.r.u)}</small></span><P r={q.r} /><i aria-hidden="true"><i className={pct(q) < 0 ? "is-fall" : undefined} style={{ width: `${(50 * Math.abs(pct(q))) / far}%` }} /></i><b><M m={q.r.w} u="" /></b><b><M m={q.r.y} u="" /></b></li>)}</ol>
            {lead.most && <p className="b-most">The largest among all the daily oil, fuel and gas prices: {lead.most.l.split(",")[0].toLowerCase()} in {place(lead.most).replace(/, spot$/, "")}, <M m={lead.most.w} u="" /> to <P r={lead.most} />.</p>}
            <p className="f-src">Any price here opens its history, date and source. Each small line has a scale of its own. {oldest} of the {count.toLocaleString("en-US")} are marked old: no newer figure is held.</p>
          </section>
        </div>

        <section className="f-wrap b-sec" aria-labelledby="power">
          <Head id="power" kicker="Power" text={<>Day-ahead for {when(power.t, "D", built)}: {say(power.dear.v, "USD/MWh")} against {say(power.cheap.v, "USD/MWh")} a megawatt-hour, {power.ratio} as much. Over the past seven days it was {say(power.dear.w!, "USD/MWh")} against {say(power.cheap.w!, "USD/MWh")}.<Note n={2} /></>} fig={{ title: "Day-ahead price, dollars a megawatt-hour, each day", lines: power.lines, label: "The dearest and the cheapest place" }}>Of three grids, power cost most in {power.dear.name} and least {/Plains/.test(power.cheap.name) ? "on" : "in"} {power.cheap.name}</Head>
          <table className="b-hubs"><caption className="sr-only">Power prices by hub, dollars a megawatt-hour</caption><HubHead what="Hub" d={power.t} />
            {power.hubs.map((g) => <tbody key={g.grid}>{[false, true].map((phone) => <tr key={String(phone)} className={`h-grid ${phone ? "h-phone" : "h-desk"}`}><th colSpan={phone ? 3 : 5} scope="colgroup">{g.where}<span>{g.grid}</span></th><td colSpan={phone ? 1 : 3}><Real days={g.hubs.map((x) => x.real)} short={phone} /></td></tr>)}<HubRows rows={g.hubs} /></tbody>)}</table>
          <p className="f-src">Dollars a megawatt-hour. Past 7 days: the mean of the seven days to {when(power.t, "D", built)}; then the same weekdays a year before. The day each grid last ran is on its own line.{ahead.length > 0 && <> For {when(ahead[0].x.newer!.t, "D", built)} this page has only {ahead.map(({ x, where }, i) => <span key={x.key}>{i > 0 && (i === ahead.length - 1 ? " and " : ", ")}{where.replace("The ", "the ")}, {x.name.toLowerCase().replace(/\((\w+)\)/, (_, c) => `(${c.toUpperCase()})`)}, <P r={x.newer} /></span>)}.</>} {and(grids)} are not shown: their publishers&rsquo; permission is not yet recorded.<Note n={2} /></p>
          <details className="b-more"><summary>Texas&rsquo;s {power.zones.length} load zones, and its wider average</summary><table className="b-hubs"><HubHead what="Zone" d={power.zones[0].day} /><tbody><HubRows rows={power.zones} /></tbody></table><table className="b-hubs"><HubHead what="All of ERCOT&rsquo;s buses" d={power.wide.day} /><tbody><HubRows rows={[power.wide]} /></tbody></table><Earn groups={[{ where: `Load zones, ${when(power.zones[0].day, "D", built)}`, hubs: power.zones }, { where: `All buses, ${when(power.wide.day, "D", built)}`, hubs: [power.wide] }]} /></details>
          <div className="b-two b-paid"><div><Earn groups={power.hubs} /><p className="f-src">Battery: a day&rsquo;s four dearest hours, on average, less its four cheapest. Gas plant: what is left after buying gas at Henry Hub, {say(hh.r.v, hh.r.u)} on {day(hh.r)}{carbon && <>; a plant in California also pays about ${n0(carbon)} for its carbon, not taken off here</>}. Henry Hub is in Louisiana: gas costs more or less than that at each hub, so read the margin as a comparison, not as a plant&rsquo;s profit.</p></div>
            <div><table className="b-grid"><caption><b>On and off the peak</b><span>Dollars a megawatt-hour, at three hubs<Note n={4} /></span></caption><thead><tr><th scope="col"><span className="sr-only">Measure</span></th>{power.near.map(([k, w]) => <th key={k} scope="col">{w}</th>)}</tr></thead>
              {power.close.map((g) => <tbody key={g.title}><tr className="h-in"><th scope="rowgroup" colSpan={g.days ? 1 : 4}>{g.title}</th>{g.days?.map((t, i) => <td key={i}>{when(t, g.monthly ? "M" : "D", built, true)}</td>)}</tr>{g.rows.map((x) => <tr key={x.name}><th scope="row">{x.name}</th>{x.cells.map((c, k) => <td key={k}>{g.monthly && k === 1 ? <small className="t-none">little coal</small> : <C c={c} />}</td>)}</tr>)}</tbody>)}</table><p className="f-src">Southern California burns almost no coal; the same sum there gives <C c={power.close.find((g) => g.monthly)!.rows[0].cells[1]} />.</p></div></div>
          <div className="b-flow b-short">
            <table className="b-grid"><caption><b>From one hub to another</b><span>Dollars a megawatt-hour the first stands over the second</span></caption><thead><tr><th scope="col"><span className="sr-only">Hubs</span></th><th scope="col">Ahead<small>{when(power.t, "D", built, true)}</small></th><th scope="col">Real</th><th scope="col">Its day</th></tr></thead>
              <tbody>{power.apart.map((x) => <tr key={x.name}><th scope="row">{x.name.replace(/(CAISO|ERCOT|SPP) /g, "").replace("Hub average", "Texas").replace("North hub less South hub", "Plains, north less south").replace("Texas less North hub", "Texas less the northern Plains").replace(/ \((NP15|SP15)\)/g, "").replace(/ hub\b/g, "").replace(" less ", " over ")}</th><td><C c={x.da} /></td><td><C c={x.rt} /></td><td className="c-day">{x.rt && when(x.rt.t, "D", built, true)}</td></tr>)}</tbody></table>
              <div><table className="b-grid b-keep"><caption><b>Reserves in California</b><span>Dollars to hold a megawatt ready for an hour, day-ahead</span></caption><thead><tr><th scope="col"><span className="sr-only">Service</span></th><th scope="col">{day(power.reserves[0].systems[0].t, true)}</th></tr></thead>
              <tbody>{power.reserves[0].rows.map((x) => <tr key={x.name}><th scope="row">{x.name}</th><td><P r={x.cells[0]} /></td></tr>)}</tbody></table>
              <p className="f-src">{power.reserves[0].rows.every((x) => Math.abs(x.cells[1]!.v) < 0.005) ? "Nothing was added to any of the four inside the state\u2019s own system." : "What was added inside the state\u2019s own system is below."} Texas&rsquo;s reserves stop at {day(power.reserves[1].systems[0].t)}, the Plains&rsquo; at {day(power.reserves[1].systems[1].t)}.<Note n={4} /></p></div>
            <Stock rows={power.nodes} title="Texas plants’ prices over the hub’s" name={(r) => [r.a.split(",")[0].replace("every point", "All pricing points").replace("gas plants' points", "Gas plants").replace("solar plants' points", "Solar farms").replace("wind plants' points", "Wind farms").replace("storage points", "Batteries")]} />
            <div><table className="b-grid"><caption><b>Texas at its peaks, {power.peaks.y}</b><span>Each summer month&rsquo;s highest use (its 4CP), and the hub average then{power.peaks.stale && `; ${built.slice(0, 4)}\u2019s are not held here yet`}</span></caption><thead><tr><th scope="col"><span className="sr-only">Month</span></th><th scope="col">Megawatts</th><th scope="col">Dollars</th></tr></thead>
              <tbody>{power.peaks.rows.map((x) => <tr key={x.t}><th scope="row">{when(x.t, "M", x.t)}</th><td><C c={{ r: power.peaks.load, v: x.mw, t: x.t }} /></td><td>{x.usd !== undefined && <C c={{ r: power.peaks.price, v: x.usd, t: x.t }} />}</td></tr>)}</tbody></table>
              <p className="f-src">ERCOT&rsquo;s real-time adder for reliability: <P r={power.adder} /> on {day(power.adder)}.</p></div>
          </div>
          <details className="b-more"><summary>More on reserves: inside California, and Texas and the Plains in October</summary><table className="b-grid b-keep"><caption className="sr-only">Added inside California&rsquo;s own system</caption><thead><tr><th scope="col"><span className="sr-only">Service</span></th><th scope="col">Added inside California<small>{when(power.reserves[0].systems[0].t.t, "D", built, true)}</small></th></tr></thead>
            <tbody>{power.reserves[0].rows.map((x) => <tr key={x.name}><th scope="row">{x.name}</th><td><P r={x.cells[1]} /></td></tr>)}</tbody></table><table className="b-grid b-keep"><caption className="sr-only">Dollars to hold a megawatt ready for an hour, day-ahead</caption><thead><tr><th scope="col"><span className="sr-only">Service</span></th>{power.reserves[1].systems.map((s) => <th key={s.name} scope="col">{s.name}<small>{when(s.t.t, "D", built, true)}</small></th>)}</tr></thead>
            <tbody>{power.reserves[1].rows.map((x) => <tr key={x.name}><th scope="row">{x.name}</th>{x.cells.map((r, k) => <td key={k}><P r={r} /></td>)}</tr>)}</tbody></table></details>
        </section>

        <section className="f-wrap b-sec" aria-labelledby="oil">
          <Head id="oil" kicker="Oil" text={(() => { const c = oil.spreads.find((x) => x.id === "erw-crack-321-gulf-coast"); return c ? <>On the Gulf Coast, gasoline and diesel were worth {say(c.v, c.u)} a barrel more than the crude they are made from{c.y ? <>, {step(c.y, c.u).slice(1)} {c.y[1] < 0 ? "less" : "more"} than a year before</> : null}.<Note n={5} /></> : null; })()} fig={{ title: "Spot price of crude, dollars a barrel, the past year", lines: oil.lines, pins: oil.pins, label: "Brent and WTI" }}>{oil.head}</Head>
          <div className="b-flow">
            <Stock rows={oil.daily} title="Crude oil" week />
            <table className="b-grid"><caption><b>What refiners paid for crude</b><span>Dollars a barrel, {when(oil.month, "M", built)} average</span></caption><thead><tr><th scope="col"><span className="sr-only">Region</span></th><th scope="col">Domestic</th><th scope="col">Imported</th><th scope="col">Both</th></tr></thead>
              <tbody>{oil.refiners.map((x) => <tr key={x.name}><th scope="row">{x.name}</th>{x.cells.map((c, k) => <td key={k}><C c={c} /></td>)}</tr>)}</tbody></table>
            <Stock rows={oil.products} title="Fuels at wholesale" week groups={[["Gasoline", (r) => r.l.startsWith("Gasoline")], ["Diesel", (r) => r.l.startsWith("Diesel")], ["Other fuels", (r) => !/^(Gasoline|Diesel)/.test(r.l)]]} name={(r) => { const [what, kind] = r.l.split(", "), at = place(r).replace(/, spot$/, "").replace("U.S. ", ""); return /^(Gasoline|Diesel)/.test(r.l) ? [at, kind.replace(" No. 2", "")] : [what, at]; }} />
            <Stock rows={oil.spreads} title={<>What refining adds<Note n={5} /></>} week groups={[["On the Gulf Coast, over WTI", (r) => /WTI/.test(r.a)], ["In New York Harbor, over Brent", (r) => /Brent/.test(r.a)]]} name={(r) => [r.l.replace("3-2-1 crack spread", "Three-two-one").replace(" crack", "")]} />
          </div>
          <details className="b-more"><summary>Crude by its grade: {oil.wells.length} at the well, {oil.landed.length + oil.fob.length} imported</summary><div className="b-three"><Stock rows={oil.wells} title="First sale, at the well" name={(r) => [r.l]} /><Stock rows={oil.landed} title="Imported, landed" name={(r) => [r.l]} /><Stock rows={oil.fob} title="Imported, as loaded abroad" name={(r) => [r.l]} /></div></details>
        </section>

        <section className="f-wrap b-sec" aria-labelledby="gas">
          <Head id="gas" kicker="Natural gas" text={<>Storage held {n0(gas.us.v)} billion cubic feet on {day(gas.us)}, {n0(Math.abs(gas.us.w![1]))} {gas.us.w![1] < 0 ? "less" : "more"} than a week before and {n0(Math.abs(gas.apart))}% {gas.apart < 0 ? "less" : "more"} than a year before.{(Date.parse(built.slice(0, 10)) - Date.parse(gas.us.t)) / 86_400_000 >= 14 && <> The next week&rsquo;s count is not in yet.</>}<Note n={6} /></>} fig={{ title: "Henry Hub, dollars a million Btu, against the same days a year ago", lines: gas.price, label: "Natural gas at Henry Hub" }}>{gas.head}</Head>
          <div className="b-three">
            <div><Stock rows={[...gas.hub, ...gas.spreads]} title="Natural gas, at home and abroad" week groups={[["In Louisiana", (r) => !isGap(r)], ["How much more it costs abroad", isGap]]} name={(r) => (isGap(r) ? [r.l.replace("Natural gas, ", "").replace(" less United States", "").replace(" less ", ", over ").replace(/^./, (c) => c.toUpperCase())] : ["Henry Hub", place(r)])} />
              <figure className="b-fig b-side"><figcaption>Gas in storage, billion cubic feet</figcaption><Plot lines={gas.lines} f="W" ends label="Gas in storage and its five-year mean: use the arrow keys to read a week" /></figure></div>
            <div><Stock rows={gas.store} title="Gas in storage" week name={(r) => [place(r).replace("South Central, salt", "South Central, in salt").replace("South Central, nonsalt", "South Central, elsewhere")]} />
            <Stock rows={gas.flows} title="Across the border" name={(r) => [r.l.replace("LNG exports, United States", "Liquefied gas, all terminals").replace("Pipeline exports", "By pipe").replace("Pipeline imports", "By pipe")]} /></div>
            <table className="b-grid"><caption><b>Gas shipped as liquid</b><span>{day(gas.ports[0].sent!)}</span></caption><thead><tr><th scope="col"><span className="sr-only">Terminal</span></th><th scope="col">Billion cubic feet</th><th scope="col">Dollars a thousand</th></tr></thead>
              <tbody>{gas.ports.map((x) => <tr key={x.name}><th scope="row">{x.name}<small>{x.state}</small></th><td><P r={x.sent} /></td><td>{x.price ? <P r={x.price} /> : <small className="t-none">none given</small>}</td></tr>)}</tbody></table>
          </div>
        </section>

        <section className="f-wrap b-sec" aria-labelledby="pump">
          <Head id="pump" kicker="At the pump" text={<>The country&rsquo;s average is {say(pump.us.gas!.v, "USD/gal")} for regular and {say(pump.us.diesel!.v, "USD/gal")} for diesel, {day(pump.us.gas!)}.<Note n={7} /></>} fig={{ title: "Regular gasoline, dollars a gallon, the past year", lines: pump.lines, label: "Regular gasoline in the dearest city, the country and the cheapest city" }} f="W">{pump.head}</Head>
          <div className="b-three b-pump">{pump.groups.map((g, k) => <table key={g.title} className="b-grid b-pumps"><caption><b>{g.title}</b><span>Dollars a gallon, {day(pump.us.gas!)}</span></caption><thead><tr><th scope="col"><span className="sr-only">Place</span></th><th scope="col">Regular</th><th scope="col">Over the US</th><th scope="col">Year</th>{k === 0 && <th scope="col">Diesel</th>}</tr></thead>
            <tbody>{(k === 0 ? [pump.us, ...g.rows] : g.rows).map((x) => <tr key={x.name} className={x === pump.us ? "is-us" : undefined}><th scope="row">{x.name}</th><td><P r={x.gas} bare /></td><td>{x !== pump.us && `${x.gas!.v < pump.us.gas!.v ? "\u2212" : "+"}${Math.abs(x.gas!.v - pump.us.gas!.v).toFixed(2)}`}</td><td><M m={x.gas!.y} u="" /></td>{k === 0 && <td><P r={x.diesel} bare /></td>}</tr>)}</tbody></table>)}</div>
          <p className="f-src">All grades of gasoline together, the country: {pump.grades.map((r) => <P key={r.id} r={r} />)}. {pump.groups[1].rows.filter((x) => x.diesel).map((x) => <span key={x.name}>Diesel in {x.name}: <P r={x.diesel} />. </span>)}</p>
        </section>

        <section className="f-fog b-states" aria-labelledby="states"><div className="f-wrap">
          <States list={states.list} names={states.names}><p className="f-text">Choose a price; open a square for the state&rsquo;s own history.<Note n={8} /></p></States>
        </div></section>

        <section className="f-wrap b-sec" aria-labelledby="world">
          <Head id="world" kicker="Abroad, metals and money" text={<>{say(world.eu.v, world.eu.u)} a million Btu against {say(world.us.v, world.us.u)}{isOld(world.eu) || Date.parse(built.slice(0, 10)) - Date.parse(world.eu.t) > 75 * 86_400_000 ? <>. {day(world.eu)} is the newest month held</> : null}.<Note n={9} /></>} fig={{ title: "Natural gas, dollars a million Btu, month by month", lines: world.lines, label: "Natural gas in Europe, Japan and the United States" }} f="M">{world.head}</Head>
          <div className="b-flow">{([["Crude oil, by the month", /^USD\/bbl/], ["Natural gas, by the month", /MMBtu/], ["Coal, by the month", /^USD\/t/]] as const).map(([t, u]) => <Stock key={t} rows={world.rows.filter((r) => u.test(r.u))} title={t} name={(r) => [r.l.replace(/^(Natural gas|Coal), /, "").replace(" crude oil", "").replace("Crude oil, average", "Average of three").replace("Liquefied natural gas, Japan", "Japan, liquefied")]} />)}<table className="b-grid b-metals"><caption><b>Metals</b><span>Dollars, monthly averages</span></caption><thead><tr><th scope="col"><span className="sr-only">Metal</span></th><th scope="col">Price</th><th scope="col">For a</th><th scope="col">Month</th><th scope="col">Year</th></tr></thead>
            <tbody>{world.metals.map((x) => <tr key={x.id}><th scope="row">{x.l}</th><td><P r={x} /></td><td>{unitWords(x.u).replace(/^a\s/, "").replace("metric ton", "tonne")}</td><td>{day(x, true)}</td><td><M m={x.y} u={x.u} /></td></tr>)}</tbody></table><Stock rows={world.rates} title="What borrowing costs" week name={(r) => [r.l.replace("US Treasury yield, ", "Treasury, ")]} /><Stock rows={world.carbon} title="Carbon in California" name={(r) => [r.l.replace("California ", "").replace(/^./, (c) => c.toUpperCase()), r.a.split(",")[0]]} /></div>
        </section>
      </Desk>
    </Sheet>
  );
}
