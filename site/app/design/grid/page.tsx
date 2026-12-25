// Chain 1001 (session 43500): The Grid, a section page of the paper: who makes power, who uses it and who sends it to whom, hour by hour, for every region and for one
// at a time. Design only: it lands only if Samuel picks it. The figures and findings come from facts.ts; the shared hour and region live in Grid.tsx.
import type { Metadata } from "next";
import { Grid } from "./Grid";
import { Note, Sheet } from "./Sheet";
import { big, borders, clean, day, dayYear, hours, lead, links, list, map, n0, n1, plural, records, regions, the, us, usDemand, week } from "./facts";
import { exchanges, span } from "../front/facts";
import "./grid.css";

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "The grid | Energy Research Warehouse" }, robots: { index: false, follow: false } };
const WORD = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen"], Cap = (s: string) => s[0].toUpperCase() + s.slice(1);
const and = (a: string[]) => (a.length < 2 ? a.join("") : `${a.slice(0, -1).join(", ")} and ${a.at(-1)}`);

export default function Page() {
  const { from, over, to, back, takers, most, all } = lead, many = plural(from.id), peak = usDemand.indexOf(Math.max(...usDemand));
  const large = exchanges[0], ids = (x: { id: string }) => x.id.split("-") as [string, string], M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], upto = M[Number(borders.to.slice(5, 7)) - 1];
  const cNow = borders.canada[borders.canada.length - 1], cWas = borders.canada[borders.canada.length - 2], tall = Math.max(...borders.moved.flatMap((r) => r.v.map((v) => Math.abs(v ?? 0)))), canTop = Math.max(...borders.canada), half = Math.ceil(borders.rows.length / 2);
  const signed = (v: number | null) => (v === null ? "" : Math.abs(v) < 0.05 ? "0.0" : n1(v).replace("-", "\u2212"));
  const grew = [...records.set].filter((r) => r.growth).sort((a, b) => b.growth! - a.growth!)[0];
  return (
    <Sheet at="/grid" title="The Grid" line={<>Who makes the country&rsquo;s power, who uses it and who sends it to whom, hour by hour</>}
      notes={[
        <>Each hour&rsquo;s power as the grid operators report it to EIA, the federal energy agency, on Form EIA&#8209;930, {span(week.from, week.to)} {week.to.slice(0, 4)}, midnight to midnight, Eastern time. What a region sends or takes adds up the ties between pairs of operators, each tie from one side&rsquo;s report. EIA counts power made, power used and power sent separately, so the three do not balance.{over && <> Some of the difference is one plant: EIA rates {over.plant}, the Southwest&rsquo;s only nuclear plant, at {over.mw.toLocaleString("en-US")} megawatts in winter, and in {over.hours} of the week&rsquo;s {hours.length} hours the reports gave it more, up to {over.most.toLocaleString("en-US")}.</>}</>,
        <>A region&rsquo;s use is the sum of its operators&rsquo; reports, and is missing when one of them is.{list.filter((r) => r.missing > 0).length > 0 && <> This week that left out {and(list.filter((r) => r.missing > 0).map((r) => `${n0(r.missing)} hours of ${the(r.name)}`))}; averages are over the hours held, so the regions do not add up to the Lower 48.</>} The Lower 48 is EIA&rsquo;s own total.</>,
        <>Shares are of the six named sources. &ldquo;Everything else&rdquo; is oil, geothermal, waste and what operators put under other. Storage is below zero while it fills. California&rsquo;s main grid puts its batteries under other, which is why that band falls below zero there at midday; New York and the Mid&#8209;Atlantic do not list storage. Panels on rooftops are not counted.</>,
        <>A record is the highest hour of use since July 2018, when EIA&rsquo;s hourly count begins, to {dayYear(records.to)}. Days are local.</>,
        <>Nuclear, wind, water and sun as a share of the six named sources, 2019 against {clean.year}, over the months held in both.{over && over.years.length > 0 && <> The Southwest is compared with {from.base}: the reports for {and(over.years)} give {over.plant} {n0(over.gwh[over.years[0]] / 1000)} terawatt-hours, about twice what it can make.</>}{clean.short.length > 0 && <> Fewer than eleven months are held for {and(clean.short.map((r) => `${the(r.name)} (${r.months})`))}.</>}</>,
        <>Each year&rsquo;s average flow, {borders.years[0]} to {upto} {records.year}. Where both sides report, the mean of the two; no figure where the two are more than half apart.</>,
      ]}
      tables={<p>Hours: <code>eia930_region_fuel_hourly</code>, <code>eia930_ba_demand_hourly</code>, <code>eia930_all_interchange</code>, <code>eia930_all_demand</code>, <code>eia930_all_generation</code>. Years and records: the same, with <code>interchange_pair_monthly</code>. Outlines: <code>ba_boundaries</code>. The regions are the thirteen of EIA&rsquo;s hourly grid monitor.</p>}>
      <div id="lead" className="f-wrap g-head">
        <div><p className="f-kicker">The last whole week, {span(week.from, week.to)}</p><h2 className="f-head">{big(the(from.name))} {many ? "make" : "makes"} more power than {many ? "they use" : "it uses"}, and {the(to.name)} {to.gw >= from.net ? "takes the rest" : "takes the most of the rest"}</h2></div>
        <p className="f-deck">{many ? "They" : "It"} made {n1(from.made)} gigawatts on average and used {n1(from.use)}. {the(to.name) === to.name ? to.name : big(the(to.name))} took {n1(to.gw)}{back ? <>, and {the(back.name)} sent {n1(-back.gw)} in</> : null}. {Cap(WORD[takers.length])} of the thirteen regions took in more power than they sent.<Note n={1} /> {big(the(most.name))} made the most, {n0((100 * most.made) / all)}% of the country&rsquo;s.</p>
      </div>
      <Grid regions={list} places={regions} us={us} hours={hours} demand={usDemand} links={links} map={{ outline: map.outline, states: map.states }} story={from.id} largest={ids(large)} start={peak} title={`Power between regions, ${span(week.from, week.to)}`} listed={exchanges.slice(0, 8).map((x) => x.id)} span={span(week.from, week.to)} newest={records.year} />

      <div className="f-wrap f-two g-two">
        <section aria-labelledby="rec">
          <p className="f-kicker">Records</p>
          <h2 id="rec" className="f-head2">{Cap(WORD[records.set.length])} of thirteen regions set a record for power use in {records.year}</h2>
          <p className="f-text">Each had its highest hour since the count began in 2018.<Note n={4} />{grew && <> {big(the(grew.name))} {plural(grew.id) ? "use" : "uses"} {n0(grew.growth!)}% more power on average than in 2019.</>}</p>
          <figure className="g-rec"><figcaption>Each year&rsquo;s highest hour, as a share of the region&rsquo;s record</figcaption>
            <p className="g-cols" aria-hidden="true"><span /><span /><span>GW</span><span>Record set</span></p>
            <ol>{records.rows.map((r) => <li key={r.id}><span>{r.name}</span><i>{r.dots.map((d) => <u key={d.y} className={d.y === records.year ? "d-now" : undefined} style={{ left: `${Math.max(0, (d.pct - 75) * 4)}%` }} title={`${d.y}: ${n1(d.v)} GW, ${day(d.d)}`} />)}</i><b>{n1(r.top[0])}</b><small>{dayYear(r.top[1])}</small></li>)}</ol>
            <p className="g-axis" aria-hidden="true"><span>75%</span><span>80</span><span>85</span><span>90</span><span>95</span><span>100</span></p>
            <p className="g-legend"><i className="d-now" />{records.year}<i />{records.years[0]} to {Number(records.year) - 1}</p></figure>
        </section>
        <section aria-labelledby="cln">
          <p className="f-kicker">Without burning fuel</p>
          <h2 id="cln" className="f-head2">{big(the(clean.up.name))} went from {n0(clean.up.then)}% to {n0(clean.up.now)}%, {the(clean.down.name)} from {n0(clean.down.then)}% to {n0(clean.down.now)}%</h2>
          <p className="f-text">The part of each region&rsquo;s power that came from nuclear plants, wind, water and the sun, in 2019 and in {clean.year}.<Note n={5} /></p>
          <figure className="g-cln"><figcaption>Share of power made without burning fuel, percent</figcaption>
            <p className="g-cols" aria-hidden="true"><span /><span /><span>{clean.year}</span><span>2019</span></p>
            {[clean.full, clean.few].map((rows, k) => rows.length > 0 && <div key={k}>{k === 1 && <h3>Held for only a few months of both years</h3>}<ol>{rows.map((r) => <li key={r.id}><span>{r.name}{k === 1 && <small className="c-few">{WORD[r.months]} months</small>}{r.base !== "2019" && <small className="c-few">against {r.base}</small>}</span><i><s style={{ left: `${Math.min(r.then, r.now)}%`, width: `${Math.abs(r.now - r.then)}%` }} /><u style={{ left: `${r.then}%` }} /><u className="d-now" style={{ left: `${r.now}%` }} /></i><b>{n0(r.now)}</b><small>{n0(r.then)}</small></li>)}</ol></div>)}
            <p className="g-axis" aria-hidden="true"><span>0%</span><span>25</span><span>50</span><span>75</span><span>100</span></p>
            <p className="g-legend"><i className="d-now" />{clean.year}<i />2019</p></figure>
        </section>
      </div>

      <section className="f-wrap g-bord" aria-labelledby="brd">
        <header className="f-sec"><h2 id="brd">Year by year, who sends it to whom</h2><p>Each year&rsquo;s average flow, {borders.years[0]} to {upto} {records.year}, in gigawatts.<Note n={6} /></p></header>
        <div className="b-top">
          <figure className="b-can"><h3 className="f-head2">{cNow > cWas * 1.5 ? <>Canada sent {n1(cNow)} gigawatts this year, up from {n1(cWas)} in {Number(records.year) - 1}</> : <>Canada sent {n1(cNow)} gigawatts this year, against {n1(cWas)} in {Number(records.year) - 1}</>}</h3>
            <figcaption>From Canada to the Lower 48, all borders, less what went back</figcaption>
            <ol>{borders.canada.map((v, i) => <li key={borders.years[i]} className={i === borders.canada.length - 1 ? "h-now" : undefined}><b>{n1(v)}</b><i style={{ height: `${(150 * Math.max(0, v)) / canTop}px` }} /><span>{borders.years[i]}</span></li>)}</ol></figure>
          <div className="b-six"><h3>The six borders inside the country that moved most since {borders.years[0]}</h3>
            <ol>{borders.moved.map((r) => <li key={r.id}><h4>{r.from} <span>to</span> {r.to}</h4>
              <i aria-hidden="true">{r.v.map((v, i) => <i key={i} className={v !== null && v < 0 ? "b-under" : undefined} style={{ height: v === null ? 0 : `${Math.max(1, (64 * Math.abs(v)) / tall)}px` }} />)}</i>
              <p><span>{borders.years[0]}<b>{signed(r.v[0])}</b></span><span><b>{signed(r.v[r.v.length - 1])}</b>{records.year}</span></p></li>)}</ol></div>
        </div>
        <div className="b-all">{[borders.rows.slice(0, half), borders.rows.slice(half)].map((rows, k) => <table key={k}>{k === 0 ? <caption>Every border. A minus: it ran the other way. &dagger;: the two sides&rsquo; reports disagree</caption> : <caption aria-hidden="true">&nbsp;</caption>}
          <thead><tr><th scope="col">From, to</th>{borders.years.map((y) => <th scope="col" key={y}>{y}</th>)}</tr></thead>
          <tbody>{rows.map((r) => <tr key={r.id}><th scope="row">{r.from} to {r.to}</th>{r.v.map((v, i) => <td key={i}>{r.odd[i] ? <span title="The two sides&rsquo; reports disagree">&dagger;</span> : signed(v)}</td>)}</tr>)}</tbody></table>)}</div>
      </section>
    </Sheet>
  );
}
