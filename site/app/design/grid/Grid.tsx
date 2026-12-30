"use client";
// Chain 1001 (session 43500): the grid page's one instrument. The map, the table of regions, the thirteen small weeks and the chosen region's own week share one hour
// and one region: move any of them and the rest follow. With no hour chosen, everything shows the week's average.
import { useCallback, useEffect, useMemo, useRef, useState, type KeyboardEvent, type PointerEvent } from "react";
import { useAlong } from "../front/Features";
import type { Link, Region as Place } from "../front/facts";
import { Chart, clock, type Bus } from "./Map";
import { SOURCES, fold, series, stack, sum, type Region, type Series, type Src } from "./shape";

const g1 = (v: number) => (Math.round(v / 100) / 10 || 0).toFixed(1), signed = (v: number) => (Math.abs(v) < 50 ? "0.0" : `${v > 0 ? "+" : "\u2212"}${g1(Math.abs(v))}`);
const NAMED: Src[] = ["nuclear", "wind", "hydro", "coal", "natural_gas", "solar"];
const held = (a: (number | null)[]) => a.filter((v): v is number => v !== null), mean = (a: number[]) => sum(a) / (a.length || 1);
/** A region's neighbors in the strip of its borders: the three largest and, in grey, the rest together. */
const TINT = ["#A8572A", "#E0A77E", "#6B5876", "#B5AE9F"];
const MONTH = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
type Full = Region & { s: Series; place: Place | null };
/** An hour of the week by a region\u2019s own clock. */
function local(iso: string, tz: string) { const q = Object.fromEntries(new Intl.DateTimeFormat("en-US", { timeZone: tz, weekday: "short", day: "numeric", month: "short", hour: "2-digit", hourCycle: "h23" }).formatToParts(new Date(iso)).map((p) => [p.type, p.value])), h = Number(q.hour) % 24; return { day: `${q.weekday} ${q.day} ${q.month}`, hour: `${h % 12 === 0 ? 12 : h % 12} ${h < 12 ? "am" : "pm"}`, h }; }
/** What a region does in an hour, or over the week: power made and used, by source, and what crossed its borders. Null is an hour its operators did not report. */
function now(r: Full, h: number | null) {
  const of = (a: (number | null)[]) => (h === null ? (held(a).length ? mean(held(a)) : null) : a[h]);
  const by = r.s.by.map((b) => ({ id: b.id, name: b.name, fill: b.fill, mw: of(b.mw) })), known = by.some((b) => b.mw !== null);
  return { by, made: known ? sum(by.map((b) => b.mw ?? 0)) : null, use: of(r.s.use), net: r.place ? (h === null ? mean(r.place.net) : r.place.net[h]) : null };
}
/** One hundred percent of what a region made, by the six named sources. */
function Bar({ by }: { by: { id: Src; name: string; fill: string; mw: number | null }[] }) {
  const q = NAMED.map((id) => by.find((b) => b.id === id)).filter((b) => b && (b.mw ?? 0) > 0) as { id: Src; name: string; fill: string; mw: number }[], all = sum(q.map((b) => b.mw));
  return <span className="g-bar" aria-hidden="true">{q.map((b) => <i key={b.id} style={{ width: `${(100 * b.mw) / all}%`, background: b.fill }} />)}</span>;
}
const words = (by: { id: Src; name: string; mw: number | null }[]) => { const q = by.filter((b) => NAMED.includes(b.id) && (b.mw ?? 0) > 0), all = sum(q.map((b) => b.mw!)); return q.sort((a, b) => b.mw! - a.mw!).map((b) => `${b.name} ${Math.round((100 * b.mw!) / all)}%`).join(", "); };

/** The hour at which use stands highest over what was made, if that is far enough to be read: the space between is what was taken in. */
const widest = (s: Series, up: number[], top: number) => { const n = up.length; let at: number | null = null, most = 0.2 * top; for (let i = Math.round(n * 0.1); i < n * 0.9; i += 1) { const v = s.use[i]; if (v !== null && s.by.some((b) => b.mw[i] !== null) && v - up[i] > most) { most = v - up[i]; at = i; } } return at; };

