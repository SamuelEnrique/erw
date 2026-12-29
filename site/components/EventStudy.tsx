// Session 47: "What the estimates say", the event study block of each /events page. The estimates are computed here, at
// build time, from event_window_daily (Supabase) by lib/eventstudy.ts, the twin of warehouse/derived/event_study.py,
// whose table event_study_estimates holds the same numbers (docs/methods/event_study.md). Every number carries a check
// key (es|<event>|<entity>|<variable>|<term>|<field>) that scripts/check-values.mjs recomputes.
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { Cite } from "@/components/Cite";
import { TableDownloads } from "@/components/tool/TableDownloads";
import { NoData } from "@/components/NoData";
import { Num, heldBy } from "@/components/Num";
import { Section } from "@/components/Section";
import { series } from "@/lib/data";
import { ENTITY_BA, gridWeather, outsideBaseline, STATION_BA, studyOf, type Outside, type Study } from "@/lib/eventstudy";
import { shown } from "@/lib/format";
import { attempt } from "@/lib/supabase";
import { DayVerdict, IntervalVerdict } from "@/components/IntervalVerdict";   // chain 1010 (ECO-03)

const T = "event_window_daily";
export const GRID_LABEL: Record<string, string> = {
  "eia930:ERCO": "ERCOT", "eia930:CISO": "CAISO", "eia930:ISNE": "ISO-NE", "eia930:MISO": "MISO", "eia930:NYIS": "NYISO",
  "eia930:PJM": "PJM", "eia930:SWPP": "SPP", "eia930:US48": "the Lower 48", "ercot:HB_HUBAVG": "ERCOT's hub average",
};
const OUTCOME: Record<string, { what: string; unit: string }> = {
  demand_mwh: { what: "daily demand served", unit: "MWh a day" },
  rt_mean: { what: "daily mean real-time price", unit: "USD/MWh" },
};

type Row = { entity: string; variable: string; s: Study; t: Study | null; o: Outside | null };

// Session 10225 (chain 710, the events audit, finding 1): the temperature-controlled estimate is one regression with a
// single window indicator, so its weather terms are fitted on the event days as well as the baseline days, while each
// event day's estimate below is fitted on the baseline days alone. On Winter Storm Uri the two rules give ERCOT +30,284
// and -92,180 MWh a day, so "80.56 percent" under one and no share under the other (docs/reviews/events-model-audit-2026-11-26.md).
const WEATHER_FIT_WORDS = "The weather terms here are fitted on the event days and the baseline days together, while each event day's estimate below fits them on the baseline days alone, so the two can differ widely; and where an event day was colder or hotter than any baseline day, the curve is carried beyond the days it was fitted on, so no share is given there. A share, where one is given, is a property of this one fit, not a measured part of the effect that the weather caused.";

// Decided by chain 795 on 29 November 2026 (docs/reviews/rulings-decided-2026-11-29.md; the audit's finding 2): no share is
// printed where an event day lies outside every baseline day in temperature, on the grid's own degree days (outsideBaseline).
function outsideWords(o: Outside): string {
  const was = (n: number) => `${n} of the window's ${o.days} days ${n === 1 ? "was" : "were"}`;
  const parts = [
    o.colder.length ? `${was(o.colder.length)} colder than any baseline day (heating degree days to ${o.hdd[0].toFixed(1)}, against at most ${o.hdd[1].toFixed(1)} on a baseline day)` : "",
    o.hotter.length ? `${was(o.hotter.length)} hotter than any baseline day (cooling degree days to ${o.cdd[0].toFixed(1)}, against at most ${o.cdd[1].toFixed(1)} on a baseline day)` : "",
  ].filter(Boolean);
  return `${parts.join("; ")}. No baseline day says what the grid's demand is at such a temperature, so no share is given. Counted on the days with weather held, from the grid's stations' degree days at 65 F (NOAA).`;
}

function E({ ev, r, term, field, v, u }: { ev: string; r: Row; term: string; field: string; v: number; u?: string }) {
  return <Num check={`es|${ev}|${r.entity}|${r.variable}|${term}|${field}`} raw={v} unit={u}>{shown(v)}</Num>;
}
/** Session 11405: true when E's figure is held, so a unit written outside its bold is left out ("license needed" alone). */
const heldWord = (ev: string, r: Row, term: string, field: string) => !!heldBy(`es|${ev}|${r.entity}|${r.variable}|${term}|${field}`);

