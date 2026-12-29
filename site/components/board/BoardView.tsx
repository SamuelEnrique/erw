"use client";
// Energy Research Warehouse (ERW) site, session 132: the price board (/board), one page for every price held.
//
// The tables are dense on purpose: every row carries its latest value and date, the move over a day, a week, a month
// and a year, its 7-day and 30-day means, a trend line of its last 30 points that answers the mouse, and a bar placing
// the latest value in its one-year range. A click on a row opens the markets workbench beside the tables
// (components/board/Workbench.tsx); the row, the filters and the workbench's view are kept in the address. The page
// face carries no method: a number that is missing is a short placeholder with its reason on hover, and everything
// else is in the Method note (docs/methods/price_board.md).
// Session 168: before any row is clicked, the workbench's place holds a quiet empty panel (BenchPlaceholder): the same
// box the workbench takes, docked on the right on wide screens and above the tables on narrow ones, the faint outline of
// a chart drawn in SVG, and one line. A click on a row puts the workbench in that box, exactly as before.
import { Fragment, useCallback, useEffect, useMemo, useRef, useState, useSyncExternalStore, type ReactNode } from "react";
import { usePathname } from "next/navigation";
import { SiteLink } from "@/components/SiteLink";
import { Workbench } from "@/components/board/Workbench";
import { GroupFold, NumberTile, NumberTileGrid } from "@/components/tool/ToolPage";
import {
  FREQ_WORDS, MOVES, PLACEHOLDER, THRESHOLDS, windowWords, benchOf, benchQuery, closeAge, dateWords, extremeWords, fmt, gridExtremes, gridExtremesWords, headDate, weekStale, heldLines, heldNote, inputsWords, leadRow, nameTitle, noMove, pct, rangeExtremes, rowsOf, shortDate, shownMove, signed, sparkOf, topRows,
  type Bench, type BoardFile, type Group, type MoveKey, type Row, type WeekRow,
} from "@/lib/board";
// chain 1010, TAX-16: the oil spreads group says its cracks are gross, in its head and above its rows
import { CRACKS_CREDIT_COST, CRACKS_GROSS, CRACKS_GROSS_HEAD, CRACKS_GROUP } from "@/lib/board";

const METHOD = "/data/methods/price_board";
/** Session 10402 (chain 720): the columns a lean group's table does not have (the 7-day, 30-day and 12-month means, the
 *  30-day low to high, the one-year range). */
const LEAN_LESS = 5;
const PERCENT = (r: Row) => !r.formula && r.unit !== "USD/MWh" && r.unit !== "USD/MW-hour" && r.unit !== "percent";

/** The aside the workbench is docked in: on the right from the xl width, above the tables below it. One string, so the
 *  placeholder and the workbench take the same box (session 168). */
const BENCH_ASIDE = "min-w-0 max-xl:order-first xl:sticky xl:top-2 xl:max-h-[calc(100vh-1rem)] xl:self-start xl:overflow-y-auto";
const BENCH_GRID = "grid gap-4 xl:grid-cols-[minmax(0,1fr)_minmax(460px,42%)]";

/** Session 168: the workbench's place before a row is clicked: an empty panel with the outline of a chart (axes and
 *  three light grid lines, drawn, not a picture) and one small line. Its height is the workbench's own as it opens
 *  (the chart panel's 340 px with the header, the controls and the figures around it), so nothing moves on a click. */
function BenchPlaceholder() {
  return (
    <div className="relative flex h-[46rem] flex-col border border-rule bg-paper/30 p-3 text-sm xl:h-[calc(100vh-1rem)]" data-bench-placeholder="1">
      <p className="text-xs text-muted">Click any row to open the markets workbench here.</p>
      <svg aria-hidden="true" className="mt-3 w-full flex-1 text-rule" viewBox="0 0 400 240" preserveAspectRatio="none" data-outline="1">
        <g stroke="currentColor" strokeWidth="1" vectorEffect="non-scaling-stroke" fill="none">
          <line x1="34" y1="60" x2="392" y2="60" strokeDasharray="3 4" opacity="0.7" vectorEffect="non-scaling-stroke" />
          <line x1="34" y1="110" x2="392" y2="110" strokeDasharray="3 4" opacity="0.7" vectorEffect="non-scaling-stroke" />
          <line x1="34" y1="160" x2="392" y2="160" strokeDasharray="3 4" opacity="0.7" vectorEffect="non-scaling-stroke" />
          <polyline points="34,12 34,210 392,210" strokeWidth="1.5" vectorEffect="non-scaling-stroke" />
        </g>
      </svg>
    </div>
  );
}

/** The trend line (session 1609: the last 90 days of a daily row, a year of a weekly one, three years of a monthly or quarterly one;
 *  it was the last 30 points) that answers the mouse: the nearest point's value, date and series. */
function Spark({ row, top }: { row: Row; top?: boolean }) {
  const pts = useMemo(() => sparkOf(row), [row]);
  const [at, setAt] = useState<number | null>(null);
  if (pts.length < 2) return <span className="text-xs text-muted" title="A trend line needs two points held.">not held yet</span>;
  const W = 112, H = 26, pad = 3;
  const vs = pts.map((p) => p.v), lo = Math.min(...vs), hi = Math.max(...vs);
  const x = (i: number) => pad + (i * (W - 2 * pad)) / (pts.length - 1);
  const y = (v: number) => (hi === lo ? H / 2 : pad + ((hi - v) * (H - 2 * pad)) / (hi - lo));
  const p = at === null ? null : pts[at];
  return (
    <span className="relative inline-block align-middle" {...(top ? { "data-top-spark": row.id } : { "data-spark": row.id })}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} role="img" className="block"
        aria-label={`${row.label}, ${row.at}: last ${pts.length} ${FREQ_WORDS[row.freq]} values, ${fmt(pts[0].v, row.unit)} on ${dateWords(pts[0].t, row.freq)} to ${fmt(pts[pts.length - 1].v, row.unit)} on ${dateWords(pts[pts.length - 1].t, row.freq)}`}
        onMouseMove={(e) => { const b = e.currentTarget.getBoundingClientRect(); setAt(Math.max(0, Math.min(pts.length - 1, Math.round(((e.clientX - b.left - pad) / (b.width - 2 * pad)) * (pts.length - 1))))); }}
        onMouseLeave={() => setAt(null)}>
        {lo < 0 && hi > 0 ? <line x1={pad} x2={W - pad} y1={y(0)} y2={y(0)} stroke="var(--color-rule)" strokeWidth={1} /> : null}
        <polyline points={pts.map((q, i) => `${x(i).toFixed(1)},${y(q.v).toFixed(1)}`).join(" ")} fill="none" stroke="var(--color-accent)" strokeWidth={1.3} strokeLinejoin="round" />
        <circle cx={x(at ?? pts.length - 1)} cy={y((p ?? pts[pts.length - 1]).v)} r={2.2} fill="var(--color-accent)" />
        {at !== null ? <line x1={x(at)} x2={x(at)} y1={0} y2={H} stroke="var(--color-muted)" strokeWidth={0.6} /> : null}
      </svg>
      {p ? (
        <span role="tooltip" className="pointer-events-none absolute bottom-full right-0 z-20 mb-1 whitespace-nowrap border border-rule bg-white px-2 py-1 text-left text-xs leading-tight text-ink">
          <span className="block text-muted">{row.label}{row.at ? `, ${row.at}` : ""}</span>
          <span className="block"><strong>{fmt(p.v, row.unit)}</strong> {row.unit} on {dateWords(p.t, row.freq)}</span>
        </span>
      ) : null}
    </span>
  );
}

