"use client";
// Chain 820, session 15003 (part B): the records of /internal/decisions, worked and kept in this browser, and the count.
// One record fits one screen at 1280 px: the question, the two options side by side with their assumptions, the dollars,
// the tons and B less A, then the tables read in a small table, and a citation line to copy.
import { useEffect, useState, type ReactNode } from "react";
import { citation, countOf, loadRecords, printedDifference, removeRecord, wayWords, type DecisionRecord, type Option } from "@/lib/decisionrecord";

const usd = (v: number | null, signed = false) => (v === null ? null : `${signed && v > 0 ? "+" : v < 0 ? "-" : ""}USD ${Math.abs(Math.round(v)).toLocaleString("en-US")}`);
// session 15005 (FW12): a table that is public while some publishers' rows in it are held says which applies to the record
const licenseWords = (license: string, status?: string) => (status && /license needed/i.test(status)
  ? `${license} for the rows this record reads; other publishers' rows in the table are held (license needed)`
  : `${license}${status ? ` (${status})` : ""}`);
const tons = (v: number | null, signed = false) => (v === null ? null : `${signed && v > 0 ? "+" : v < 0 ? "-" : ""}${Math.abs(v).toLocaleString("en-US", { maximumFractionDigits: 0 })} t CO2`);

// session 15005 (FW15): each figure's span beside it, so dollars over a life and tons over a year are not read as one period
// the laptop's row FW29: its own block under the figure, at the small type's own leading, so it does not take the figure's
const Over = ({ w }: { w?: string }) => (w ? <span className="block text-xs leading-snug text-muted" data-over>{w}</span> : null);

// chain 840, session 15802: the tons at the marginal rate, under the average figure, where the record holds them
const Marginal = ({ t, why }: { t: number | null | undefined; why?: string }) => (t === undefined ? null
  : <p className="text-sm tabular-nums" data-tm>{t === null ? <span className="text-muted">at the marginal rate: not held{why ? `, ${why}` : ""}</span> : <>{tons(t)} <span className="text-xs text-muted">at the marginal rate</span></>}</p>);

function Side({ o, usdOver, tOver, tm, tmWhy }: { o: Option; usdOver?: string; tOver?: string; tm?: number | null; tmWhy?: string }) {
  return (
    <div className="border border-rule p-2" data-option={o.label.slice(0, 1)}>
      <p className="text-sm font-semibold">{o.label}</p>
      <p className="text-xs text-muted">{o.place}, {o.mw.toLocaleString("en-US", { maximumFractionDigits: 2 })} MW</p>
      <p className="mt-1 text-lg tabular-nums" data-usd>{usd(o.usd) ? <>{usd(o.usd)}<Over w={o.usdOver ?? usdOver} /></> : <span className="text-sm text-muted">USD not held: {o.usdWhy}</span>}</p>
      <p className="text-lg tabular-nums" data-t>{tons(o.t) ? <>{tons(o.t)}<Over w={tOver} /></> : <span className="text-sm text-muted">t CO2 not held: {o.tWhy}</span>}</p>
      <Marginal t={tm} why={tmWhy} />
      {o.rows?.length ? (
        <dl className="mt-1 text-xs">
          {o.rows.map(([k, v]) => (
            <div key={k} className="mt-0.5"><dt className="inline font-semibold">{k}: </dt><dd className="inline">{v}</dd></div>
          ))}
        </dl>
      ) : null}
      <details className="mt-1 text-xs">
        <summary className="cursor-pointer text-muted">Assumptions ({(o.assumptions ?? []).length})</summary>
        <ul className="ml-4 list-disc">{(o.assumptions ?? []).map((s) => <li key={s}>{s}</li>)}</ul>
      </details>
    </div>
  );
}

type Heat = { key: "fleet" | "new"; label: string; source: string };

