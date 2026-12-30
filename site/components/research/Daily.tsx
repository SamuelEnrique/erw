"use client";
// Energy Research Warehouse (ERW) site, session 12600 (chain 810): Research's one finding a day.
// Today's finding, full width, in the motion layout, playing by itself; under it the figure in one sentence, its
// table, its publisher, the day it was read and its data as a CSV; then the days before it, one card a day, newest
// first, each opening its finding in the same frame (the address keeps it, so the back button holds).
// The page hands this the approved findings only. The day's finding is chosen here by the date (lib/dailyrules.ts):
// no scheduled job moves the page to the next day. A day with none approved shows the newest approved one with its
// own date, never an empty frame.
// In the internal view the findings that wait for the owner's yes or no are read from /internal/research/queue and
// shown beside the approved ones, each marked "awaiting approval". A reviewer's browser is never sent them.
import { useEffect, useMemo, useState } from "react";
import { useInternal } from "@/components/Internal";
import { Stage } from "./motion/Stage";
import type { Finding } from "./motion/types";
import { fmt } from "./motion/draw";
import { HeadlineFigure } from "@/components/look";   // session 14000 (look B, the mockup "Research"): the finding's figure first
import { reuseLine } from "@/lib/reuse";
import { byNewest, csvOf, dayWords, pickDay, takenWords, todayPacific } from "@/lib/dailyrules";


const KEY = "finding";
/** A section's title, as components/tool/ToolPage.tsx's ToolSection writes it. */
const H2 = "mb-3 border-b border-rule pb-1 font-serif text-xl text-accent";
const readAddress = () => (typeof window === "undefined" ? "" : new URLSearchParams(window.location.search).get(KEY) ?? "");

/** session 14000 (look B, the mockup "Research"): the finding leads with its figure, as the mockup's 49.7 does: the
 *  chart's own latest value, written by the chart's own format (fmt), large in the cardinal serif; its first value and
 *  the one before the latest beside it; the finding's sentence under them. A chart with one row of values over time
 *  (columns, line, area, stairs) has such a figure; any other leads with its sentence alone. No figure is computed:
 *  each is a point of the finding's file, as the chart draws it. */
function Lead({ f }: { f: Finding }) {
  const c = f.chart;
  const pts = c.type === "columns" || c.type === "line" || c.type === "area" || c.type === "stairs" ? c.points : [];
  const last = pts.at(-1);
  if (!last || pts.length < 3) return <p className="daily-sentence daily-lead" data-daily-sentence="1">{f.sentence}</p>;
  const first = pts[0], prev = pts[pts.length - 2];
  return (
    <div className="daily-headline" data-daily-headline={f.id}>
      <HeadlineFigure label={f.title} value={fmt(last.value, c.fmt)} unit={`in ${last.label}`}
        secondary={[{ value: fmt(first.value, c.fmt), label: `in ${first.label}` }, { value: fmt(prev.value, c.fmt), label: `in ${prev.label}` }]}
        sentence={<span data-daily-sentence="1">{f.sentence}</span>} />
    </div>
  );
}

function Facts({ f }: { f: Finding }) {
  const href = `data:text/csv;charset=utf-8,${encodeURIComponent(csvOf(f))}`;
  return (
    <div className="daily-facts" data-daily-facts={f.id}>
      {/* session 14000 (look B, the mockup "Research"): the sentence leads the finding, over the chart (Lead) */}
      <dl className="daily-list">
        <div><dt>Table</dt><dd>{f.table.map((t, i) => <span key={t}>{i ? ", " : ""}<code>{t}</code></span>)}</dd></div>
        <div><dt>Publisher</dt><dd>{f.publisher}</dd></div>
        <div><dt>Read</dt><dd data-daily-taken={f.retrieved}><time dateTime={f.read}>{dayWords(f.read)}</time> from the warehouse; {takenWords(f)}</dd></div>
        <div><dt>Data</dt><dd><a href={href} download={f.csv.name} data-daily-csv={f.csv.name}>CSV, {f.csv.rows.length} rows</a></dd></div>
      </dl>
      {/* session 30074 (row AF7): the words Samuel approved on 22 December 2026 */}
      <p className="mb-2 text-sm text-muted" data-reuse={f.id}>{reuseLine([f.publisher])}</p>
      <details className="daily-values">
        <summary>The values as a table</summary>
        <div className="daily-values-frame">
          <table>
            <thead><tr>{f.csv.columns.map((c, i) => <th key={c} scope="col" className={i ? "num" : undefined}>{c.replace(/_/g, " ")}</th>)}</tr></thead>
            <tbody>
              {f.csv.rows.map((row, r) => (
                <tr key={r}>{row.map((v, i) => (i === 0 ? <th key={i} scope="row">{v}</th> : <td key={i} className="num">{typeof v === "number" ? fmt(v, { decimals: Number.isInteger(v) ? 0 : 2 }) : v ?? ""}</td>))}</tr>
              ))}
            </tbody>
          </table>
        </div>
      </details>
      {f.films?.length ? (
        <div className="daily-films" data-daily-films={f.films.length}>
          <p className="daily-films-title">The film of this finding, as posted {dayWords(f.films[0].posted)}</p>
          {f.films.map((m) => (
            <video key={m.src} src={m.src} poster={m.poster} controls preload="none" playsInline aria-label={`${f.title}: the film, ${m.shape}`} />
          ))}
        </div>
      ) : null}
    </div>
  );
}