/** Where the latest value sits between the lowest and highest of its last 365 days. */
function RangeBar({ row }: { row: Row }) {
  const r = row.range;
  if (!r || r.pos === null) return <span className="text-xs text-muted" title="The one-year range is drawn once enough of the last 365 days are held.">not held yet</span>;
  const W = 84, x = 4 + r.pos * (W - 8);
  const words = `${row.label}${row.at ? `, ${row.at}` : ""}: ${fmt(row.last!.v, row.unit)} ${row.unit} on ${dateWords(row.last!.t, row.freq)}, between ${fmt(r.lo, row.unit)} and ${fmt(r.hi, row.unit)} over the ${r.n} values held of the last 365 days`;
  return (
    <span className="inline-flex items-center gap-1.5 whitespace-nowrap" title={words} data-range={row.id}>
      <span className="text-xs text-muted" data-n={`${row.id}|lo`}>{fmt(r.lo, row.unit)}</span>
      <svg viewBox={`0 0 ${W} 12`} width={W} height={12} role="img" aria-label={words}>
        <line x1={4} x2={W - 4} y1={6} y2={6} stroke="var(--color-rule)" strokeWidth={3} strokeLinecap="round" />
        <circle cx={x} cy={6} r={3.6} fill="var(--color-accent)" stroke="var(--color-surface)" strokeWidth={1.2} />
      </svg>
      <span className="text-xs text-muted" data-n={`${row.id}|hi`}>{fmt(r.hi, row.unit)}</span>
    </span>
  );
}

/** The futures curve beside a spot row. No free source publishes contracts 1 to 4 today: the shape is greyed. */
function Curve({ row }: { row: Row }) {
  if (!row.curve) return null;
  return (
    <span className="inline-flex items-center gap-1 whitespace-nowrap text-xs text-muted" title={row.curve.note} data-curve={row.id}>
      <svg viewBox="0 0 44 14" width={44} height={14} aria-hidden="true">
        <polyline points="3,10 15,7 28,5.5 41,4.5" fill="none" stroke="var(--color-rule)" strokeWidth={1.4} strokeDasharray="3 2" />
        {[3, 15, 28, 41].map((cx, i) => <circle key={cx} cx={cx} cy={[10, 7, 5.5, 4.5][i]} r={1.6} fill="var(--color-surface)" stroke="var(--color-rule)" />)}
      </svg>
      {PLACEHOLDER[row.curve.status as "licensed"]}
    </span>
  );
}

/** Session 1613: the trailing twelve-month mean, and the latest less it; blank on a stale row. */
function Avg365Cell({ row, built }: { row: Row; built: string }) {
  const a = row.avg365;
  if (!a) return <span className="text-xs text-muted" title="A twelve-month mean is drawn once enough of the last 365 days are held, as the one-year range is.">not held yet</span>;
  if (closeAge(row, built)?.stale) return <span className="text-xs text-muted" title={`Not shown: the series is stale (${closeAge(row, built)!.words}).`}>stale</span>;
  return (
    <span title={`the mean of the ${a.n} values held in the 365 days to ${dateWords(row.last!.t, row.freq)}; the latest is ${signed(a.ch, row.unit)} ${row.unit} from it`} data-avg365={row.id}>
      <span data-n={`${row.id}|avg365`}>{fmt(a.v, row.unit)}</span> <span className="text-muted" data-n={`${row.id}|vs365`}>{signed(a.ch, row.unit)}</span>
    </span>
  );
}

/** Session 1611: the latest complete day's highest and lowest hour, with their local times; blank on a stale row. */
function ExtCell({ row, built }: { row: Row; built: string }) {
  const e = row.ext;
  // session 1620 (the second read): a monthly row (the node basis) has no hours; it says its step, as the 7-day cell does
  if (!e && row.freq !== "D") return <span className="text-xs text-muted" title={`A ${FREQ_WORDS[row.freq]} series has no day's hours.`}>{FREQ_WORDS[row.freq]}</span>;
  if (!e) return <span className="text-xs text-muted" title="The day's hours are not held for this row.">not held yet</span>;
  if (closeAge(row, built)?.stale) return <span className="text-xs text-muted" title={`Not shown: the series is stale (${closeAge(row, built)!.words}).`}>stale</span>;
  return (
    <span title={extremeWords(row) ?? undefined} data-ext={row.id}>
      <span data-n={`${row.id}|ext|hi`}>{fmt(e.hi.v, row.unit)}</span> <span className="text-muted">{e.hi.local}</span>
      {" / "}<span data-n={`${row.id}|ext|lo`}>{fmt(e.lo.v, row.unit)}</span> <span className="text-muted">{e.lo.local}</span>
      {(["w", "m"] as const).map((k) => {
        const x = e[k];
        if (!x) return null;
        // session 1612: the week and the month, each its peak hour and its hours above 100, 250 and 1,000
        return (
          <span key={k} className="block text-muted" title={windowWords(row, k) ?? undefined} data-ext-window={`${row.id}|${k}`}>
            {k === "w" ? "7d" : "30d"} <span className="text-ink" data-n={`${row.id}|ext|${k}|peak`}>{fmt(x.peak.v, row.unit)}</span>{", h>"}
            {THRESHOLDS.map((n, i) => <Fragment key={n}>{i ? "/" : ""}<span data-n={`${row.id}|ext|${k}|${n}`}>{x.above[n]}</span></Fragment>)}
          </span>
        );
      })}
    </span>
  );
}

function MoveCell({ row, k, built }: { row: Row; k: MoveKey; built: string }) {
  // session 1608: a stale row's moves are blank, with its status (lib/board.ts, shownMove)
  if (row.moves?.[k] && closeAge(row, built)?.stale) {
    return <span className="text-xs text-muted" title={`Not shown: the series is stale (${closeAge(row, built)!.words}).`}>stale</span>;
  }
  const m = shownMove(row, k, built);
  if (!m) {
    return noMove(row.freq, k)
      ? <span className="text-xs text-muted" title={`A ${FREQ_WORDS[row.freq]} series has no move over a ${k === "d" ? "day" : "week"}.`}>{FREQ_WORDS[row.freq]}</span>
      : <span className="text-xs text-muted" title="The value this move is measured from is not held.">not held yet</span>;
  }
  const cls = m.ch > 0 ? "text-up" : m.ch < 0 ? "text-down" : "";
  return (
    <span className={`whitespace-nowrap ${cls}`} title={`against ${fmt(m.v, row.unit)} ${row.unit} on ${dateWords(m.t, row.freq)}`}>
      <span data-n={`${row.id}|${k}`}>{signed(m.ch, row.unit)}</span>
      {m.pct !== null && PERCENT(row) ? <span className="ml-1 text-xs text-muted">{pct(m.pct)}</span> : null}
    </span>
  );
}