// chain 870 (Samuel's part D of 11 December 2026): record 4's heat rate, chosen by the reader; each choice names its source
function HeatChooser({ heat, rate, setRate }: { heat: Heat[]; rate: string; setRate: (k: "fleet" | "new") => void }) {
  return (
    <fieldset className="mt-1 border border-rule p-2 text-xs" data-heat-rate={rate}>
      <legend className="px-1 font-semibold">The turbine's heat rate</legend>
      {heat.map((h) => (
        <label key={h.key} className="mr-4 inline-flex items-baseline gap-1">
          <input type="radio" name="heat-rate" value={h.key} checked={rate === h.key} onChange={() => setRate(h.key)} data-heat-choice={h.key} />
          <span><span className="font-semibold">{h.label}</span> <span className="text-muted">({h.source})</span></span>
        </label>
      ))}
      <p className="mt-1 text-muted">Only the heat rate changes: the turbine's fuel and CO2 move with it; its O&amp;M and capital stay the new unit's, and the grid's figures do not move.</p>
    </fieldset>
  );
}

function Record({ r, onRemove, chooser }: { r: DecisionRecord; onRemove?: () => void; chooser?: ReactNode }) {
  const [copied, setCopied] = useState(false);
  // chain 840 (rows BW6, BW2): the differences of the figures as printed, and which way the tons run, in words
  const du = printedDifference(r.a.usd, r.b.usd), dt = printedDifference(r.a.t, r.b.t);
  const dtm = r.tm ? printedDifference(r.tm.a, r.tm.b) : null;
  const copy = async () => {
    try { await navigator.clipboard.writeText(citation(r)); setCopied(true); setTimeout(() => setCopied(false), 2000); } catch { setCopied(false); }
  };
  return (
    <article className="mb-6 border-t-2 border-ink pt-2" data-record={r.id} data-record-from={r.from}>
      <h2 className="text-lg font-semibold">{r.question}</h2>
      <p className="text-xs text-muted">{r.period}. Dollars: {r.usdWords}. Tons: {r.tWords}.{r.tm ? ` At the marginal rate: ${r.tm.words}.` : ""}</p>
      {chooser}
      <div className="mt-2 grid gap-2 md:grid-cols-[1fr_1fr_14rem]">
        <Side o={r.a} usdOver={r.usdOver} tOver={r.tOver} tm={r.tm?.a} tmWhy={r.tm?.aWhy} />
        <Side o={r.b} usdOver={r.usdOver} tOver={r.tOver} tm={r.tm?.b} tmWhy={r.tm?.bWhy} />
        <div className="border border-rule bg-panel p-2" data-difference>
          <p className="text-sm font-semibold">B less A</p>
          <p className="mt-1 text-lg tabular-nums">{usd(du, true) ?? <span className="text-sm text-muted">not held</span>}</p>
          {r.tSame
            ? <p className="text-sm" data-t-same>{r.tSame}</p>
            : <><p className="text-lg tabular-nums">{tons(dt, true) ?? <span className="text-sm text-muted">not held</span>}</p>{dt !== null ? <p className="text-xs" data-t-way>{wayWords(dt, r.tWords)}</p> : null}</>}
          {r.tm && !r.tSame ? <p className="text-sm tabular-nums" data-tm-difference>{tons(dtm, true) ?? <span className="text-muted">not held</span>} <span className="text-xs text-muted">at the marginal rate{dtm !== null ? `: ${wayWords(dtm, r.tm.words)}` : ""}</span></p> : null}
          <p className="mt-1 text-xs text-muted">Modeled. A difference, not a saving.</p>
        </div>
      </div>
      <table className="mt-2 w-full text-xs" data-tables={r.tables.length}>
        <thead><tr className="text-left text-muted"><th className="pr-2 font-normal">Table read</th><th className="pr-2 font-normal">Publisher</th><th className="pr-2 font-normal">License</th><th className="font-normal">Read</th></tr></thead>
        <tbody>
          {r.tables.map((t) => (
            <tr key={t.table} className="border-t border-rule align-top">
              <td className="pr-2 font-mono">{t.table}</td>
              <td className="pr-2">{t.publishers}</td>
              <td className="pr-2">{licenseWords(t.license, t.status)}</td>
              <td className="whitespace-nowrap">{t.retrieved}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <p className="mt-1 text-xs">
        <button type="button" className="underline" onClick={copy} data-copy-citation>{copied ? "Copied" : "Copy the citation line"}</button>
        {r.page ? <> · <a className="underline" href={r.page}>the page it was made from</a></> : null}
        {onRemove ? <> · <button type="button" className="underline" onClick={onRemove} data-remove-record>Remove from this browser</button></> : null}
        <span className="text-muted"> · made {r.made.slice(0, 16).replace("T", " ")} UTC</span>
      </p>
    </article>
  );
}

export function Decisions({ worked: fleetWorked, byRate, heat }: { worked: DecisionRecord[]; byRate?: Record<"fleet" | "new", DecisionRecord[]>; heat?: Heat[] }) {
  const [mine, setMine] = useState<DecisionRecord[]>([]);
  const [read, setRead] = useState(false);
  const [rate, setRate] = useState<"fleet" | "new">("fleet");
  const worked = byRate?.[rate] ?? fleetWorked;
  const chooser = heat && heat.length > 1 && byRate ? <HeatChooser heat={heat} rate={rate} setRate={setRate} /> : null;
  useEffect(() => { setMine(loadRecords()); setRead(true); }, []);
  const all = [...mine, ...worked];
  const c = countOf(all);
  return (
    <>
      <div className="mb-4 border border-rule bg-panel p-2 text-sm" data-count={c.records} role="status">
        <p>
          <strong>{c.records.toLocaleString("en-US")}</strong> records ({worked.length} worked, {read ? mine.length : "…"} made in this browser), for projects of{" "}
          <strong>{c.mw.toLocaleString("en-US", { maximumFractionDigits: 0 })} MW</strong> in all (each record&apos;s option A{c.shared ? `; a project two records share, at the same place and size, counted once: ${c.shared} ${c.shared === 1 ? "record repeats" : "records repeat"} one, as worked records 2 and 4 share one load` : ""}).
          B less A in tons at the average rate, record by record, with the marginal rate beside it where the record holds it (never added: a battery&apos;s tons avoided and a load&apos;s tons caused are different things):
        </p>
        <ul className="ml-4 list-disc" data-count-tons={c.tByRecord.length}>
          {/* chain 840 (window 2's row BW25): the marginal difference beside the average one, so the list and the records agree on what they show */}
          {c.tByRecord.map((x) => {
            const r = all.find((y) => y.id === x.id);
            const dm = r?.tm ? printedDifference(r.tm.a, r.tm.b) : null;
            return <li key={x.id}><span data-count-way>{x.way}</span> ({tons(x.t, true)}){dm !== null && r?.tm ? <span data-count-way-marginal>; at the marginal rate, {wayWords(dm, r.tm.words)} ({tons(dm, true)})</span> : null}: {x.question}</li>;
          })}
        </ul>
        {c.tSame ? <p>{c.tSame} more with the same dispatch in A and B, so no difference in CO2 to show.</p> : null}
        <p className="text-muted">Modeled; the list leads with the average rate, and each record below gives both where it holds them; not savings.</p>
      </div>
      {mine.length ? <h2 className="mb-2 text-xl">Made in this browser</h2> : null}
      {mine.map((r) => <Record key={r.id} r={r} onRemove={() => { removeRecord(r.id); setMine(loadRecords()); }} />)}
      <h2 className="mb-2 text-xl">Worked records</h2>
      {worked.map((r) => <Record key={r.id} r={r} chooser={r.id === "worked-gas" ? chooser : undefined} />)}
    </>
  );
}
