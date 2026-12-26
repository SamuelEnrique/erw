// Chain 1001 (session 43500): The Grid, a section page of the paper: who makes power, who uses it and who sends it to whom, hour by hour, for every region and for one
// at a time. Design only: it lands only if Samuel picks it. The figures and findings come from facts.ts; the shared hour and region live in Grid.tsx.
import type { Metadata } from "next";
import { Grid } from "./Grid";
import { Note, Sheet } from "./Sheet";
import { big, borders, clean, day, dayYear, hours, lead, links, list, map, n0, n1, nameOf, plural, whole, why, records, regions, gaps, whose, the, usDemand, week } from "./facts";
import { exchanges, span } from "../front/facts";
import "./grid.css";

export const revalidate = 900;
export const metadata: Metadata = { title: { absolute: "The grid | Energy Research Warehouse" }, robots: { index: false, follow: false } };
const WORD = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen"], Cap = (s: string) => s[0].toUpperCase() + s.slice(1);
const and = (a: string[]) => (a.length < 2 ? a.join("") : `${a.slice(0, -1).join(", ")} and ${a.at(-1)}`);

export default function Page() {
  const { second, first, from, over, usual, ago, own, sides, year, shareNow, shareCap, to } = lead, peak = usDemand.indexOf(Math.max(...usDemand));
  const large = exchanges[0], ids = (x: { id: string }) => x.id.split("-") as [string, string], M = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], upto = M[Number(borders.to.slice(5, 7)) - 1];
  const cNow = borders.canada[borders.canada.length - 1], cWas = borders.canada[borders.canada.length - 2], tall = Math.max(...borders.moved.flatMap((r) => r.v.map((v) => Math.abs(v ?? 0)))), canTop = Math.max(...borders.canada), half = Math.ceil(borders.large.length / 2);
  const peak6 = (v: (number | null)[]) => v.reduce<number>((a, x, i) => (Math.abs(x ?? 0) > Math.abs(v[a] ?? 0) ? i : a), 0);
  const signed = (v: number | null) => (v === null ? "" : Math.abs(v) < 0.05 ? "0.0" : n1(v).replace("-", "\u2212"));
  const grew = [...records.set].filter((r) => r.growth).sort((a, b) => b.growth! - a.growth!)[0];
  return (
    <Sheet at="/grid" title="The Grid" line={<>Who makes the country&rsquo;s power, who uses it and who sends it to whom, hour by hour</>}
      notes={[
        <>Each hour&rsquo;s power as the grid operators report it to EIA, the federal energy agency, on Form EIA&#8209;930, {span(week.from, week.to)} {week.to.slice(0, 4)}, midnight to midnight, Eastern time. What a region sends or takes adds up the ties between pairs of operators, each tie from one side&rsquo;s report. EIA counts power made, power used and power sent separately, so the three do not balance{gaps.length > 0 && <>; the largest gaps this week were {and(gaps.slice(0, 3).map((g) => `${the(g.name)}\u2019s, ${n1(Math.abs(g.gw))} gigawatts ${g.gw < 0 ? "short" : "over"}`))}</>}.{list.filter((x) => x.twice).map((x) => <span key={x.id}> {big(whose(x.id))} is its batteries&rsquo;: in the {x.twice!.idle} hours they were not charging, its reports miss by {n1(Math.abs(x.twice!.idleGap))} gigawatts on average; in the {x.twice!.busy} hours they took more than two gigawatts, by {n1(Math.abs(x.twice!.busyGap))}, and they were taking {n1(x.twice!.busyCharge)}. Charging is taken off what was made, and seems to be in what was used as well. The same holds in the days before and after this week. Texas&rsquo;s reports do not do this. Growth without charging takes off each year&rsquo;s charging, read from the average day of each month.</span>)}{list.filter((x) => !x.twice && Math.abs(x.made - x.use - x.net) > 0.04 * x.use).map((x) => <span key={x.id}> {big(the(x.name))} {plural(x.id) ? "miss" : "misses"} by {n0((100 * Math.abs(x.made - x.use - x.net)) / x.use)}% of {plural(x.id) ? "their" : "its"} use, so read {plural(x.id) ? "their" : "its"} change on last year with care.</span>)}</>,
        <>Two operators report each border. The years of one week are compared by {the(to.name)}&rsquo;s own reports, in Eastern days.{sides.length === 2 && <> This week the two sides of that border agree within {n1(Math.abs(sides[0] - sides[1]))}.</>}{ago.length === 2 && Math.abs(ago[0] - ago[1]) > 0.3 && <> For the same week of {Number(records.year) - 1} {the(from.name)}&rsquo;s came to {n1(Math.min(...ago))}.</>}{borders.week2.length > 0 && <> &dagger; The two sides of {and(borders.week2.map((k) => k.split("-").map((x) => the(nameOf(x))).join(" and ")))} are more than a third apart this week; the map prints both figures.{borders.other.map((o) => <span key={o.by}> The table counts {n1(o.used)}, the {o.by.replace(/^the /, "")}&rsquo;s own; at {n1(o.alt)} {and(o.sides.map((s) => `${the(s.name)}\u2019s gap would be ${signed(s.gap2)}, not ${signed(s.gap)}`))}.</span>)}</>}</>,
        <>A region&rsquo;s use is the sum of its operators&rsquo; reports, and is missing when one of them is.{list.filter((r) => r.missing > 0).length > 0 && <> This week that left out {and(list.filter((r) => r.missing > 0).map((r) => `${n0(r.missing)} hours of ${the(r.name)}`))}; averages are over the hours held, so the regions do not add up to the Lower 48.</>} The Lower 48 is EIA&rsquo;s own total, and the thirteen regions are EIA&rsquo;s, drawn on the map as it draws them.</>,
        <>Shares are of the six named sources; for the country and in a region&rsquo;s own table, of all that was made, before charging is taken off. &ldquo;Everything else&rdquo; is oil, geothermal, waste and what operators put under other. Storage is below zero while it fills. California&rsquo;s main grid files its batteries under other, so there the two are one band{list.filter((x) => x.twice && x.plain).map((x) => <span key={x.id}>, and what the batteries gave is that band less {n1(x.plain!)} gigawatts, what other plants filed there made on average in {x.growth === null ? "the first year" : "2019"}</span>)}; New York and the Mid&#8209;Atlantic do not list storage. Panels on rooftops are not counted.</>,
        <>{over && <>One plant is known to be over-reported: EIA rates {over.plant}, the Southwest&rsquo;s only nuclear plant, at {over.mw.toLocaleString("en-US")} megawatts in winter, and in {over.hours} of the week&rsquo;s {hours.length} hours the reports gave it more, up to {over.most.toLocaleString("en-US")}. Held to its rating, nuclear would be {n0(shareCap)}% of the region&rsquo;s week, not {n0(shareNow)}%.</>}</>,
        <>A record is the highest hour of use since July 2018, when EIA&rsquo;s hourly count begins, to {dayYear(records.to)}. Days are local.{(() => { const off = records.rows.flatMap((r) => r.dots.filter((d) => d.pct < 75).map((d) => `${the(r.name)}\u2019s ${d.y}, ${n0(d.pct)}% of its record, a year with months missing`)); return off.length ? ` The chart starts at 75% and leaves off ${and(off)}.` : ""; })()}</>,
        <>Nuclear, wind, water and sun as a share of the six named sources, 2019 against {clean.year}, over the months held in both.{over && over.years.length > 0 && <> The Southwest is compared with {from.base}: the reports for {and(over.years)} give {over.plant} {n0(over.gwh[over.years[0]] / 1000)} terawatt-hours, about twice what it can make.</>}{clean.short.length > 0 && <> Fewer than eleven months are held for {and(clean.short.map((r) => `${the(r.name)} (${r.months})`))}.</>}</>,
        <>Each year&rsquo;s average flow, {borders.years[0]} to {upto} {records.year}. Where both sides report, the mean of the two; no figure where the two are more than a third apart. Canada&rsquo;s are the American side&rsquo;s alone; by New England&rsquo;s its trade with Canada netted to almost nothing in 2026.</>,
      ]}
      tables={<p>Hours: <code>eia930_region_fuel_hourly</code>, <code>eia930_ba_demand_hourly</code>, <code>eia930_all_interchange</code>, <code>eia930_all_demand</code>, <code>eia930_all_generation</code>. Years and records: the same, with <code>interchange_pair_monthly</code>. Outlines: <code>ba_boundaries</code>. The regions are the thirteen of EIA&rsquo;s hourly grid monitor.</p>}>
      <div id="lead" className="f-wrap g-head">
        <div><p className="f-kicker">The last whole week, {span(week.from, week.to)}</p><h2 className="f-head">{first ? <>{big(the(to.name))} took in {n1(-to.net)} gigawatts, the most of any region, {to.gw > -to.net / 2 ? "mostly" : "most of all"} from {the(from.name)}</> : <>{big(the(to.name))} drew {n1(to.gw)} gigawatts from {the(from.name)}{usual !== null && (Math.abs(to.gw - usual) > 0.3 ? <>, {to.gw > usual ? "up" : "down"} from {n1(usual)} in the same week of {Number(records.year) - 1}</> : <>, about what it drew in the same week of {Number(records.year) - 1}</>)}</>}</h2>
          <figure className="g-nat"><figcaption>The country made {n0(whole.region.made)} gigawatts and used {n0(whole.region.use)}, {whole.change} in the same week of {Number(records.year) - 1}</figcaption>
            <ul>{whole.mix.map((s) => <li key={s.id} style={{ flexGrow: s.pct }}><i style={{ background: s.fill }} /><b>{n0(s.pct)}%</b><span>{s.name}</span></li>)}</ul></figure></div>
        <div><p className="f-deck">{big(the(to.name))} made {n1(to.made)} gigawatts and used {n1(to.use)}. Net imports covered {n1(-to.net)} of the difference{to.use - to.made + to.net > 0.3 ? <>; {to.twice ? <>the other {n1(to.use - to.made + to.net)} is about what its batteries took to charge, which its reports seem to count as use</> : <>the reports leave {n1(to.use - to.made + to.net)} unexplained</>}</> : null}.<Note n={1} /> {big(the(from.name))} sent it {n1(to.gw)}{second ? <> and {the(second.name)} {n1(second.gw)}</> : null}.<Note n={2} /></p>
          {own.length > 1 && <figure className="l-years"><figcaption>What {the(from.name)} sent {the(to.name)} in the same seven days of each year<small>Gigawatts, as {the(to.name)} reports them.{year.length > 2 && <> {year.at(-1)![1] < 0.85 * year[0][1] && own.at(-1)![1] > 0.85 * own[0][1] ? <>These weeks have held steady while the whole year&rsquo;s average fell, from {n1(year[0][1])} in {year[0][0]} to {n1(year.at(-1)![1])} so far in {year.at(-1)![0]}.</> : <>Over whole years: {n1(year[0][1])} in {year[0][0]}, {n1(year.at(-1)![1])} so far in {year.at(-1)![0]}.</>}</>}</small></figcaption>
            <ol>{own.map(([y, v], i) => <li key={y} className={i === own.length - 1 ? "h-now" : undefined}><b>{n1(v)}</b><i style={{ height: `${(56 * v) / Math.max(...own.map((x) => x[1]))}px` }} /><span>{y}</span></li>)}</ol></figure>}</div>
      </div>
      <Grid regions={list} places={regions} whole={whole.region} hours={hours} demand={usDemand} links={links} map={{ outline: map.outline, states: map.states }} story={to.id} largest={ids(large)} start={peak} doubt={borders.week2} two={borders.two} title={`Power between regions, ${span(week.from, week.to)}`} listed={exchanges.slice(0, 8).map((x) => x.id)} span={span(week.from, week.to)} newest={records.year} />

      <div className="f-wrap f-two g-two">
        <section aria-labelledby="rec">
          <p className="f-kicker">Records</p>
          <h2 id="rec" className="f-head2">{Cap(WORD[records.set.length])} of thirteen regions set their record for use this year</h2>
          <p className="f-text">EIA&rsquo;s hourly count began in July 2018; older records are not in it.<Note n={6} />{grew && <> {big(the(grew.name))} {plural(grew.id) ? "use" : "uses"} {n0(grew.growth!)}% more power on average than in 2019.</>}</p>
          <figure className="g-rec"><figcaption>Each year&rsquo;s highest hour, percent of the region&rsquo;s record</figcaption>
            <p className="g-cols" aria-hidden="true"><span /><span /><span>GW</span><span>Record set</span></p>
            <ol>{records.rows.map((r) => <li key={r.id}><span>{r.name}</span><i>{r.dots.filter((d) => d.pct >= 75).map((d) => <u key={d.y} className={d.y === records.year ? "d-now" : undefined} style={{ left: `${Math.max(0, (d.pct - 75) * 4)}%` }} title={`${d.y}: ${n1(d.v)} GW, ${day(d.d)}`} />)}</i><b>{n1(r.top[0])}</b><small>{dayYear(r.top[1])}</small></li>)}</ol>
            <p className="g-axis" aria-hidden="true"><span>75%</span><span>80</span><span>85</span><span>90</span><span>95</span><span>100</span></p>
            <p className="g-legend"><i className="d-now" />{records.year}<i />Earlier years, from 2018</p></figure>
        </section>
        <section aria-labelledby="cln">
          <p className="f-kicker">Without burning fuel</p>
          <h2 id="cln" className="f-head2">{big(the(clean.up.name))} {plural(clean.up.id) ? "burn" : "burns"} fuel for less of {plural(clean.up.id) ? "their" : "its"} power than in {clean.up.base}, {the(clean.down.name)} for more</h2>
          <p className="f-text">Nuclear, wind, water and sun make {n0(clean.up.now)}% of {whose(clean.up.id)} power, up from {n0(clean.up.then)}%; {why.gain === "solar" ? "the sun" : why.gain === "hydro" ? "water" : why.gain} alone went from {n0(why.was)}% to {n0(why.is)}%. In {the(clean.down.name)} they make {n0(clean.down.now)}%, down from {n0(clean.down.then)}%{why.shut ? <>: {why.shut.name}, a nuclear plant, closed in {and(why.shut.years)}</> : null}.<Note n={7} /></p>
          <figure className="g-cln"><figcaption>Share of power made without burning fuel, percent</figcaption>
            <p className="g-cols" aria-hidden="true"><span /><span /><span>{clean.year}</span><span>2019</span></p>
            {[clean.full, clean.few].map((rows, k) => rows.length > 0 && <div key={k}>{k === 1 && <h3>Fewer than ten months of both years to compare</h3>}<ol>{rows.map((r) => <li key={r.id}><span>{r.name}{k === 1 && <small className="c-few">{WORD[r.months]} months</small>}{r.base !== "2019" ? <small className="c-few">against {r.base}</small> : k === 0 && r.months < 11 ? <small className="c-few">{WORD[r.months]} months</small> : null}</span><i><s style={{ left: `${Math.min(r.then, r.now)}%`, width: `${Math.abs(r.now - r.then)}%` }} /><u style={{ left: `${r.then}%` }} /><u className="d-now" style={{ left: `${r.now}%` }} /></i><b>{n0(r.now)}</b><small>{n0(r.then)}</small></li>)}</ol></div>)}
            <p className="g-axis" aria-hidden="true"><span>0%</span><span>25</span><span>50</span><span>75</span><span>100</span></p>
            <p className="g-legend"><i className="d-now" />{clean.year}<i />2019</p></figure>
        </section>
      </div>

      <section className="f-wrap g-bord" aria-labelledby="brd">
        <header className="b-open"><p className="f-kicker">Year by year, who sends it to whom</p></header>
        <div className="b-top">
          <figure className="b-can"><h2 id="brd" className="f-head2">{cNow > cWas ? "Canada\u2019s exports recover" : "Canada\u2019s exports fall again"}, {cNow > cWas ? "but to " : "to "}{cNow < canTop / 2 ? "less than half" : cNow < canTop ? "less than" : "more than"} their {borders.years[borders.canada.indexOf(canTop)]} level</h2>
            <figcaption>Gigawatts from Canada to the Lower 48, each year&rsquo;s average, less what went back; {records.year} is to {upto}<Note n={8} /></figcaption>
            <ol>{borders.canada.map((v, i) => <li key={borders.years[i]} className={i === borders.canada.length - 1 ? "h-now" : undefined}><b>{n1(v)}</b><i style={{ height: `${(150 * Math.max(0, v)) / canTop}px` }} /><span>{borders.years[i]}</span></li>)}</ol></figure>
          <div className="b-six"><h3>Where the flows inside the country have changed most, all on one scale</h3>
            <ol>{borders.moved.map((r) => <li key={r.id}><h4>{r.from} <span>to</span> {r.to}</h4>
              <i aria-hidden="true">{r.v.map((v, i) => <i key={i} className={v !== null && v < 0 ? "b-under" : undefined} style={{ height: v === null ? undefined : `${Math.max(1, (64 * Math.abs(v)) / tall)}px` }} data-odd={r.odd[i] || undefined}>{r.odd[i] ? "\u2020" : i === peak6(r.v) && ![r.first, r.v.length - 1].some((e) => e === i || n1(Math.abs(r.v[e] ?? 0)) === n1(Math.abs(v ?? 0))) ? <em>{n1(Math.abs(v!))}</em> : null}</i>)}</i>
              <p><span style={r.first ? { marginLeft: `${(100 * r.first) / r.v.length}%` } : undefined}>{borders.years[r.first]}<b>{signed(r.v[r.first])}</b></span><span><b>{signed(r.v[r.v.length - 1])}</b>{records.year}</span></p></li>)}</ol></div>
        </div>
        <div className="b-all">{[borders.large.slice(0, half), borders.large.slice(half)].map((rows, k) => <table key={k}>{k === 0 ? <caption>The larger borders, <span className="b-wide">every year</span><span className="b-thin">{borders.years[0]} and the last two years</span></caption> : <caption aria-hidden="true">&nbsp;</caption>}
          <thead><tr><th scope="col">From, to</th>{borders.years.map((y) => <th scope="col" key={y}>{y}</th>)}</tr></thead>
          <tbody>{rows.map((r) => <tr key={r.id}><th scope="row">{r.from} to {r.to}</th>{r.v.map((v, i) => <td key={i}>{r.odd[i] ? <span title="The two sides&rsquo; reports disagree">&dagger;</span> : signed(v)}</td>)}</tr>)}</tbody></table>)}</div>
        <p className="f-src b-key">A minus sign: that year it ran the other way. &dagger; The two sides&rsquo; reports are more than a third apart, so no figure is given.</p>
        <details className="b-small"><summary>The {WORD[borders.small.length] ?? borders.small.length} smaller borders, under half a gigawatt in every year</summary>
          <div className="b-all"><table><thead><tr><th scope="col">From, to</th>{borders.years.map((y) => <th scope="col" key={y}>{y}</th>)}</tr></thead>
            <tbody>{borders.small.map((r) => <tr key={r.id}><th scope="row">{r.from} to {r.to}</th>{r.v.map((v, i) => <td key={i}>{r.odd[i] ? <>&dagger;</> : signed(v)}</td>)}</tr>)}</tbody></table></div></details>
      </section>
    </Sheet>
  );
}