export function Daily({ approved, built }: { approved: Finding[]; built: string }) {
  const internal = useInternal();
  const [today, setToday] = useState(built);          // the page as built; the browser chooses again once it is open
  const [asked, setAsked] = useState("");
  const [awaiting, setAwaiting] = useState<Finding[]>([]);

  useEffect(() => {
    const id = setTimeout(() => { setToday(todayPacific()); setAsked(readAddress()); }, 0);
    const back = () => setAsked(readAddress());
    window.addEventListener("popstate", back);
    return () => { clearTimeout(id); window.removeEventListener("popstate", back); };
  }, []);

  useEffect(() => {
    if (!internal) return;
    let live = true;
    fetch("/internal/research/queue", { cache: "no-store" })
      .then(async (r) => (r.ok ? ((await r.json()) as { awaiting: Finding[] }).awaiting : []))
      .then((list) => { if (live) setAwaiting(list); })
      .catch(() => { /* no answer: the approved findings alone */ });
    return () => { live = false; };
  }, [internal]);

  const waits = useMemo(() => new Set(internal ? awaiting.map((f) => f.id) : []), [internal, awaiting]);
  const all = useMemo(() => byNewest(internal ? [...approved, ...awaiting] : approved), [internal, approved, awaiting]);
  const ofDay = pickDay(all, today);
  const shown = all.find((f) => f.id === asked) ?? ofDay;
  const others = all.filter((f) => f.id !== shown?.id && (waits.has(f.id) || f.date <= today));

  const open = (f: Finding | null) => {
    const u = new URL(window.location.href);
    if (f && f.id !== ofDay?.id) u.searchParams.set(KEY, f.id); else u.searchParams.delete(KEY);
    u.hash = "finding";
    window.history.pushState(null, "", u.toString());
    setAsked(f && f.id !== ofDay?.id ? f.id : "");
    document.getElementById("finding")?.scrollIntoView({ block: "start" });
  };

  const isToday = shown !== null && shown !== undefined && shown.id === ofDay?.id && shown.date === today;
  const heading = !shown ? "Today's finding" : isToday ? "Today's finding" : `The finding of ${dayWords(shown.date)}`;
  if (!shown && !internal) return null;   // session 13503: a reader is never shown an empty frame; the library follows
  return (
    <>
      <section className="mb-10 daily-today" id="finding" aria-labelledby="finding-title" data-daily-shown={shown?.id ?? "none"} data-daily-today={today}>
        <h2 id="finding-title" className={H2}>{heading}</h2>
        {shown ? (
          <>
            <p className="daily-date" data-daily-date={shown.date}>
              <time dateTime={shown.date}>{dayWords(shown.date)}</time>
              <span className="daily-topic">{shown.topic}</span>
              {waits.has(shown.id) ? <strong className="daily-waits" data-daily-waits="1">Awaiting approval: only the internal view shows it</strong> : null}
              {shown.id !== ofDay?.id && ofDay ? <button type="button" className="daily-back" onClick={() => open(null)}>Back to {ofDay.date === today ? "today's finding" : "the newest finding"}</button> : null}
            </p>
            <Lead f={shown} />
            <Stage key={shown.id} f={shown} />
            <Facts f={shown} />
          </>
        ) : internal ? (
          // session 13503 (Samuel's word of 5 December 2026): the page sends a reader this part only with an approved
          // finding to show (app/research/page.tsx `daily`); the empty frame is the internal view's alone
          <p className="daily-none" data-daily-none="1">Internal view: nothing approved or waiting to show. A reviewer&apos;s page opens on the findings library.</p>
        ) : null}
      </section>

      {others.length ? (
        <section className="mb-10 daily-before" id="before" aria-labelledby="before-title" data-daily-before={others.length}>
          <h2 id="before-title" className={H2}>{internal && waits.size ? "The days before it, and the days that wait" : "The days before it"}</h2>
          <ol className="daily-cards">
            {others.map((f) => (
              <li key={f.id}>
                <a href={`?${KEY}=${f.id}#finding`} onClick={(e) => { e.preventDefault(); open(f); }} data-daily-card={f.id} data-daily-card-date={f.date}>
                  <span className="daily-thumb" aria-hidden="true"><Stage f={f} still bare /></span>
                  <span className="daily-card-date"><time dateTime={f.date}>{dayWords(f.date)}</time>{waits.has(f.id) ? <em data-daily-waits="1"> awaiting approval</em> : null}</span>
                  <span className="daily-card-title">{f.title}</span>
                  <span className="daily-card-topic">{f.topic}</span>
                </a>
              </li>
            ))}
          </ol>
        </section>
      ) : null}
    </>
  );
}