/** The coefficient plot: each event day's effect and its 95 percent interval, a zero line. */
function Plot({ r, label }: { r: Row; label: string }) {
  const d = r.s.days;
  const lo = Math.min(0, ...d.map((x) => x.lo)), hi = Math.max(0, ...d.map((x) => x.hi));
  const ticks = [lo, (lo + hi) / 2, hi];
  // session 584: the left margin holds the widest figure of the scale (a seven-figure negative ran 2 px past the left
  // edge, /events/covid-2020), and a day's date stays inside the drawing at the right (it ran up to 9 px past it)
  const tickW = Math.max(...ticks.map((t) => Math.round(t).toLocaleString("en-US").length * 6.4));
  const W = 720, H = 240, L = Math.max(64, Math.ceil(tickW) + 10), R = 12, top = 12, bot = 28;
  const x = (i: number) => L + ((i + 0.5) / d.length) * (W - L - R);
  const y = (v: number) => top + ((hi - v) / (hi - lo || 1)) * (H - top - bot);
  const dayX = (i: number) => Math.max(Math.min(x(i), W - 2 - d[i].day.length * 3.3), d[i].day.length * 3.3 + 2);
  return (
    <svg viewBox={`0 0 ${W} ${H}`} className="w-full" role="img"
      aria-label={`${label}: the estimated effect of each event day, with its 95 percent interval; zero is no effect`}>
      {ticks.map((t, i) => (
        <g key={i}>
          <line x1={L} x2={W - R} y1={y(t)} y2={y(t)} stroke="var(--color-rule)" strokeWidth={1} />
          <text x={L - 6} y={y(t) + 4} textAnchor="end" fontSize={11} fill="var(--color-muted)">{Math.round(t).toLocaleString("en-US")}</text>
        </g>
      ))}
      <line x1={L} x2={W - R} y1={y(0)} y2={y(0)} stroke="var(--color-ink)" strokeWidth={1} />
      {d.map((p, i) => (
        <g key={p.day}>
          <title>{`${p.day}: ${shown(p.estimate)} (${shown(p.lo)} to ${shown(p.hi)})`}</title>
          <line x1={x(i)} x2={x(i)} y1={y(p.lo)} y2={y(p.hi)} stroke="var(--color-muted)" strokeWidth={1.5} />
          <circle cx={x(i)} cy={y(p.estimate)} r={3.5} fill={p.lo > 0 || p.hi < 0 ? "var(--color-accent)" : "var(--color-panel)"} stroke="var(--color-accent)" strokeWidth={1.5} />
        </g>
      ))}
      {[0, Math.floor((d.length - 1) / 2), d.length - 1].map((i) => (
        <text key={i} x={dayX(i)} y={H - 8} textAnchor="middle" fontSize={11} fill="var(--color-muted)">{d[i].day}</text>
      ))}
    </svg>
  );
}