// Session 412 (the accessibility pass, docs/reviews/accessibility-2026-10-20.md): a row that opens the workbench was a
// table row made a stop of the keyboard (tabindex 0, aria-selected), which a screen reader announces as a row with no
// role to press (AccessLint, 218 rows of /board). The row's name is now a button, the stop of the keyboard, pressed while
// its series is in the workbench; a click anywhere on the row still opens it (the button's click reaches the row).
function PriceRow({ row, group, open, onOpen, file, hidden, domId }: { row: Row; group: Group; open: boolean; onOpen: (id: string) => void; file: BoardFile; hidden?: boolean; domId?: string }) {
  const words = (
    <span className={row.status === "ok" ? "text-ink" : "text-muted"} title={nameTitle(row, file.sources)}>
      {/* session 7538 (the board read, row 10): the mark said nothing of itself; its hover says what it is */}
      {row.label}{row.formula ? <sup className="ml-0.5 text-xs text-muted" title="A formula of other rows of the board: the formula is in the name's hover." data-formula-mark={row.id}>f</sup> : null}
    </span>
  );
  const name = (
    <th scope="row" className="whitespace-nowrap py-1 pl-2 pr-3 text-left font-normal">
      {row.status === "ok" ? <button type="button" aria-pressed={open} data-row-open={row.id} className="text-left">{words}</button> : words}
      {row.at ? <span className="ml-1.5 text-xs text-muted">{row.at}</span> : null}
      {row.link ? <span className="ml-1.5 text-xs" onClick={(e) => e.stopPropagation()} data-row-link={row.id}><SiteLink href={row.link.href}>{row.link.words}</SiteLink></span> : null}
    </th>
  );
  const cols = 8 + MOVES.length + (group.curve ? 1 : 0) + (group.extremes ? 1 : 0);   // session 1608: the moves are MOVES; 1611: the day's extremes; 1613: the 12-month mean
  // session 10402 (chain 720): a lean group's row has the latest value, its date, the moves and the trend, and no other
  // cell (five columns fewer); a row with a page of its own (`open`) says where its name's button goes
  const lean = !!group.lean;
  if (row.status !== "ok") {
    return (
      <tr className="border-b border-rule/70" data-row={row.id} data-status={row.status} hidden={hidden} id={domId}>
        {name}
        <td colSpan={cols - (lean ? LEAN_LESS : 0)} className="py-1 pr-2 text-left text-xs italic text-muted"><span title={row.note} className="cursor-help border-b border-dotted border-muted">{PLACEHOLDER[row.status]}</span></td>
      </tr>
    );
  }
  const last = row.last!;
  // session 1116: the close's age in its tip, and "stale" past the method's threshold (lib/board.ts, closeAge)
  const age = closeAge(row, file.built);
  return (
    <tr className={`cursor-pointer border-b border-rule/70 hover:bg-paper ${open ? "bg-paper outline outline-1 -outline-offset-1 outline-accent" : ""}`} data-row={row.id}
      {...(row.open ? { "data-row-href": row.open, title: "Opens this series on the energy equities page" } : {})}
      onClick={() => onOpen(row.id)}>
      {name}
      <td className="py-1 pr-3 text-right font-semibold" title={inputsWords(row) ?? undefined} {...(row.inputs ? { "data-inputs": row.id } : {})}><span data-n={`${row.id}|last`}>{fmt(last.v, row.unit)}</span><span className="ml-1 text-xs font-normal text-muted">{row.unit}</span></td>
      <td className="whitespace-nowrap py-1 pr-3 text-right text-xs text-muted" title={`${dateWords(last.t, row.freq)}${row.freq !== "D" ? `, a ${FREQ_WORDS[row.freq]} series` : ""}${age ? `: ${age.words}` : ""}`}
        {...(age?.stale ? { "data-stale": row.id } : {})}>
        {shortDate(last.t, row.freq)}{row.freq !== "D" ? <span className="ml-1 border border-rule px-0.5 text-xs">{FREQ_WORDS[row.freq]}</span> : null}
        {age?.stale ? <span className="ml-1 border border-accent px-0.5 text-xs text-accent">stale</span> : null}
      </td>
      {MOVES.map(([k]) => <td key={k} className="py-1 pr-3 text-right text-xs"><MoveCell row={row} k={k} built={file.built} /></td>)}
      {lean ? <td className="py-0.5 pr-3 text-right" onClick={(e) => e.stopPropagation()}><Spark row={row} /></td> : <>
      <td className="py-1 pr-3 text-right text-xs">{row.avg7 ? <span title={`the mean of the ${row.avg7.n} values held in the 7 days to ${dateWords(last.t)}`} data-n={`${row.id}|avg7`}>{fmt(row.avg7.v, row.unit)}</span> : <span className="text-xs text-muted" title={`A ${FREQ_WORDS[row.freq]} series has no 7-day mean.`}>{FREQ_WORDS[row.freq]}</span>}</td>
      <td className="py-1 pr-3 text-right text-xs">{row.avg30 ? <span title={`the mean of the ${row.avg30.n} values held in the 30 days to ${dateWords(last.t)}`} data-n={`${row.id}|avg30`}>{fmt(row.avg30.v, row.unit)}</span> : <span className="text-xs text-muted" title={`A ${FREQ_WORDS[row.freq]} series has no 30-day mean.`}>{FREQ_WORDS[row.freq]}</span>}</td>
      <td className="whitespace-nowrap py-1 pr-3 text-right text-xs"><Avg365Cell row={row} built={file.built} /></td>
      {/* session 1883 (audit row 43): a row with no 30-day low and high says its step, as the 7-day cell does; the cell was
          empty on every weekly, monthly and quarterly row, and its column collapsed with its header in five lines */}
      <td className="whitespace-nowrap py-1 pr-3 text-right text-xs text-muted">{row.lo30 !== undefined ? <span title="the lowest and highest value of the last 30 days">{fmt(row.lo30, row.unit)} to {fmt(row.hi30!, row.unit)}</span> : row.freq && row.freq !== "D" ? <span title={`A ${FREQ_WORDS[row.freq]} series has no 30-day low and high.`} data-lo30-step={row.id}>{FREQ_WORDS[row.freq]}</span> : <span title="The last 30 days' lowest and highest values are not held for this row.">not held yet</span>}</td>
      <td className="py-0.5 pr-3 text-right" onClick={(e) => e.stopPropagation()}><Spark row={row} /></td>
      <td className="py-1 pr-2 text-right"><RangeBar row={row} /></td>
      </>}
      {group.curve ? <td className="py-1 pr-2 text-left"><Curve row={row} /></td> : null}
      {group.extremes ? <td className="whitespace-nowrap py-1 pr-2 text-right text-xs"><ExtCell row={row} built={file.built} /></td> : null}
    </tr>
  );
}