/** A week drawn small: what was made, stacked by source, under the line of what was used. */
function Small({ r, at, on, seek, pick, hours }: { hours: string[]; r: Full; at: number | null; on: boolean; seek: (h: number) => void; pick: () => void }) {
  const p = useMemo(() => stack(r.s, 336, 100), [r.s]), n = r.s.use.length, finger = useAlong(), q = now(r, at);
  const go = (e: PointerEvent<HTMLElement>) => { const b = e.currentTarget.getBoundingClientRect(); seek(Math.max(0, Math.min(n - 1, Math.round(((e.clientX - b.left) / b.width) * (n - 1))))); };
  const note = useMemo(() => { if (r.id === "US") return null; const w = held(r.s.by.find((b) => b.id === "wind")?.mw ?? []), lo = Math.min(...w), hi = Math.max(...w); return r.over && r.over.hours > 0 ? <>Nuclear over-reported to Thursday<sup><a href="#note-5" aria-label="Note 5">5</a></sup></> : w.length && (hi - lo) / 1000 > 0.4 * r.made ? (() => { const all = r.s.by.find((b) => b.id === "wind")!.mw, a = all.indexOf(hi), b = all.indexOf(lo), on = (i: number) => clock(hours[i]).day.slice(0, 3); return a < b ? `Wind fell from ${g1(hi)} on ${on(a)} to ${g1(lo)} on ${on(b)}` : `Wind rose from ${g1(lo)} on ${on(b)} to ${g1(hi)} on ${on(a)}`; })() : null; }, [r, hours]);
  const tick = [500, 100, 50, 20, 10, 5].map((k) => k * 1000).find((k) => k < p.top * 0.9)!;
  return (
    <li className={on ? "w-on" : undefined}>
      <h3><button type="button" onClick={pick} aria-pressed={on}>{r.name}</button><span>{q.made === null || q.use === null ? "not reported" : <><small>made</small> {g1(q.made)}<small>, used</small> {g1(q.use)}</>}</span></h3>
      <div className="w-pic" onPointerMove={(e) => { if (finger.along(e)) go(e); }} onPointerDown={(e) => finger.down(e)} onPointerUp={go}>
        <svg viewBox="0 0 336 100" preserveAspectRatio="none" aria-hidden="true">
          {p.bands.map((b) => <path key={b.id} d={b.d} fill={b.fill} />)}{p.below.map((b) => <path key={`u${b.id}`} d={b.d} fill={b.fill} />)}
          {p.gaps.map(([a, b]) => <rect key={a} x={p.X(a)} width={Math.max(1, p.X(b) - p.X(a))} y="0" height="100" className="w-gap" />)}
          <line x1="0" x2="336" y1={p.Y(tick)} y2={p.Y(tick)} className="w-tick" /><path d={p.use} className="w-use" /><line x1="0" x2="336" y1={p.Y(0)} y2={p.Y(0)} className="w-zero" />
          {at !== null && <line x1={p.X(at)} x2={p.X(at)} y1="0" y2="100" className="w-at" />}
        </svg>
        {[tick, 0].map((v) => <i key={v} style={{ top: `${p.Y(v)}%` }}>{v / 1000}</i>)}{p.gaps.filter(([a, b]) => b - a > 20).map(([a, b]) => <em key={a} style={{ left: `${(100 * p.X((a + b) / 2)) / 336}%` }}>not reported</em>)}
      </div>
      {note && <p className="w-note">{note}</p>}
      <p className="w-days" aria-hidden="true">{["S", "M", "T", "W", "T", "F", "S"].map((d, i) => <span key={i}>{d}</span>)}</p>
    </li>
  );
}

/** The average day of one month, in 2019 and now, on one scale. */
function Days({ r }: { r: Full }) {
  const mk = (d: Record<string, number[]>): Series => ({ use: d.demand ?? [], by: fold(SOURCES.flatMap((s) => (d[s.id] ? [{ ...s, mw: d[s.id] }] : []))) }), a = mk(r.day.then), b = mk(r.day.now), pa = stack(a, 240, 100), pb = stack(b, 240, 100);
  const top = Math.max(pa.top, pb.top), low = Math.min(pa.low, pb.low), y = r.day.month.slice(0, 4), m = MONTH[Number(r.day.month.slice(5)) - 1];
  const step = [50, 20, 10, 5, 2].map((k) => k * 1000).find((k) => top / k >= 1.9) ?? 2000, ticks = Array.from({ length: 12 }, (_, i) => i * step).filter((v) => v < top * 0.99);
  const one = (s: Series, year: string) => { const n = 24, X = (h: number) => (h / (n - 1)) * 240, Y = (v: number) => (100 * (top - v)) / (top - low), base = new Array<number>(n).fill(0), under = new Array<number>(n).fill(0);
    const path = (l: number[]) => `M0,${Y(0).toFixed(1)}L${l.map((v, i) => `${X(i).toFixed(1)},${Y(v).toFixed(1)}`).join("L")}L240,${Y(0).toFixed(1)}Z`;
    const bands = s.by.map((q) => { q.mw.forEach((v, h) => { base[h] += Math.max(0, v ?? 0); }); return { id: q.id, fill: q.fill, d: path([...base]) }; }).reverse(), below = s.by.filter((q) => low < 0 && q.mw.some((v) => (v ?? 0) < 0)).map((q) => { q.mw.forEach((v, h) => { under[h] += Math.min(0, v ?? 0); }); return { id: q.id, fill: q.fill, d: path([...under]) }; }).reverse();
    return <div key={year}><h4>{year}</h4><div className="d-pic"><svg viewBox="0 0 240 100" preserveAspectRatio="none" aria-hidden="true">{bands.map((q) => <path key={q.id} d={q.d} fill={q.fill} />)}{below.map((q) => <path key={`u${q.id}`} d={q.d} fill={q.fill} />)}{ticks.map((v) => <line key={v} x1="0" x2="240" y1={Y(v)} y2={Y(v)} className={v ? "w-tick" : "w-zero"} />)}<path d={`M${s.use.map((v, i) => `${X(i).toFixed(1)},${Y(v ?? 0).toFixed(1)}`).join("L")}`} className="w-use" /></svg>{ticks.map((v) => <i key={v} style={{ top: `${Y(v)}%` }}>{v / 1000}</i>)}</div><p aria-hidden="true"><span>midnight</span><span>noon</span><span>11 pm</span></p></div>; };
  return <figure className="r-days"><figcaption>The average {m} day<small>Gigawatts, local time</small></figcaption><div>{one(a, r.base)}{one(b, y)}</div></figure>;
}