export async function EventStudy({ event, grids, primary, price }: { event: string; grids: string[]; primary: string; price?: boolean }) {
  const want = [...grids.map((g) => ({ entity: g, variable: "demand_mwh" })), ...(price ? [{ entity: "ercot:HB_HUBAVG", variable: "rt_mean" }] : [])];
  // session 49: the station rows of the event (temperature and degree days), for the temperature-controlled estimate
  const wx = await attempt(async () => (await series(T, { event })).filter((r) => r.entity.startsWith("noaa:") && (r.variable === "hdd_65f" || r.variable === "cdd_65f")));
  const got = await attempt(() => Promise.all(want.map(async (w) => {
    const rows = await series(T, { event, entity: w.entity, variable: w.variable });
    const ws = wx.ok ? gridWeather(wx.data.filter((r) => STATION_BA[r.entity] === ENTITY_BA(w.entity))) : new Map();
    let t: Study | null = null;
    try { t = ws.size ? studyOf(event, rows, ws) : null; } catch { t = null; }
    return { ...w, s: studyOf(event, rows), t, o: t ? outsideBaseline(event, rows, ws) : null } as Row;
  })));
  if (!got.ok) return <Section title="What the estimates say"><NoData what="the event study" reason={got.reason} /></Section>;
  const rows = got.data;
  const lead = rows.find((r) => r.entity === primary && r.variable === "demand_mwh")!;
  const p = lead.s.pooled, pct = (p.estimate / lead.s.counterfactualMean) * 100;
  const clear = p.lo > 0 || p.hi < 0;
  const name = GRID_LABEL[primary];
  return (
    <Section title="What the estimates say">
      <p className="mb-2 max-w-3xl text-sm">
        Over the {lead.s.days.length} days of the event window, {name}&apos;s daily demand served was{" "}
        <strong><E ev={event} r={lead} term="pooled" field="est" v={p.estimate} /></strong>{heldWord(event, lead, "pooled", "est") ? "" : " MWh a day"} {p.estimate >= 0 ? "above" : "below"} what
        its baseline days predict (95 percent interval <E ev={event} r={lead} term="pooled" field="lo" v={p.lo} /> to{" "}
        <E ev={event} r={lead} term="pooled" field="hi" v={p.hi} />), <E ev={event} r={lead} term="pooled" field="pct" v={pct} u=" percent" /> of the{" "}
        <E ev={event} r={lead} term="pooled" field="cf" v={lead.s.counterfactualMean} u=" MWh a day" /> expected.{" "}
        {/* chain 1010 (ECO-03): the verdict that stood here where the interval kept clear of zero is replaced: the
            interval treats days as independent, and on ordinary stretches of days it keeps clear of zero more than half
            the time (components/IntervalVerdict.tsx, from the test's file) */}
        <IntervalVerdict clear={clear} />
      </p>
      {lead.t ? (
        <p className="mb-2 max-w-3xl text-sm">
          Controlling for temperature (the day&apos;s heating and cooling degree days at {name}&apos;s weather stations, and their squares), the effect is{" "}
          <strong><E ev={event} r={lead} term="pooled_temp" field="est" v={lead.t.pooled.estimate} /></strong>{heldWord(event, lead, "pooled_temp", "est") ? "" : " MWh a day"} (95 percent interval{" "}
          <E ev={event} r={lead} term="pooled_temp" field="lo" v={lead.t.pooled.lo} /> to <E ev={event} r={lead} term="pooled_temp" field="hi" v={lead.t.pooled.hi} />).{" "}
          {Math.sign(lead.t.pooled.estimate) === Math.sign(p.estimate) && Math.abs(lead.t.pooled.estimate) <= Math.abs(p.estimate) ? (lead.o && lead.o.colder.length + lead.o.hotter.length > 0 ? (
            <span data-weather-outside={`${lead.o.colder.length},${lead.o.hotter.length}`}>No share of the estimate is put down to weather.</span>
          ) : (
            <>The weather terms account for <E ev={event} r={lead} term="weather_share" field="pct" v={(1 - lead.t.pooled.estimate / p.estimate) * 100} u=" percent" /> of the estimate without them.</>
          )) : (
            <>With the weather terms the estimate is not smaller in size or keeps no sign in common with the one without them, so no share of it can be put down to weather.</>
          )}{" "}
          <span data-weather-fit="1">{WEATHER_FIT_WORDS}</span>
        </p>
      ) : (
        <p className="mb-2 max-w-3xl text-sm text-muted">No weather station is held for {name}, so there is no temperature-controlled estimate.</p>
      )}
      {/* chain 1010 (ECO-06): why no share is given, with its counts, stood in a hover beside "No share of the estimate
          is put down to weather"; it stands here in the open, in a line of its own under the estimate */}
      {lead.t && lead.o && lead.o.colder.length + lead.o.hotter.length > 0 ? (
        <p className="mb-2 max-w-3xl text-sm" data-weather-outside-why={`${lead.o.colder.length},${lead.o.hotter.length}`}>{outsideWords(lead.o)}</p>
      ) : null}
      <p className="mb-3 max-w-3xl text-xs text-muted">
        A regression of each day&apos;s value on the event days, the day of the week and the year, fitted to the baseline days (the same days of earlier
        years); robust standard errors. The first estimate does not control for temperature; the second adds the day&apos;s heating and cooling degree days
        at the grid&apos;s weather stations (NOAA). Neither controls for anything else that happened in the same days.{" "}
        <Link href="/data/methods/event_study">Method and replication</Link>.
      </p>
      <h3 className="mb-1 text-sm">{name}: the effect of each event day on daily demand served, MWh, with its 95 percent interval</h3>
      <Plot r={lead} label={name} />
      <p className="mb-3 text-xs text-muted">Filled: the day&apos;s interval excludes zero. Open: it includes zero. <DayVerdict /></p>
      <div className="overflow-x-auto">
      <table className="mb-2 w-full text-left text-sm">
        <thead><tr className="border-b border-rule text-xs text-muted"><th className="py-1">Grid</th><th>Outcome</th><th className="text-right">Pooled effect</th><th className="text-right">95 percent interval</th><th className="text-right">Percent of expected</th><th className="text-right">Days</th><th className="text-right">Controlling for temperature</th></tr></thead>
        <tbody>
          {rows.map((r) => (
            <tr key={r.entity + r.variable} className="border-b border-rule">
              <td className="py-1">{GRID_LABEL[r.entity]}</td>
              <td>{OUTCOME[r.variable].what}, {OUTCOME[r.variable].unit}</td>
              <td className="text-right tabular-nums"><E ev={event} r={r} term="pooled" field="est" v={r.s.pooled.estimate} /></td>
              <td className="text-right tabular-nums"><E ev={event} r={r} term="pooled" field="lo" v={r.s.pooled.lo} /> to <E ev={event} r={r} term="pooled" field="hi" v={r.s.pooled.hi} /></td>
              <td className="text-right tabular-nums"><E ev={event} r={r} term="pooled" field="pct" v={(r.s.pooled.estimate / r.s.counterfactualMean) * 100} /></td>
              <td className="text-right tabular-nums">{r.s.n}</td>
              <td className="text-right tabular-nums">{r.t ? <><E ev={event} r={r} term="pooled_temp" field="est" v={r.t.pooled.estimate} /> <span className="text-muted">(<E ev={event} r={r} term="pooled_temp" field="lo" v={r.t.pooled.lo} /> to <E ev={event} r={r} term="pooled_temp" field="hi" v={r.t.pooled.hi} />)</span></> : <span className="text-muted">no station</span>}</td>
            </tr>
          ))}
        </tbody>
      </table>
      </div>
      <details className="text-sm">
        <summary className="cursor-pointer text-muted">Each event day&apos;s estimate, {name}, demand served (MWh)</summary>
        {/* chain 305 (session 7602, browser reads rows 80 and 82): at 390 px this table is 468 px wide and pushed the
            page sideways once the fold was opened; it scrolls in its own frame, as the table above does */}
        <div className="overflow-x-auto">
        <table className="mt-1 text-left text-xs">
          <thead><tr className="text-muted"><th className="pr-4">Day</th><th className="pr-4 text-right">Effect</th><th className="text-right">95 percent interval</th></tr></thead>
          <tbody>
            {lead.s.days.map((d) => (
              <tr key={d.day}>
                <td className="pr-4">{d.day}</td>
                <td className="pr-4 text-right tabular-nums"><E ev={event} r={lead} term={`day|${d.day}`} field="est" v={d.estimate} /></td>
                <td className="text-right tabular-nums"><E ev={event} r={lead} term={`day|${d.day}`} field="lo" v={d.lo} /> to <E ev={event} r={lead} term={`day|${d.day}`} field="hi" v={d.hi} /></td>
              </tr>
            ))}
          </tbody>
        </table>
        </div>
      </details>
      <Cite tables={[T]} note="Estimated on this page; the ERW's table event_study_estimates holds the same estimates" />
      {/* session 332: every event page ends with this block, so the page's tables are offered here, as CSV with a Python and a
          Stata reader (session 328's shared line): the window's rows, and the estimates the block draws */}
      <TableDownloads tables={[T, "event_study_estimates"]} />
    </Section>
  );
}