function GroupTable({ file, group, chosen, pick, open, onOpen, unfolded, fold }: { file: BoardFile; group: Group; chosen: Record<string, string>; pick: (key: string, v: string) => void; open: string | null; onOpen: (id: string) => void; unfolded: boolean; fold: (open: boolean) => void }) {
  const rows = rowsOf(file, group, chosen);
  const lead = leadRow(file, group);
  // session 1883 (audit row 42): a closed group's head prints "stale" beside its date, as the row and the top block's tile
  // do; a stale number is never shown as current
  const leadAge = lead ? closeAge(lead, file.built) : null;
  // session 1193: the public rows first, then one line for each grid held for a license (its count, the hold's words),
  // its rows' names behind a toggle; the held rows stay in the page, blank, as they were (lib/board.ts, heldLines)
  const { shown, held } = heldLines(rows);
  const [named, setNamed] = useState<Record<string, boolean>>({});
  const cols = 8 + MOVES.length + (group.curve ? 1 : 0) + (group.extremes ? 1 : 0);   // session 1608: the moves are MOVES; 1611: the day's extremes; 1613: the 12-month mean
  // session 10402 (chain 720): a lean group (the energy equities) has the latest value, its date, the moves and the trend
  const span = cols - (group.lean ? LEAN_LESS : 0);
  return (
    <section id={group.id} className="scroll-mt-4" aria-label={group.title} data-group={group.id}>
      <GroupFold title={group.title} open={unfolded} onToggle={fold} meta={<>
        <span data-count={group.id}>{rows.length} {rows.length === 1 ? "row" : "rows"}</span>
        {lead ? <span className="ml-4" data-lead={group.id}>{lead.label}{lead.at ? `, ${lead.at}` : ""}: <span className="font-mono text-ink" data-n={`fold|${group.id}|last`}>{fmt(lead.last!.v, lead.unit)}</span> {lead.unit}, {shortDate(lead.last!.t, lead.freq)}{leadAge?.stale ? <span className="ml-1 border border-accent px-0.5 text-xs text-accent" title={leadAge.words} data-lead-stale={group.id}>stale</span> : null}</span> : null}
        {group.id === CRACKS_GROUP ? <span className="ml-4" data-gross-head="1">{CRACKS_GROSS_HEAD}</span> : null}
      </>}>
      {group.id === CRACKS_GROUP ? <p className="mb-2 max-w-3xl text-sm" data-gross="1">{CRACKS_GROSS}{CRACKS_CREDIT_COST
        ? <> At <a href={CRACKS_CREDIT_COST.url} className="text-ink underline">{CRACKS_CREDIT_COST.who}</a>&apos;s prices of {dateWords(CRACKS_CREDIT_COST.day)} that was about USD {CRACKS_CREDIT_COST.usdPerBarrel} a barrel.</> : null}</p> : null}
      {group.filters.length ? <div className="mb-2 flex flex-wrap items-baseline gap-x-4 gap-y-1">
        {group.filters.map((f) => (
          <span key={f.key} className="flex flex-wrap items-center gap-1 text-xs" role="group" aria-label={f.label}>
            <span className="text-muted">{f.label}</span>
            {f.options.map(([v, label]) => {
              const on = (chosen[f.key] ?? f.default) === v;
              return <button key={v} type="button" aria-pressed={on} onClick={() => pick(f.key, v)} data-filter={`${group.id}.${f.key}.${v}`}
                className={`border px-1.5 py-px ${on ? "border-accent bg-accent text-white" : "border-rule bg-white text-ink hover:border-accent"}`}>{label}</button>;
            })}
          </span>
        ))}
      </div> : null}
      {/* session 1883 (audit row 41): the box is the containing block of the held line's screen-reader words (an
          absolutely placed sr-only span), so they are clipped by it; they widened the page to 521 px at 390 */}
      <div className="relative overflow-x-auto">
        <table className={`w-full ${group.lean ? "min-w-[820px]" : "min-w-[1180px]"} border-collapse text-sm tabular-nums`} data-dense="1" {...(group.lean ? { "data-lean": group.id } : {})}>
          <thead>
            <tr className="border-b border-rule text-xs text-muted">
              <th className="py-1 pl-2 text-left font-normal">{group.lean ? "Series" : "Price"}</th>
              <th className="pr-3 text-right font-normal">Latest</th>
              <th className="pr-3 text-right font-normal">Its date</th>
              {MOVES.map(([k, n]) => <th key={k} className="pr-3 text-right font-normal">{n}</th>)}
              {group.lean ? null : <th className="pr-3 text-right font-normal">7-day avg</th>}
              {group.lean ? null : <th className="pr-3 text-right font-normal">30-day avg</th>}
              {group.lean ? null : <th className="pr-3 text-right font-normal" title="The mean of the values held in the 365 days ending on the latest, and the latest less it">12-month avg</th>}
              {group.lean ? null : <th className="pr-3 text-right font-normal">30-day low to high</th>}
              <th className="pr-3 text-right font-normal" title="The last 90 days of a daily row, a year of a weekly one, three years of a monthly or quarterly one">Trend</th>
              {group.lean ? null : <th className="pr-2 text-right font-normal">One-year range</th>}
              {group.curve ? <th className="pr-2 text-left font-normal">Futures 1 to 4</th> : null}
              {group.extremes ? <th className="pr-2 text-right font-normal" title="The latest complete day's highest and lowest hour, each with the hour it began in the grid's local time; under them the last 7 and 30 days' peak hour and the hours above 100, 250 and 1,000 USD/MWh (h>100/250/1000)">Day&apos;s high / low</th> : null}
            </tr>
          </thead>
          <tbody>
            {shown.map((r) => <PriceRow key={r.id} row={r} group={group} open={open === r.id} onOpen={onOpen} file={file} />)}
            {held.map(({ grid, rows: hs }) => {
              const id = `held-${group.id}-${grid.toLowerCase().replace(/[^a-z0-9]+/g, "")}`;
              return (
                <Fragment key={grid}>
                  <tr className="border-b border-rule/70" data-held-line={`${group.id}|${grid}`} data-held-count={hs.length}>
                    <th scope="row" className="whitespace-nowrap py-1 pl-2 pr-3 text-left font-normal text-muted">{grid}: {hs.length} {hs.length === 1 ? "row" : "rows"}</th>
                    <td colSpan={span} className="py-1 pr-2 text-left text-xs text-muted">
                      <span className="italic"><span title={heldNote(grid)} className="cursor-help border-b border-dotted border-muted">{PLACEHOLDER.license}</span><span className="sr-only">: {heldNote(grid)}</span></span>
                      <button type="button" aria-expanded={!!named[grid]} aria-controls={hs.map((r) => `${id}-${r.id}`).join(" ")} data-held-toggle={`${group.id}|${grid}`}
                        onClick={() => setNamed((n) => ({ ...n, [grid]: !n[grid] }))} className="ml-3 border border-rule bg-white px-1.5 py-px not-italic text-ink hover:border-accent">
                        {named[grid] ? "Hide the rows' names" : "Show the rows' names"}
                      </button>
                    </td>
                  </tr>
                  {hs.map((r) => <PriceRow key={r.id} domId={`${id}-${r.id}`} row={r} group={group} open={false} onOpen={onOpen} file={file} hidden={!named[grid]} />)}
                </Fragment>
              );
            })}
          </tbody>
        </table>
      </div>
      </GroupFold>
    </section>
  );
}