export type Props = { regions: Region[]; places: Place[]; whole: Region; hours: string[]; demand: number[]; links: Link[]; map: { outline: string; states: string }; story: string; largest: [string, string]; start: number; title: string; listed: string[]; span: string; newest: string; doubt: string[]; two: Record<string, string> };
export function Grid({ regions, places, whole: land, hours, demand, links, map, story, largest, start, title, listed, span, newest, doubt, two }: Props) {
  const all = useMemo<Full[]>(() => regions.map((r) => ({ ...r, s: series(r.week, undefined, r.cells), place: places.find((p) => p.id === r.id)! })), [regions, places]);
  const abroad = useMemo(() => { const out = links.filter((l) => [l.a, l.b].some((x) => x === "CAN" || x === "MEX")); return hours.map((_, i) => sum(out.map((l) => (l.b === "CAN" || l.b === "MEX" ? 1 : -1) * (l.mw[i] ?? 0)))); }, [links, hours]);
  const whole = useMemo<Full>(() => ({ ...land, s: series(land.week, demand, land.cells), place: { net: abroad } as unknown as Place }), [land, demand, abroad]);
  const [h, setH] = useState<number | null>(null), [playing, setPlaying] = useState(false), [pick, setPick] = useState(story), bus = useRef<Bus | null>(null), sect = useRef<HTMLElement>(null);
  const onHour = useCallback((x: number | null, p: boolean) => { setH(x); setPlaying(p); }, []), seek = useCallback((x: number) => bus.current?.set(x), []), join = useCallback((b: Bus) => { bus.current = b; }, []);
  const choose = useCallback((id: string, go = true) => { setPick(id); const u = new URL(window.location.href); u.searchParams.set("region", id.toLowerCase()); window.history.replaceState(window.history.state, "", u); if (go) sect.current?.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth" }); }, []);
  // the address may name a region
  useEffect(() => { const q = new URLSearchParams(window.location.search).get("region")?.toUpperCase(); if (q && (q === "US" || regions.some((r) => r.id === q))) { const t = setTimeout(() => setPick(q), 0); return () => clearTimeout(t); } }, [regions]);
  const c = h === null ? null : clock(hours[h]), when = c ? `${c.day}, ${c.hour} Eastern` : "The week\u2019s average";
  const rows = [whole, ...[...all].sort((a, b) => b.made - a.made)], r = pick === "US" ? whole : all.find((x) => x.id === pick)!, q = now(r, h);
  const big = stack(r.s, 1000, 300, 1.04), days = hours.map((t, i) => ({ i, c: local(t, r.tz) })).filter((x) => x.c.h === 0), here = h === null ? when : `${local(hours[h], r.tz).day}, ${local(hours[h], r.tz).hour} local`;
  const step = [200, 100, 50, 20, 10, 5, 2].map((k) => k * 1000).find((k) => big.top / k >= 2.6) ?? 2000, ticks = Array.from({ length: 14 }, (_, i) => i * step).filter((v) => v < big.top * 0.97);
  const finger = useAlong(), n = hours.length;
  const drag = (e: PointerEvent<HTMLElement>) => { const b = e.currentTarget.getBoundingClientRect(); seek(Math.max(0, Math.min(n - 1, Math.round(((e.clientX - b.left) / b.width) * (n - 1))))); };
  const keys = (e: KeyboardEvent) => { if (e.altKey || e.ctrlKey || e.metaKey) return; if (e.key === "Escape") { bus.current?.rest(); return; } const s: Record<string, number> = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1, PageUp: 24, PageDown: -24 }; if (e.key in s) { e.preventDefault(); seek(Math.max(0, Math.min(n - 1, (h ?? (s[e.key] > 0 ? -1 : n)) + s[e.key]))); } };
  const Clock = <p className="g-clock"><b>{here}</b>{h !== null && <button type="button" onClick={() => bus.current?.rest()}>Average</button>}<button type="button" onClick={() => bus.current?.play()}>{playing ? "Pause" : "Play the week"}</button></p>;
  const Key = <ul className="g-key">{SOURCES.map((s) => <li key={s.id}><i style={{ background: s.fill }} />{s.name}{s.id === "storage" && <><sup><a href="#note-4" aria-label="Note 4">4</a></sup></>}</li>)}<li><i className="k-use" />Use: over the stack, power taken in; inside it, power sent out</li></ul>;
  const odd = (x: Full) => (doubt.some((k) => k.split("-").includes(x.id)) ? <s>&dagger;</s> : null);   // a region with a border its two sides report differently
  const on25 = (x: Full) => (typeof x.heavy !== "number" ? "n/a" : `${Math.abs(x.heavy) < 0.5 ? "" : x.heavy > 0 ? "+" : "\u2212"}${Math.abs(x.heavy).toFixed(0)}%`);
  // what crossed each border in each hour, MW sent to the neighbor: the three largest neighbors each in a color, the rest together; sent stands on the line and taken hangs from it
  const ties =useMemo(() => { const one = r.near.map((x) => { const l = links.filter((k) => (k.a === x.id || k.b === x.id) && (r.id === "US" || k.a === r.id || k.b === r.id)); return { name: x.name, mw: hours.map((_, i) => sum(l.map((k) => (k.b === x.id ? 1 : -1) * (k.mw[i] ?? 0)))) }; }).sort((a, b) => mean(b.mw.map(Math.abs)) - mean(a.mw.map(Math.abs))), rest = one.slice(3);
    return [...one.slice(0, 3), ...(rest.length ? [{ name: rest.length === 1 ? rest[0].name : `${rest.length} others`, mw: hours.map((_, i) => sum(rest.map((x) => x.mw[i]))) }] : [])].map((x, k) => ({ ...x, fill: TINT[k] })); }, [r, links, hours]);
  const nUp = hours.map((_, i) => sum(ties.map((t) => Math.max(0, t.mw[i])))), nDn = hours.map((_, i) => sum(ties.map((t) => Math.min(0, t.mw[i])))), nHi = Math.max(0, ...nUp), nLo = Math.min(0, ...nDn), nY = (v: number) => (64 * (nHi - v)) / (nHi - nLo || 1);
  const peakBy = Object.fromEntries(r.peaks.map((p) => [p[0], p])), useBy = Object.fromEntries(r.useBy), wind = q.by.filter((b) => b.id === "wind" || b.id === "solar").reduce((a, b) => a + (b.mw ?? 0), 0);
  const sto = r.twice ? r.s.by.find((b) => b.id === "storage") : undefined, took = r.s.use.map((_, i) => (sto ? sto.took?.[i] ?? Math.max(0, -(sto.mw[i] ?? 0)) : 0)), need =r.s.use.map((v, i) => (v === null ? null : v - took[i])), tookNow = h === null ? mean(took) : took[h];   // charging, where the reports count it as use too
  // use less wind and sun, hour by hour; and the last hour in which the one plant was reported above what it can make
  const gust = r.s.by.filter((b) => b.id === "wind" || b.id === "solar"); let lean = "", pen = false; const rest = need.map((v, i) => (v === null || gust.some((b) => b.mw[i] === null) ? null : v - sum(gust.map((b) => b.mw[i]!)))), top3 = Math.max(...rest.map((v) => v ?? 0), 1), low3 = Math.min(0, ...rest.map((v) => v ?? 0)), rY = (v: number) => 62 - (60 * (v - low3)) / (top3 - low3);
  r.s.use.forEach((v, i) => { if (v === null || gust.some((b) => b.mw[i] === null)) { pen = false; return; } lean += `${pen ? "L" : "M"}${big.X(i).toFixed(1)},${rY(rest[i]!).toFixed(1)}`; pen = true; });
  const nuc = r.s.by.find((b) => b.id === "nuclear"), late = r.over && r.over.hours > 0 && nuc ? nuc.mw.findLastIndex((v) => v !== null && v > r.over!.mw) : -1;
  const ahead = (24 + clock(hours[0]).h - Number(new Intl.DateTimeFormat("en-GB", { timeZone: r.tz, hour: "2-digit", hourCycle: "h23" }).format(new Date(hours[0])))) % 24;
  const near = [...r.near], far = Math.max(...near.flatMap((x) => [Math.abs(x.gw), Math.abs(x.year[newest] ?? 0)]), 0.1), shown = near.map((x) => { const l = links.filter((k) => (k.a === x.id || k.b === x.id) && (r.id === "US" || k.a === r.id || k.b === r.id)); return { ...x, gw: h === null ? x.gw : sum(l.map((k) => (k.b === x.id ? 1 : -1) * (k.mw[h] ?? 0))) / 1000 }; }), wide = Math.max(far, ...shown.map((x) => Math.abs(x.gw)));
  const ys = Object.keys(r.years), high = Math.max(...r.peaks.map((p) => p[1]));
  // session 43509: where the reports count charging as use, use is drawn twice: as reported, dashed, and with charging left out. The dashed line is named at the hour, away from the edges, when most was taken
  const needD = r.twice ? need.reduce((d, v, i) => (v === null ? d : `${d}${d && need[i - 1] !== null ? "L" : "M"}${big.X(i).toFixed(1)},${big.Y(v).toFixed(1)}`), "") : "";
  const at3 = (i: number, v: number) => ({ left: `${(big.X(i) / 10).toFixed(2)}%`, top: `calc(${(big.Y(v) / 300).toFixed(4)} * var(--tall))` });
  // the week's highest and lowest hour of use, and the steepest three hours of what is left when wind and sun are taken away
  const reach = (() => { const u = need.map((v, i) => [v, i] as [number | null, number]).filter((x): x is [number, number] => x[0] !== null).sort((a, b) => a[0] - b[0]), left = need.map((v, i) => (v === null || gust.some((b) => b.mw[i] === null) ? null : v - sum(gust.map((b) => b.mw[i]!)))), up = left.map((v, i) => (i < 3 || v === null || left[i - 3] === null ? -Infinity : v - left[i - 3]!)), k = up.indexOf(Math.max(...up)), at = (i: number) => { const c = local(hours[i], r.tz); return `${c.day.slice(0, 3)} ${c.hour}`; };
    return u.length < 24 ? null : { hi: u[u.length - 1][0], hiAt: at(u[u.length - 1][1]), hiI: u[u.length - 1][1], lo: u[0][0], loAt: at(u[0][1]), loI: u[0][1], climb: up[k], climbAt: at(k) }; })();
  let lab = -1; if (r.twice && reach) for (let i = Math.round(n * 0.2); i < n * 0.85; i += 1) if (r.s.use[i] !== null && Math.abs(i - reach.hiI) > 30 && Math.abs(i - reach.loI) > 30 && (lab < 0 || took[i] > took[lab])) lab = i;
  const taken = widest(r.s, big.up, big.top);
  return (<>
    <div className="f-wrap g-top">
      <Chart join={join} onHour={onHour} onPick={choose} picked={pick} outline={map.outline} states={map.states} regions={places} links={links} hours={hours} demand={demand} start={start} first={largest} home={story} story={null} other={null} listed={listed} doubt={doubt} two={two} apart={null} title={title} />
      <section className="g-table" aria-labelledby="g-t">
        <h2 id="g-t">Who makes it, who uses it</h2>
        <div className="g-cap"><p className="g-when">{when}, gigawatts</p></div>
        <ul className="g-key" aria-hidden="true">{SOURCES.filter((s) => NAMED.includes(s.id)).map((s) => <li key={s.id}><i style={{ background: s.fill }} />{s.name}</li>)}</ul>
        <table>
          <thead><tr><th scope="col">Region</th><th scope="col">Its mix</th><th scope="col">Makes</th><th scope="col">Uses<small className="c-ph">v. {Number(newest) - 1}</small></th><th scope="col" className="c-ch">v. {Number(newest) - 1}</th><th scope="col">Net sent</th><th scope="col">Gap</th></tr></thead>
          <tbody>{rows.map((x) => { const v = now(x, h); return <tr data-part={x.missing >= 24 || undefined} key={x.id} className={`${x.id === "US" ? "t-all" : ""}${x.id === pick ? " t-on" : ""}`}>
            <th scope="row">{x.id === "US" ? <button type="button" onClick={() => choose(x.id)}>{x.name}</button> : <><button type="button" onClick={() => choose(x.id)}>{x.name}</button>{odd(x)}<small>{x.missing < 24 ? x.who : <>{x.missing} hours missing<sup><a href="#note-3" aria-label="Note 3">3</a></sup></>}</small></>}</th>
            <td>{v.made === null ? <span className="t-none">not reported</span> : <><Bar by={v.by} /><span className="sr-only">{words(v.by)}</span></>}</td><td>{v.made === null ? "" : g1(v.made)}</td><td>{v.use === null ? "" : g1(v.use)}<small className="c-ph">{on25(x)}</small></td><td className="c-ch">{on25(x)}</td><td>{v.net === null ? "" : signed(v.net)}</td><td>{v.net === null || v.made === null || v.use === null ? "" : signed(v.made - v.use - v.net)}</td></tr>; })}</tbody>
        </table>
        <p className="f-src">Net sent: what crossed its borders outward, less what came in; a minus is power taken in. Gap: made, less used and sent; the three are reported separately. {doubt.length > 0 && <>&dagger; Its net and gap rest on a border whose two sides disagree.<sup><a href="#note-2" aria-label="Note 2">2</a></sup> </>}v. {Number(newest) - 1}: the week&rsquo;s use against the same week then; n/a where hours are missing.<sup><a href="#note-1" aria-label="Note 1">1</a></sup></p>
      </section>
    </div>

    <section className="f-wrap g-weeks" aria-labelledby="g-w">
      <header className="f-sec"><h2 id="g-w">The week in every region</h2><p>What each made, by source; the line is what it used. West to east; gigawatts, each on its own scale, Eastern time.<sup><a href="#note-3" aria-label="Note 3">3</a></sup></p><p className="g-clock" style={h === null ? { visibility: "hidden" } : undefined}><b>{when}</b><button type="button" onClick={() => bus.current?.rest()}>Average</button></p></header>
      {Key}
      <ol>{[whole, ...all].map((x) => <Small key={x.id} hours={hours} r={x} at={h} on={x.id === pick} seek={seek} pick={() => choose(x.id)} />)}<li className="g-end"><p>Press a region&rsquo;s name for its own week, its years and its borders.</p></li></ol>
    </section>

    <section className="f-fog g-one" id="region" ref={sect} aria-labelledby="g-r">
      <div className="f-wrap">
        <nav aria-label="One region at a time"><ul>{[whole, ...all].map((x) => <li key={x.id}><button type="button" aria-pressed={x.id === pick} onClick={() => choose(x.id, false)}>{x.name}</button></li>)}</ul></nav>
        <header><h2 id="g-r" className="f-head2">{r.head}</h2><p className="f-text">{r.deck}</p></header>
        <div className="r-week">
          <figure><figcaption><b>{r.name}, {span}</b><span>Gigawatts made, by source, and used. {r.id === "US" ? "Eastern time" : <>Days are the region&rsquo;s own</>}{ahead > 0 && `, ${["", "an hour", "two hours", "three hours"][ahead]} behind Eastern time`}{r.twice && ". Use is drawn twice: dashed as reported, solid with charging left out"}</span>{Clock}</figcaption>
            <div className="r-pic" role="slider" tabIndex={0} aria-label="Hour of the week" aria-valuemin={0} aria-valuemax={n - 1} aria-valuenow={h ?? 0} aria-valuetext={`${here}: ${q.made === null ? "not reported" : `${g1(q.made)} gigawatts made, ${words(q.by)}`}`} onKeyDown={keys} onPointerMove={(e) => { if (finger.along(e)) drag(e); }} onPointerDown={(e) => { finger.down(e); if (e.pointerType !== "touch") drag(e); }} onPointerUp={drag}>
              <svg viewBox="0 0 1000 300" preserveAspectRatio="none" aria-hidden="true">
                {big.bands.map((b) => <path key={b.id} d={b.d} fill={b.fill} />)}{big.below.map((b) => <path key={`u${b.id}`} d={b.d} fill={b.fill} />)}{big.gaps.map(([a, b]) => <rect key={a} x={big.X(a)} width={Math.max(2, big.X(b) - big.X(a))} y="0" height="300" className="w-gap" />)}
                {ticks.map((v) => <line key={v} x1="0" x2="1000" y1={big.Y(v)} y2={big.Y(v)} className={v ? "w-tick" : "w-zero"} />)}{days.map((d) => <line key={d.i} x1={big.X(d.i)} x2={big.X(d.i)} y1="0" y2="300" className="r-mid" />)}
                {r.twice ? <><path d={big.use} className="w-lean" /><path d={needD} className="w-use" /></> : <path d={big.use} className="w-use" />}{h !== null && <line x1={big.X(h)} x2={big.X(h)} y1="0" y2="300" className="w-at" />}
              </svg>
              <svg className="r-net r-rest" viewBox="0 0 1000 64" preserveAspectRatio="none" aria-hidden="true">{days.map((d) => <line key={d.i} x1={big.X(d.i)} x2={big.X(d.i)} y1="0" y2="64" className="r-mid" />)}<line x1="0" x2="1000" y1={rY(0)} y2={rY(0)} className="w-zero" /><path d={lean} className="w-use" />{h !== null && <line x1={big.X(h)} x2={big.X(h)} y1="0" y2="64" className="w-at" />}</svg>
              <b className="n-say n-rest">Use, less {r.twice && "charging, "}wind and sun, up to {g1(top3)}</b>
              <svg className="r-net" viewBox="0 0 1000 64" preserveAspectRatio="none" aria-hidden="true">{hours.map((_, i) => { let up = 0, dn = 0; return ties.map((t, k) => { const v = t.mw[i]; if (Math.abs(v) < 5) return null; const a = v > 0 ? up : dn, b = a + v; if (v > 0) up = b; else dn = b; return <rect key={`${i}-${k}`} x={((i - 0.5) / (n - 1)) * 1000} width={1000 / (n - 1) - 1} y={nY(Math.max(a, b))} height={Math.max(0.5, Math.abs(nY(a) - nY(b)))} style={{ fill: t.fill }} />; }); })}<line x1="0" x2="1000" y1={nY(0)} y2={nY(0)} className="w-zero" />{h !== null && <line x1={big.X(h)} x2={big.X(h)} y1="0" y2="64" className="w-at" />}</svg>
              <b className="n-say">{nHi >= 50 && nLo <= -50 ? "Sent out (above the line) or taken in" : nHi >= 50 ? "Sent out" : "Taken in"}, up to {g1(Math.max(nHi, -nLo))}</b>
              {ticks.map((v) => <i key={v} style={{ top: `calc(${(big.Y(v) / 300).toFixed(4)} * var(--tall))` }}>{v / 1000}</i>)}{big.gaps.filter(([a, b]) => b - a > 12).map(([a, b]) => <em key={a} style={{ left: `${big.X((a + b) / 2) / 10}%` }}>not reported</em>)}
              {late > 0 && <strong className="r-odd" style={{ width: `${big.X(late) / 10}%`, top: `calc(${(big.Y(r.over!.mw * 0.5) / 300).toFixed(4)} * var(--tall))` }}>To {local(hours[late], r.tz).day}: reported above what the one plant, {r.over!.plant}, can make<sup><a href="#note-5" aria-label="Note 5">5</a></sup></strong>}
              {reach && <><b className="r-dot" style={at3(reach.hiI, reach.hi)} /><b className="r-dot" style={at3(reach.loI, reach.lo)} />
                <strong className={`r-tag r-hi${r.twice ? " r-long" : ""}`} style={{ ...at3(reach.hiI, reach.hi), left: `clamp(var(--half), ${(big.X(reach.hiI) / 10).toFixed(2)}%, calc(100% - var(--half)))` }}>highest use{r.twice && <u>, charging left out</u>}: {g1(reach.hi)}</strong>
                <strong className="r-tag r-hi r-low" style={{ ...at3(reach.loI, reach.lo), left: `clamp(var(--half), ${(big.X(reach.loI) / 10).toFixed(2)}%, calc(100% - var(--half)))` }}>lowest: {g1(reach.lo)}</strong></>}
              {r.twice && lab >= 0 && took[lab] > 0.04 * big.top && <strong className="r-tag r-rep" style={at3(lab, r.s.use[lab]!)}>as reported, with charging</strong>}
              {r.id === "CAL" && (() => { const o = r.s.by.find((b) => b.id === "storage")!, st = o.mw.map((v, i) => (i < n * 0.6 || i > n * 0.92 ? -1 : v ?? -1)), k = st.indexOf(Math.max(...st)), under = sum(r.s.by.slice(0, r.s.by.indexOf(o)).map((b) => Math.max(0, b.mw[k] ?? 0))); return st[k] > 0.1 * big.top ? <strong className="r-in r-cell" style={{ left: `${big.X(k) / 10}%`, top: `calc(${(big.Y(under + st[k] / 2) / 300).toFixed(4)} * var(--tall))` }}>batteries</strong> : null; })()}
              {taken !== null && <strong className="r-in" style={{ left: `${big.X(taken) / 10}%`, top: `calc(${((big.Y(r.s.use[taken]!) + big.Y(big.up[taken])) / 600).toFixed(4)} * var(--tall))` }}>taken in</strong>}
              {days.slice(0, 7).map((d) => <span key={d.i} style={{ left: `${big.X(d.i) / 10}%` }}>{d.c.day.slice(0, 3)}<u> {d.c.day.slice(4)}</u></span>)}
            </div>
            <p className="f-src n-key">Across its borders, hour by hour:{ties.map((t) => <span key={t.name}><i style={{ background: t.fill }} />{t.name}</span>)}</p>
            {late > 0 && <p className="f-src r-late">Nuclear, to {local(hours[late], r.tz).day}: reported above what the one plant, {r.over!.plant}, can make.<sup><a href="#note-5" aria-label="Note 5">5</a></sup></p>}
          </figure>
          <table className="r-by"><caption>{h === null ? "What made it" : here}</caption><thead><tr><th scope="col">Source</th><th scope="col">GW</th><th scope="col">Share</th></tr></thead>
            <tbody>{(() => {
              const parts = [...q.by].reverse().flatMap((b) => { const x = r.s.by.find((x) => x.id === b.id)!, of = (a: (number | null)[]) => (h === null ? held(a) : held([a[h]])), v = of(x.mw), up = x.gave ? mean(of(x.gave)) : v.length ? mean(v.map((x) => Math.max(0, x))) : null, down = x.took ? -mean(of(x.took)) : v.length ? mean(v.map((x) => Math.min(0, x))) : 0; return [{ b, mw: up, taken: false }, ...(down <= -50 ? [{ b, mw: down, taken: true }] : [])]; }), t = sum(parts.map((x) => Math.max(0, x.mw ?? 0))) || 1;
              // the shares are rounded so that they add up to what they show: the largest remainders take the odd percents
              const pos = parts.filter((x) => !x.taken && (x.mw ?? 0) >= 50), raw = pos.map((x) => (100 * x.mw!) / t), fl = raw.map(Math.floor), pct = new Map(pos.map((x, i) => [x.b.id, fl[i]])); let left = Math.round(sum(raw)) - sum(fl);
              for (const i of raw.map((v, k) => [v - fl[k], k]).sort((a, b) => b[0] - a[0]).map((x) => x[1])) { if (left <= 0) break; pct.set(pos[i].b.id, fl[i] + 1); left -= 1; }
              return parts.filter((x) => x.mw === null || Math.abs(x.mw) >= 50).map(({ b, mw, taken }) =><tr key={b.id + taken} className={taken ? "b-took" : undefined}><th scope="row"><i style={{ background: b.fill }} />{taken ? "Taken to charge" : b.name}{r.cells && !taken && (b.id === "storage" || (b.id === "other" && r.id !== "US")) && <sup><a href="#note-4" aria-label="Note 4">4</a></sup>}</th><td>{mw === null ? "" : g1(mw).replace("-", "\u2212")}</td><td>{mw === null || taken ? "" : `${pct.get(b.id) ?? 0}%`}</td></tr>);
            })()}</tbody>
            <tfoot><tr><th scope="row">Made</th><td>{q.made === null ? "" : g1(q.made)}</td><td /></tr>{q.made !== null && q.net !== null && <tr className="b-net"><th scope="row">{q.net < 0 ? "Taken in, net" : "Sent out, net"}</th><td>{g1(Math.abs(q.net))}</td><td /></tr>}<tr><th scope="row">Used</th><td>{q.use === null ? "" : g1(q.use)}</td><td /></tr>{q.use !== null && r.twice && tookNow >= 50 && <tr className="b-net"><th scope="row">Used, charging left out<sup><a href="#note-1" aria-label="Note 1">1</a></sup></th><td>{g1(q.use - tookNow)}</td><td /></tr>}{q.use !== null && <tr className="b-net"><th scope="row">{r.twice ? "And less wind and sun" : "Used, less wind and sun"}</th><td>{g1(q.use - tookNow - wind)}</td><td /></tr>}{q.made !== null && q.net !== null && q.use !== null && Math.abs(q.made - q.net - q.use) >= 100 && <tr className="b-net"><td colSpan={3}>{r.twice ? <>The {g1(Math.abs(q.made - q.net - q.use))} between them is close to what its batteries took.</> :<>The reports differ by {g1(Math.abs(q.made - q.net - q.use))}.</>}<sup><a href="#note-1" aria-label="Note 1">1</a></sup></td></tr>}{h === null && reach && <><tr className="b-net b-first"><th scope="row">Highest hour<small>{reach.hiAt}{r.twice && ", charging left out"}</small></th><td>{g1(reach.hi)}</td><td /></tr><tr className="b-net"><th scope="row">Lowest hour<small>{reach.loAt}</small></th><td>{g1(reach.lo)}</td><td /></tr>{reach.climb > 0 && <tr className="b-net"><th scope="row">Fastest three-hour rise<small>less wind and sun, to {reach.climbAt.replace(/ (?=[ap]m)/, "\u00a0")}</small></th><td>{g1(reach.climb)}</td><td /></tr>}</>}</tfoot></table>
        </div>
        <div className="r-more">
          {r.id !== "US" && <figure className="r-years"><figcaption>What made its power each year<small>On top, the percent made without burning fuel</small></figcaption>
            <ol>{ys.map((y) => { const g = r.years[y].gwh, t = sum(NAMED.map((s) => Math.max(0, g[s] ?? 0))); return <li key={y}><b>{Math.round((100 * sum((["nuclear", "wind", "hydro", "solar"] as Src[]).map((s) => Math.max(0, g[s] ?? 0)))) / t)}{y === ys[0] && "%"}</b><i>{(["natural_gas", "coal", "solar", "hydro", "wind", "nuclear"] as Src[]).map((s) => <i key={s} style={{ height: `${(100 * Math.max(0, g[s] ?? 0)) / t}%`, background: SOURCES.find((x) => x.id === s)!.fill }} />)}</i><span>{y === "2019" ? y : `\u2019${y.slice(2)}`}{r.years[y].months < (y === newest ? 11 : 12) && "*"}</span></li>; })}</ol>
            {<p className="f-src">The fuels burned are on top. {newest} is to {MONTH[Number(r.day.month.slice(5)) - 1]}.{ys.some((y) => r.years[y].months < (y === newest ? 11 : 12)) && " *\u00a0Some months missing."}{r.over && r.over.years.length > 0 && ` ${r.over.years.join(", ")} is left out: the reports count ${r.over.plant} about twice.`}</p>}</figure>}
          <figure className="r-near"><figcaption>Its borders<small>Gigawatts sent, to the right, or taken, to the left</small></figcaption>
            <ol>{shown.map((x) => <li key={x.id}><span>{x.name}</span><i><i className={x.gw < 0 ? "n-in" : undefined} style={{ width: `${(50 * Math.abs(x.gw)) / wide}%` }} />{x.year[newest] !== undefined && <u style={{ left: `${50 + (50 * x.year[newest]) / wide}%` }} />}</i><b>{signed(1000 * x.gw)}</b></li>)}</ol>
            <p className="f-src">The upright mark is the average of {newest} so far.</p>
            {near.length < 5 && (() => { const all8 = Object.keys(useBy).concat(newest).filter((y, i, q) => q.indexOf(y) === i), span8 = [...new Set([...near.flatMap((x) => Object.keys(x.year)), ...all8])].filter((y) => y >= "2019").sort(), tall = Math.max(...near.flatMap((x) => span8.map((y) => Math.abs(x.year[y] ?? 0))), 0.1); return <div className="n-yrs"><h4>Each year&rsquo;s average<small>Sent stands on the line; taken hangs from it</small></h4>{near.filter((x) => span8.some((y) => Math.abs(x.year[y] ?? 0) >= 0.15)).map((x) => { const px = (v: number) => (30 * v) / tall, up = Math.max(1, px(Math.max(0, ...span8.map((y) => x.year[y] ?? 0)))), dn = px(Math.max(0, ...span8.map((y) => -(x.year[y] ?? 0))));
              return <div key={x.id}><span>{x.name}</span><i style={{ height: `${(up + dn).toFixed(1)}px`, ["--z" as string]: `${up.toFixed(1)}px` }}>{span8.map((y, k) => { const v = x.year[y]; return <i key={y} data-v={v !== undefined && (k === 0 || k === span8.length - 1) ? signed(1000 * v) : undefined} title={`${y}: ${v === undefined ? "no figure" : signed(1000 * v)}`} className={`${(v ?? 0) < 0 ? "n-in" : ""}${y === newest ? " n-now" : ""}`} style={{ height: v === undefined ? 0 : `${Math.max(1, px(Math.abs(v))).toFixed(1)}px`, ...((v ?? 0) < 0 ? { alignSelf: "flex-start", marginTop: `${up.toFixed(1)}px` } : { alignSelf: "flex-end", marginBottom: `${dn.toFixed(1)}px` }) }} />; })}</i></div>; })}<p><span>{span8[0]}</span><span>{newest}</span></p></div>; })()}</figure>
          {r.id !== "US" && <Days r={r} />}
          {r.id !== "US" && <figure className="r-high"><figcaption>Its use each year<small>Gigawatts: the average, dark; the highest hour, light</small></figcaption>
            <ol>{r.peaks.map(([y]) => { const v = peakBy[y][1], d = peakBy[y][2], a = useBy[y]; return <li key={y} title={`${Number(d.slice(8))} ${MONTH[Number(d.slice(5, 7)) - 1]} ${y}`} className={v === high ? "h-top" : undefined}><b>{v.toFixed(v < 100 ? 1 : 0)}</b><i style={{ height: `${(116 * v) / high}px` }}>{a !== undefined && <i style={{ height: `${(116 * a) / high}px` }}>{a.toFixed(a < 100 ? 1 : 0)}</i>}{a === undefined && <em>*</em>}</i><span>{y.slice(2) === "19" ? "2019" : `\u2019${y.slice(2)}`}</span></li>; })}</ol>
            <p className="f-src">Averages are January to November{r.peaks.some(([y]) => useBy[y] === undefined) && "; * a month of that year is missing, so no average"}.</p></figure>}
        </div>
        {r.bas.length > 0 && <p className="r-who"><b>Who reports it.</b> {r.bas.map((b) => b[1]).join("; ")}.</p>}
      </div>
    </section>
  </>);
}
