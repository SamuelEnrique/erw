// Chain 1001 (session 43500): The Grid, a section page of the paper: who makes power, who uses it and who sends it to whom, hour by hour, for every region and for one
// at a time. Design only: it lands only if Samuel picks it. The figures and findings come from facts.ts; the shared hour and region live in Grid.tsx.
import type { Metadata } from "next";
import { Grid } from "./Grid";
import { Note, Sheet } from "./Sheet";
import { big, borders, clean, day, dayYear, hours, lead, links, list, map, n0, n1, records, regions, the, us, usDemand, week } from "./facts";
import { exchanges, span } from "../front/facts";
import "./grid.css";

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "The grid | Energy Research Warehouse" }, robots: { index: false, follow: false } };
const WORD = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen"], Cap = (s: string) => s[0].toUpperCase() + s.slice(1);
const and = (a: string[]) => (a.length < 2 ? a.join("") : `${a.slice(0, -1).join(", ")} and ${a.at(-1)}`);

export default function Page() {
  const { from, to, back, takers, most, all } = lead, many = from.name.endsWith("s"), peak = usDemand.indexOf(Math.max(...usDemand));
  const large = exchanges[0], ids = (x: { id: string }) => x.id.split("-") as [string, string], M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], upto = M[Number(borders.to.slice(5, 7)) - 1];
  const cNow = borders.canada[borders.canada.length - 1], cWas = borders.canada[borders.canada.length - 2], tall = Math.max(...borders.rows.flatMap((r) => r.v.map((v) => Math.abs(v ?? 0))));
  const grew = [...records.set].filter((r) => r.growth).sort((a, b) => b.growth! - a.growth!)[0];
  return (
    <Sheet at="/grid" title="The Grid" line={<>Who makes the country&rsquo;s power, who uses it and who sends it to whom, hour by hour</>}
      notes={[
        <>Each hour&rsquo;s power as the grid operators report it to EIA, the federal energy agency, on Form EIA&#8209;930, {span(week.from, week.to)} {week.to.slice(0, 4)}, midnight to midnight, Eastern time. What a region sends or takes adds up the ties between pairs of operators, each tie from one side&rsquo;s report. EIA counts power made, power used and power sent separately, so the three do not always balance: the Northwest&rsquo;s sending includes plants that EIA leaves out of the power made there.</>,
        <>A region&rsquo;s use is the sum of its operators&rsquo; reports, and is missing when one of them is.{list.filter((r) => r.missing > 0).length > 0 && <> This week that left out {and(list.filter((r) => r.missing > 0).map((r) => `${n0(r.missing)} hours of ${the(r.name)}`))}; averages are over the hours held.</>} The Lower 48 is EIA&rsquo;s own total.</>,
        <>Shares are of the six named sources. &ldquo;Everything else&rdquo; is oil, geothermal, waste and what operators put under other. Storage is below zero while it fills. California&rsquo;s main grid puts its batteries under other, which is why that band falls below zero there at midday; New York and the Mid&#8209;Atlantic do not list storage. Panels on rooftops are not counted.</>,
        <>A record is the highest hour of use since July 2018, when EIA&rsquo;s hourly count begins, to {dayYear(records.to)}. Days are local.</>,
        <>Nuclear, wind, water and sun as a share of the six named sources, 2019 against {clean.year}, over the months held in both.{clean.short.length > 0 && <> Fewer than eleven months are held for {and(clean.short.map((r) => `${the(r.name)} (${r.months})`))}.</>}</>,
        <>Each year&rsquo;s average flow, {borders.years[0]} to {upto} {records.year}. Where both sides report, the mean of the two.</>,
      ]}
      tables={<p>Hours: <code>eia930_region_fuel_hourly</code>, <code>eia930_ba_demand_hourly</code>, <code>eia930_all_interchange</code>, <code>eia930_all_demand</code>, <code>eia930_all_generation</code>. Years and records: the same, with <code>interchange_pair_monthly</code>. Outlines: <code>ba_boundaries</code>. The regions are the thirteen of EIA&rsquo;s hourly grid monitor.</p>}>
      <div id="lead" className="f-wrap g-head">
        <div><p className="f-kicker">{span(week.from, week.to)}</p><h2 className="f-head">{big(the(from.name))} {many ? "send" : "sent"} away {n0((100 * from.net) / from.made)}% of the power {many ? "they" : "it"} made</h2></div>
        <p className="f-deck">{many ? "They" : "It"} made {n1(from.made)} gigawatts on average, sent {n1(to.gw)} to {the(to.name)}{back ? <> and took {n1(-back.gw)} from {the(back.name)}</> : null}. {Cap(WORD[takers.length])} of the thirteen regions took in more power than they sent.<Note n={1} /> {big(the(most.name))} made the most, {n0((100 * most.made) / all)}% of the country&rsquo;s.</p>
      </div>
      <Grid regions={list} places={regions} us={us} hours={hours} demand={usDemand} links={links} map={{ outline: map.outline, states: map.states }} story={from.id} largest={ids(large)} start={peak} title={`Power between regions, ${span(week.from, week.to)}`} listed={exchanges.slice(0, 8).map((x) => x.id)} span={span(week.from, week.to)} newest={records.year} />

      <div className="f-wrap f-two g-two">
        <section aria-labelledby="rec">
          <p className="f-kicker">Records</p>
          <h2 id="rec" className="f-head2">{Cap(WORD[records.set.length])} of thirteen regions set a record for power use in {records.year}</h2>
          <p className="f-text">Each had its highest hour since the count began in 2018.<Note n={4} />{grew && <> {big(the(grew.name))} {grew.name.endsWith("s") ? "use" : "uses"} {n0(grew.growth!)}% more power on average than in 2019.</>}</p>
          <figure className="g-rec"><figcaption>Each year&rsquo;s highest hour, as a share of the region&rsquo;s record</figcaption>
            <ol>{records.rows.map((r) => <li key={r.id}><span>{r.name}</span><i>{r.dots.map((d) => <u key={d.y} className={d.y === records.year ? "d-now" : undefined} style={{ left: `${Math.max(0, (d.pct - 75) * 4)}%` }} title={`${d.y}: ${n1(d.v)} GW, ${day(d.d)}`} />)}</i><b>{n1(r.top[0])}</b><small>{dayYear(r.top[1])}</small></li>)}</ol>
            <p className="g-axis" aria-hidden="true"><span>75%</span><span>the record</span></p>
            <p className="g-legend"><i className="d-now" />{records.year}<i />{records.years[0]} to {Number(records.year) - 1}</p></figure>
        </section>
        <section aria-labelledby="cln">
          <p className="f-kicker">Without burning fuel</p>
          <h2 id="cln" className="f-head2">{big(the(clean.up.name))} went from {n0(clean.up.then)}% to {n0(clean.up.now)}%, {the(clean.down.name)} from {n0(clean.down.then)}% to {n0(clean.down.now)}%</h2>
          <p className="f-text">The part of each region&rsquo;s power that came from nuclear plants, wind, water and the sun, in 2019 and in {clean.year}.<Note n={5} /></p>
          <figure className="g-cln"><figcaption>Share of power made without burning fuel, percent</figcaption>
            <ol>{clean.rows.map((r) => <li key={r.id}><span>{r.name}</span><i><s style={{ left: `${Math.min(r.then, r.now)}%`, width: `${Math.abs(r.now - r.then)}%` }} /><u style={{ left: `${r.then}%` }} /><u className="d-now" style={{ left: `${r.now}%` }} /></i><b>{n0(r.now)}<small>{n0(r.then)}</small></b></li>)}</ol>
            <p className="g-legend"><i className="d-now" />{clean.year}<i />2019</p></figure>
        </section>
      </div>

      <section className="f-wrap g-bord" aria-labelledby="brd">
        <header className="f-sec"><h2 id="brd">Who sends it to whom</h2><p><b className="b-news">{cNow > cWas * 1.5 ? <>Canada is sending the Lower 48 {n1(cNow)} gigawatts this year, up from {n1(cWas)} in {Number(records.year) - 1}</> : <>Canada sends the Lower 48 {n1(cNow)} gigawatts, against {n1(cWas)} in {Number(records.year) - 1}</>}</b>Every border between regions, {borders.years[0]} to {borders.years[borders.years.length - 1]}: the year&rsquo;s average flow, in gigawatts, on one scale. A bar below the line ran the other way.<Note n={6} /></p></header>
        <ol>{borders.rows.map((r) => <li key={r.id} className={r.abroad ? "b-out" : undefined}><h3>{r.from} <span>to</span> {r.to}</h3><b>{r.now < 0.05 ? "under 0.1" : n1(r.now)}</b><i aria-hidden="true">{r.v.map((v, i) => <i key={i} className={v !== null && v < 0 ? "b-under" : undefined} style={{ height: v === null ? 0 : `${Math.max(1, (52 * Math.abs(v)) / tall)}px` }} />)}</i></li>)}</ol>
        <p className="g-few">Never as much as half a gigawatt in any year: {borders.small.map((r) => `${r.from} to ${r.to}, ${r.now < 0.05 ? "under 0.1" : n1(r.now)}`).join("; ")}.</p>
      </section>
    </Sheet>
  );
}