const WEEK_COLS: [string, string][] = [["da_mean_usd", "Day-ahead"], ["da_onpeak_mean_usd", "On-peak DA"], ["da_offpeak_mean_usd", "Off-peak DA"], ["da_rt_spread_mean_usd", "RT minus DA"], ["implied_heat_rate", "Heat rate"]];
const two = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
// session 10206 (docs/reviews/board-model-audit-2026-11-26.md, finding 3): the week's on-peak and off-peak take
// trader_view.md's block, Monday to Friday in every grid (CAISO's Saturdays off-peak), not the on-peak group's CAISO
// Monday to Saturday; the on-peak week is the latest 7 weekdays that hold one, so it can run over 9 calendar days
const WEEK_HEAD_TITLES: Record<string, string> = {
  da_onpeak_mean_usd: "The mean of the on-peak means of the latest 7 weekdays that hold one (hours ending 7 to 22 local, Monday to Friday, NERC holidays off), so the 7 run over 9 calendar days, or 10 or more when a NERC holiday falls among them (Thanksgiving week: 18 to 27 November 2026). Monday to Friday in every grid, CAISO included, where the group \"Power, on-peak and off-peak\" takes Monday to Saturday.",
  da_offpeak_mean_usd: "The mean of every off-peak hour of the latest 7 days, each hour counted once: every hour outside the on-peak block, the whole day on weekends and NERC holidays. CAISO's Saturdays are off-peak here and on-peak in the group \"Power, on-peak and off-peak\".",
};
const weekWords = (k: string, end: string, ch: boolean) => k === "da_onpeak_mean_usd"
  ? `the latest 7 weekdays with an on-peak mean, to ${dateWords(end)}${ch ? "; the change is on the 7 such weekdays before" : ""}`
  // session 11411 (docs/reviews/board-model-audit-2026-11-28.md, finding 1): the 7 days are the latest 7 the grid's trader
  // table holds the measure on (build_week, days_of), and the change is on the 7 such days before: a day missing there
  // stretches either over more calendar days (ERCOT's 16 November on the file of 28 November: 12 to 19 November)
  : `the latest 7 days the grid's trader table holds this measure on, to ${dateWords(end)} (more than 7 calendar days when a day is missing there)${ch ? "; the change is on the 7 such days before, not always the 7 calendar days before" : ""}`;

/** The week by hub, as the markets page had it: the week's means with their change on the week before, the largest
 *  real-time premium, the hours real time ran 50 above day-ahead, and 30-day volatility. */
function WeekTable({ file, grid, pick, onOpen, unfolded, fold }: { file: BoardFile; grid: string; pick: (v: string) => void; onOpen: (id: string) => void; unfolded: boolean; fold: (open: boolean) => void }) {
  const grids = [...new Set(file.week.map((w) => w.grid))];
  const rows = file.week.filter((w) => grid === "all" || w.grid === grid);
  // docs/reviews/trader-model-audit-2026-11-26.md, finding 1, and Samuel's ruling of 30 November 2026: trader_view.py reads
  // SPP's real time as every grid's, so an empty SPP cell has the reason every grid's has
  const cell = (w: WeekRow, k: string) => {
    const m = w.means[k];
    if (!m) return <span className="text-xs text-muted" title="A week's mean needs the measure on all 7 days.">not held yet</span>;
    // session 11411 (docs/reviews/board-model-audit-2026-11-28.md, finding 3): a week whose end is past a market's 3 days
    // is marked stale by the rule its volatility cell, the strip and the rows already follow (weekStale); the heat rate's
    // week ended 7 days before the build on the file of 28 November, unmarked beside the spark group's stale heat rows
    const st = weekStale(m.end, file.built);
    return <span title={`${weekWords(k, m.end, m.ch !== null)}${st ? `. ${st}` : ""}`}><span data-n={`week|${w.hub}|${k}`}>{two(m.v)}</span>{m.ch !== null ? <span className={`ml-1 text-xs ${m.ch > 0 ? "text-up" : m.ch < 0 ? "text-down" : "text-muted"}`}>{m.ch > 0 ? "+" : m.ch < 0 ? "−" : ""}{two(Math.abs(m.ch))}</span> : null}{st ? <span className="ml-1 border border-accent px-0.5 text-xs text-accent" data-week-mean-stale={`${w.hub}|${k}`}>stale</span> : null}</span>;
  };
  return (
    <section id="week" className="scroll-mt-4" aria-label="The week, by hub" data-group="week">
      <GroupFold title="The week, by hub" open={unfolded} onToggle={fold} meta={<span>{rows.length} rows</span>}>
      <div className="mb-2 flex flex-wrap items-baseline gap-x-4 gap-y-1">
        <span className="flex flex-wrap items-center gap-1 text-xs" role="group" aria-label="Grid">
          <span className="text-muted">Grid</span>
          {["all", ...grids].map((g) => <button key={g} type="button" aria-pressed={grid === g} onClick={() => pick(g)} className={`border px-1.5 py-px ${grid === g ? "border-accent bg-accent text-white" : "border-rule bg-white text-ink hover:border-accent"}`}>{g === "all" ? "All grids" : g}</button>)}
        </span>
      </div>
      <div className="overflow-x-auto">
        <table className="w-full min-w-[980px] border-collapse text-sm tabular-nums" data-dense="1">
          <thead>
            <tr className="border-b border-rule text-xs text-muted">
              <th className="py-1 pl-2 text-left font-normal">Hub or zone</th>
              <th className="pr-3 text-right font-normal">Day-ahead, latest</th>
              {/* session 7538 (the board read, row 8): "RT minus DA" is real time less day-ahead, the opposite sign of the group
                  "Day-ahead minus real time, by hub" above, whose 7-day avg is this figure with its sign turned */}
              {WEEK_COLS.map(([k, n]) => <th key={k} className="pr-3 text-right font-normal" {...(k === "da_rt_spread_mean_usd" ? { title: "Real time less day-ahead: the mean of the week's 7 daily differences, the real-time daily mean less the day-ahead daily mean, on the latest 7 days the grid's trader table holds both (it reads the operator's current price tables only). The group \"Day-ahead minus real time, by hub\" takes the other order and the days its own rows hold in the 7 calendar days, so its 7-day avg is this figure with its sign turned only when the two hold the same 7 days.", "data-week-sign": "1" } : WEEK_HEAD_TITLES[k] ? { title: WEEK_HEAD_TITLES[k], "data-week-peak": k } : {})}>{n}, week</th>)}
              <th className="pr-3 text-right font-normal">Largest RT minus DA</th>
              <th className="pr-3 text-right font-normal" data-week-head="hours50" title="The week's hours in which the hour's real-time price ran more than 50 USD/MWh above its day-ahead price. A 15-minute market's hour is the mean of its four 15-minute prices, so a 15-minute spike the hour's mean hides is not counted.">Hours RT over DA + 50</th>
              {/* session 10209 (docs/reviews/trader-model-audit-2026-11-26.md, finding 4): what the two heads measure */}
              <th className="pr-2 text-right font-normal" data-week-head="vol" title="The sample standard deviation of the 30 day-over-day changes in the day-ahead daily mean, over the 31 days to the date shown, in USD/MWh: not annualized and not a percent (prices can be zero or negative, so no log returns are taken). It needs all 31 days, so one missing day leaves the last one standing, marked stale, for the 31 days after.">30-day volatility</th>
            </tr>
          </thead>
          <tbody>
            {rows.map((w) => (
              <tr key={w.hub} className="cursor-pointer border-b border-rule/70 hover:bg-paper" onClick={() => onOpen(`${w.hub}-da`)}>
                <th scope="row" className="py-1 pl-2 pr-3 text-left font-normal"><button type="button" data-row-open={`${w.hub}-da`} className="text-left"><span title={`Code: ${w.code}`}>{w.label}</span></button></th>
                <td className="pr-3 text-right">{w.last_da ? <span title={dateWords(w.last_da.t)}><span data-n={`week|${w.hub}|last`}>{two(w.last_da.v)}</span><span className="ml-1 text-xs text-muted">{shortDate(w.last_da.t)}</span></span> : <span className="text-xs text-muted">not held yet</span>}</td>
                {WEEK_COLS.map(([k]) => <td key={k} className="pr-3 text-right">{cell(w, k)}</td>)}
                <td className="pr-3 text-right">{w.max_spread ? <span title={`${dateWords(w.max_spread.start)} to ${dateWords(w.max_spread.end)}`}>{two(w.max_spread.v)}</span> : <span className="text-xs text-muted" title="Needs a real-time price on each of the week's 7 days.">not held yet</span>}</td>
                <td className="pr-3 text-right">{w.hours50 ? <span title={`${dateWords(w.hours50.start)} to ${dateWords(w.hours50.end)}`}>{w.hours50.v.toLocaleString("en-US")}</span> : <span className="text-xs text-muted" title="Needs a real-time price on each of the week's 7 days.">not held yet</span>}</td>
                {/* session 7538 (the board read, row 9): a volatility measured days before the build is marked stale, as a row is
                    (ERCOT's stopped on 6 November, two day-ahead days short, and read as current) */}
                <td className="whitespace-nowrap pr-2 text-right">{w.vol ? <span title={`as of ${dateWords(w.vol.t)}${weekStale(w.vol.t, file.built) ? `: ${weekStale(w.vol.t, file.built)}` : ""}`}>{two(w.vol.v)}{weekStale(w.vol.t, file.built) ? <span className="ml-1 border border-accent px-0.5 text-xs text-accent" data-week-stale={`${w.hub}|vol`}>stale</span> : null}</span> : <span className="text-xs text-muted" title="Needs 31 days of day-ahead prices.">not held yet</span>}</td>
              </tr>
            ))}
            {/* session 1116: a grid held for a license on the day is one line, as MISO's and PJM's are (lib/board.ts, holdRows) */}
            {(file.held ?? []).filter((g) => grid === "all" || grid === g).map((g) => <tr key={g} className="border-b border-rule/70" data-held-grid={g}><th scope="row" className="py-1 pl-2 pr-3 text-left font-normal text-muted">{g} hubs</th><td colSpan={8} className="text-left text-xs italic text-muted"><span className="cursor-help border-b border-dotted border-muted" title={heldNote(g)}>{PLACEHOLDER.license}</span></td></tr>)}
            {(grid === "all" || grid === "MISO") ? <tr className="border-b border-rule/70"><th scope="row" className="py-1 pl-2 pr-3 text-left font-normal text-muted">MISO hubs</th><td colSpan={8} className="text-left text-xs italic text-muted"><span className="cursor-help border-b border-dotted border-muted" title="MISO's prices are paused while its terms are reviewed; no MISO value is shown.">{PLACEHOLDER.paused}</span></td></tr> : null}
            {(grid === "all" || grid === "PJM") ? <tr className="border-b border-rule/70"><th scope="row" className="py-1 pl-2 pr-3 text-left font-normal text-muted">PJM hubs</th><td colSpan={8} className="text-left text-xs italic text-muted"><span className="cursor-help border-b border-dotted border-muted" title="PJM publishes its prices under a license the ERW does not hold.">{PLACEHOLDER.licensed}</span></td></tr> : null}
          </tbody>
        </table>
      </div>
      {/* session 10209 (docs/reviews/trader-model-audit-2026-11-26.md, finding 2): which gas the week's heat rate divides by */}
      <p className="mt-1 text-xs text-muted" data-week-heat="1">Heat rate, week: each day&apos;s day-ahead mean over the Henry Hub spot price EIA dates on that day, or on the newest trading day up to 4 days before. EIA dates it by the trading day, gas traded that day for the next day&apos;s flow, while the day-ahead power traded the day before; and the newest days, before EIA publishes their gas, take a price up to 4 days older. Not any plant&apos;s heat rate, and not a regional gas hub&apos;s.</p>
      <h3 className="mb-1 mt-3 text-xs text-muted">The week&apos;s highest real-time intervals</h3>
      <ol className="grid gap-x-8 text-xs tabular-nums sm:grid-cols-2 xl:grid-cols-3">
        {file.spikes.filter((s) => grid === "all" || s.grid === grid).slice(0, 30).map((s) => (
          <li key={`${s.hub}${s.t}`} className="flex cursor-pointer justify-between border-b border-rule/60 py-0.5 hover:bg-paper" onClick={() => onOpen(`${s.hub}-rt`)}
            title={`${s.label} (${s.code}), interval starting ${new Intl.DateTimeFormat("en-GB", { timeZone: s.tz, dateStyle: "medium", timeStyle: "short" }).format(new Date(s.t))} local time, ${s.freq === "PT1H" ? "hourly" : "15-minute"} price`}>
            <span>{s.label} <span className="text-muted">{new Intl.DateTimeFormat("en-GB", { timeZone: s.tz, day: "2-digit", month: "short", hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(new Date(s.t))}</span></span>
            <span data-n={`spike|${s.hub}|${s.t}`}>{two(s.v)}</span>
          </li>
        ))}
      </ol>
      </GroupFold>
    </section>
  );
}

/** Session 240: the top block, the twelve numbers a trader checks first (lib/board.ts, TOP_TWELVE: the one list). Each
 *  tile is a row of the wall below, read from the same file by the same code: its latest value with its unit and its
 *  date, its move over a day and over a week, and its last 30 points. Its marks are the wall's with "top|" before them
 *  (scripts/check-board.mjs compares each with the file). A row that is not shown on the wall is not shown here. */
function TopTwelve({ file, onOpen }: { file: BoardFile; onOpen: (id: string) => void }) {
  const rows = topRows(file);
  return (
    <section aria-label="The twelve numbers to check first" data-top-twelve={rows.length}>
      <NumberTileGrid label="The twelve numbers to check first">
        {rows.map((r) => (r.status !== "ok" || !r.last
          ? <NumberTile key={r.id} id={r.id} label={r.label} sub={r.at} blank={<span title={r.note}>{PLACEHOLDER[r.status as Exclude<Row["status"], "ok">] ?? PLACEHOLDER.not_held}</span>} />
          : <NumberTile key={r.id} id={r.id} label={r.label} sub={r.at} unit={r.unit} onOpen={() => onOpen(r.id)} openTitle={`${r.label}${r.at ? `, ${r.at}` : ""}. Open in the workbench.`}
              value={<span data-n={`top|${r.id}|last`}>{fmt(r.last.v, r.unit)}</span>}
              time={<time dateTime={r.last.t} title={closeAge(r, file.built)?.words}>{dateWords(r.last.t, r.freq)}{closeAge(r, file.built)?.stale ? " (stale)" : ""}</time>}
              moves={(["d", "w"] as const).map((k) => {
                // session 1890 (trader path, 13 November, step 13): a stale tile's moves are blank, as its row's are
                // (MoveCell, session 1608): the word "stale" with the age's words as its title, never a number as if current
                const age = closeAge(r, file.built);
                if (r.moves?.[k] && age?.stale) {
                  return { label: k === "d" ? "Day" : "Week", dir: 0, title: `Not shown: the series is stale (${age.words}).`, text: <span data-top-stale={`${r.id}|${k}`}>stale</span> };
                }
                const m = shownMove(r, k, file.built);
                return {
                  label: k === "d" ? "Day" : "Week", dir: m ? m.ch : 0,
                  title: m ? `against ${fmt(m.v, r.unit)} ${r.unit} on ${dateWords(m.t, r.freq)}` : "The value this move is measured from is not held.",
                  text: m ? <><span data-n={`top|${r.id}|${k}`}>{signed(m.ch, r.unit)}</span>{m.pct !== null && PERCENT(r) ? <span className="ml-1 text-muted">{pct(m.pct)}</span> : null}</> : "not held yet",
                };
              })}
              trend={<Spark row={r} top />} />
        ))}
      </NumberTileGrid>
    </section>
  );
}

function Headline({ file, market, setMarket, onOpen }: { file: BoardFile; market: "da" | "rt"; setMarket: (m: "da" | "rt") => void; onOpen: (id: string) => void }) {
  const ex = gridExtremes(file, market), rx = rangeExtremes(file);
  const row = (id: string) => file.rows.find((r) => r.id === id && r.status === "ok");
  // session 7538 (the board read): a cell's hover words beside its row's name (`tip`), and its stale mark (`stale`)
  const cells: { k: string; label: string; r?: Row; v?: number; note: string; tip?: string; stale?: boolean }[] = [];
  if (ex) {
    // row 4: "Highest grid" was read as the highest of the seven grids; it is the highest of the grids priced here, so the
    // label counts them and the hover names them and the grids not on the board
    const words = gridExtremesWords(ex, file.held ?? []);
    const of = `of ${ex.grids} ${ex.grids === 1 ? "grid" : "grids"}`;
    // session 10206 (docs/reviews/board-model-audit-2026-11-26.md, finding 4): the day compared is the newest every priced
    // main hub holds, and is marked stale past a market's 3 days as the closes beside it are (weekStale, the same rule)
    const st = weekStale(ex.day, file.built);
    const day = `${dateWords(ex.day)}${st ? " (stale)" : ""}`;
    const tip = st ? `${words} ${st}` : words;
    cells.push({ k: "low", label: `Lowest ${of}, ${market === "da" ? "day-ahead" : "real time"}`, r: ex.low.row, v: ex.low.v, note: `${ex.low.row.label}, ${day}`, tip, stale: !!st });
    cells.push({ k: "high", label: `Highest ${of}, ${market === "da" ? "day-ahead" : "real time"}`, r: ex.high.row, v: ex.high.v, note: `${ex.high.row.label}, ${day}`, tip, stale: !!st });
  }
  for (const [id, label] of [["eia-henry-hub-spot", "Henry Hub gas"], ["eia-wti-cushing-spot", "WTI crude"], ["eia-brent-spot", "Brent crude"], ["erw-brent-minus-wti", "Brent minus WTI"]] as const) {
    const r = row(id);
    // row 1: a stale close says so, as its tile and its row do (Henry Hub's close of 3 November read as current here)
    if (r) { const d = headDate(r, file.built); cells.push({ k: id, label, r, v: r.last!.v, note: d.words, tip: d.title, stale: d.stale }); }
  }
  if (rx) {
    // row 5: the value's date (a monthly average was drawn with none), and its stale mark
    for (const [k, label, r] of [["top", "Highest in its year's range", rx.top], ["bottom", "Lowest in its year's range", rx.bottom]] as const) {
      const d = headDate(r, file.built);
      cells.push({ k, label, r, v: r.last!.v, note: `${r.label}, ${r.at}, ${d.words}: ${Math.round(r.range!.pos! * 100)}% of the way up`, tip: d.title, stale: d.stale });
    }
  }
  return (
    <div className="mb-4" data-headline="1">
      <div className="mb-1 flex items-center gap-1 text-xs">
        <span className="text-muted">Power market</span>
        {(["da", "rt"] as const).map((m) => <button key={m} type="button" aria-pressed={market === m} onClick={() => setMarket(m)} className={`border px-1.5 py-px ${market === m ? "border-accent bg-accent text-white" : "border-rule bg-white hover:border-accent"}`}>{m === "da" ? "Day-ahead" : "Real time"}</button>)}
      </div>
      <div className="grid grid-cols-2 gap-px border border-rule bg-rule sm:grid-cols-4 xl:grid-cols-8">
        {cells.map((c) => (
          <button key={c.k} type="button" onClick={() => c.r && onOpen(c.r.id)} className="bg-white px-2 py-1.5 text-left hover:bg-paper" data-head-cell={c.k} {...(c.stale ? { "data-head-stale": c.k } : {})}
            title={c.r ? `${c.note.startsWith(c.r.label) ? c.note : `${c.r.label}${c.r.at ? `, ${c.r.at}` : ""}: ${c.note}`}.${c.tip ? ` ${c.tip.replace(/\.$/, "")}.` : ""} Open in the workbench.` : undefined}>
            <span className="block text-xs text-muted">{c.label}</span>
            <span className="block font-serif text-xl tabular-nums" data-n={`head|${c.k}`}>{c.r && c.v !== undefined ? fmt(c.v, c.r.unit) : ""}<span className="ml-1 font-sans text-xs text-muted">{c.r?.unit}</span></span>
            <span className="block truncate text-xs text-muted">{c.note}</span>
          </button>
        ))}
      </div>
    </div>
  );
}

// The address's query as the page's state. The server draws the board as it opens with nothing chosen (so the whole
// board is in the page's HTML); the browser then reads what the address asks for.
const listeners = new Set<() => void>();
function subscribe(cb: () => void) {
  listeners.add(cb);
  window.addEventListener("popstate", cb);
  return () => { listeners.delete(cb); window.removeEventListener("popstate", cb); };
}

/** Session 328: `footer` is drawn at the board's foot, inside its frame (the page's table downloads, a server part). Session 502:
 *  `under`, below the header (the page's license line). */
export function BoardView({ file, footer, under }: { file: BoardFile; footer?: ReactNode; under?: ReactNode }) {
  const search = useSyncExternalStore(subscribe, () => window.location.search, () => "");
  const params = useMemo(() => new URLSearchParams(search), [search]);
  const path = usePathname();
  const [ready, setReady] = useState(false);       // the page answers the mouse once this is set: the browser check waits for it
  useEffect(() => setReady(true), []);
  const bench = useMemo(() => benchOf(new URLSearchParams(params.toString()), file), [params, file]);
  const market: "da" | "rt" = params.get("mk") === "rt" ? "rt" : "da";
  const chosenOf = useCallback((g: Group) => Object.fromEntries(g.filters.map((f) => [f.key, params.get(`${g.id}.${f.key}`) ?? f.default])), [params]);
  /** Write a state to the address without a navigation, so a view can be copied and the page does not reload. */
  const write = useCallback((q: URLSearchParams | string) => {
    const s = q.toString();
    window.history.replaceState(null, "", `${s ? `${path}?${s}` : path}${window.location.hash}`);
    listeners.forEach((l) => l());
  }, [path]);
  const setBench = useCallback((patch: Partial<Bench>) => {
    const cur = new URLSearchParams(window.location.search);
    const next = { ...benchOf(cur, file), ...patch };
    // a new row opens with its own defaults: only the panel's width is carried over
    const q = patch.s !== undefined && patch.s !== benchOf(cur, file).s
      ? benchQuery({ ...benchOf(new URLSearchParams(patch.s ? { s: patch.s } : {}), file), x: next.x }, file, cur)
      : benchQuery(next, file, cur);
    write(q);
  }, [file, write]);
  const setParam = useCallback((k: string, v: string, dflt: string) => {
    const q = new URLSearchParams(window.location.search);
    if (v === dflt) q.delete(k); else q.set(k, v);
    write(q);
  }, [write]);
  // Session 1891 (trader path, 13 November, step 14): a click that opens the workbench (a tile, a headline cell, a row of
  // a table or of the week, a spike) brings it into view and moves the focus to its heading; a tile's workbench opened
  // 1,174 px below the first screen and nothing seemed to happen. Only a click moves: an address that holds s= as the
  // page opens leaves the page where it is (the flag is set here alone, and taken once by the effect below).
  const jump = useRef(false);
  const [jumps, setJumps] = useState(0);
  const onOpen = useCallback((id: string) => {
    const hit = file.rows.find((r) => r.id === id && r.status === "ok");
    if (!hit) return;
    // session 10402 (chain 720): a row with a page of its own opens that page, not the workbench
    if (hit.open) { window.location.assign(hit.open); return; }
    jump.current = true;
    setJumps((n) => n + 1);
    setBench({ s: id });
  }, [file, setBench]);
  // Session 240: the wall folded by group. The first group is open as the page opens and the others are closed, each
  // with its title, its count and its first number in view; a "Jump to" link opens the group it goes to, and so does
  // an address that names one (#gas). Every row stays in the page, open or closed.
  const sections = useMemo(() => file.groups.flatMap((g) => (g.id === "as" ? [g.id, "week"] : [g.id])), [file]);
  const [unfolded, setUnfolded] = useState<Record<string, boolean>>(() => ({ [file.groups[0].id]: true }));
  const fold = useCallback((id: string, open: boolean) => setUnfolded((u) => (!!u[id] === open ? u : { ...u, [id]: open })), []);
  useEffect(() => { const h = window.location.hash.slice(1); if (h && sections.includes(h)) fold(h, true); }, [sections, fold]);
  const allOpen = sections.every((id) => unfolded[id]);
  const openRow = bench.s ? file.rows.find((r) => r.id === bench.s) ?? null : null;
  useEffect(() => {
    if (!jump.current || !openRow) return;
    jump.current = false;
    const h = document.querySelector<HTMLElement>(`[data-workbench="${openRow.id}"] [data-bench-heading]`);
    if (!h) return;
    const box = h.getBoundingClientRect();
    if (box.top < 0 || box.bottom > window.innerHeight) {
      // no smooth scroll for a reader who asks the system for less motion
      const still = window.matchMedia?.("(prefers-reduced-motion: reduce)").matches ?? false;
      h.scrollIntoView({ behavior: still ? "auto" : "smooth", block: "start" });
    }
    h.focus({ preventScroll: true });
  }, [jumps, openRow]);
  const tables = (
    <div className="min-w-0">
      {file.groups.map((g) => (
        <GroupTable key={g.id} file={file} group={g} chosen={chosenOf(g)} open={bench.s} onOpen={onOpen} unfolded={!!unfolded[g.id]} fold={(o) => fold(g.id, o)}
          pick={(key, v) => setParam(`${g.id}.${key}`, v, g.filters.find((f) => f.key === key)!.default)} />
      )).flatMap((el, i) => (file.groups[i].id === "as" ? [el, <WeekTable key="week" file={file} grid={params.get("week.grid") ?? "all"} pick={(v) => setParam("week.grid", v, "all")} onOpen={onOpen} unfolded={!!unfolded.week} fold={(o) => fold("week", o)} />] : [el]))}
    </div>
  );
  return (
    <div className="relative left-1/2 w-[min(calc(100vw-2rem),1800px)] -translate-x-1/2 border border-rule bg-white px-3 py-4 text-ink sm:px-5" data-board="1" data-ready={ready ? "1" : undefined}>
      <header className="mb-3 flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1 border-b border-rule pb-2">
        <h1 className="font-serif text-3xl text-accent">Price board</h1>
        <p className="text-xs text-muted">
          <SiteLink href={METHOD}>Method, sources and gaps</SiteLink>
          {" | "}
          <SiteLink href="/prices?tab=ercot">ERCOT since 2015: the peak premium explorer</SiteLink>
          {" | "}
          <span title={`The board's files were built at ${file.built}.`}>built {dateWords(file.built)}</span>
        </p>
      </header>
      {/* session 502: the tables the board reads and their licenses, under its title */}
      {under ? <div className="mb-3" data-board-licenses="1">{under}</div> : null}
      <TopTwelve file={file} onOpen={onOpen} />
      <Headline file={file} market={market} setMarket={(m) => setParam("mk", m, "da")} onOpen={onOpen} />
      <nav aria-label="Sections" className="mb-4 flex flex-wrap gap-x-3 gap-y-1 text-xs">
        <span className="text-muted">Jump to</span>
        {file.groups.flatMap((g) => (g.id === "as" ? [g, { id: "week", title: "The week, by hub" }] : [g])).map((g) => <a key={g.id} href={`#${g.id}`} onClick={() => fold(g.id, true)} className="underline decoration-rule underline-offset-2 hover:text-accent">{g.title}</a>)}
        <button type="button" data-fold-all="1" aria-pressed={allOpen} onClick={() => setUnfolded(allOpen ? {} : Object.fromEntries(sections.map((id) => [id, true])))} className="border border-rule px-1.5 py-px">{allOpen ? "Close every group" : "Open every group"}</button>
      </nav>
      <p className="mb-3 text-xs text-muted">Click any row to open it in the markets workbench. A group opens and closes on its title; every row is in the page either way.</p>
      {openRow && bench.x ? <div className="mb-6"><Workbench file={file} bench={bench} row={openRow} set={setBench} /></div> : null}
      <div className={!openRow || !bench.x ? BENCH_GRID : ""}>
        {tables}
        {openRow && !bench.x ? (
          <aside className={BENCH_ASIDE} aria-label="Markets workbench">
            <Workbench file={file} bench={bench} row={openRow} set={setBench} />
          </aside>
        ) : !openRow ? (
          <aside className={BENCH_ASIDE} aria-label="Markets workbench">
            <BenchPlaceholder />
          </aside>
        ) : null}
      </div>
      {footer}
    </div>
  );
}
