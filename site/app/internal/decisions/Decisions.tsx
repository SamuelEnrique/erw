"use client";
// Chain 820, session 15003 (part B): the records of /internal/decisions, worked and kept in this browser, and the count.
// One record fits one screen at 1280 px: the question, the two options side by side with their assumptions, the dollars,
// the tons and B less A, then the tables read in a small table, and a citation line to copy.
import { useEffect, useState } from "react";
import { citation, countOf, difference, loadRecords, removeRecord, type DecisionRecord, type Option } from "@/lib/decisionrecord";

const usd = (v: number | null, signed = false) => (v === null ? null : `${signed && v > 0 ? "+" : v < 0 ? "-" : ""}USD ${Math.abs(Math.round(v)).toLocaleString("en-US")}`);
const tons = (v: number | null, signed = false) => (v === null ? null : `${signed && v > 0 ? "+" : v < 0 ? "-" : ""}${Math.abs(v).toLocaleString("en-US", { maximumFractionDigits: 0 })} t CO2`);

function Side({ o }: { o: Option }) {
  return (
    <div className="border border-rule p-2" data-option={o.label.slice(0, 1)}>
      <p className="text-sm font-semibold">{o.label}</p>
      <p className="text-xs text-muted">{o.place}, {o.mw.toLocaleString("en-US", { maximumFractionDigits: 2 })} MW</p>
      <p className="mt-1 text-lg tabular-nums" data-usd>{usd(o.usd) ?? <span className="text-sm text-muted">USD not held: {o.usdWhy}</span>}</p>
      <p className="text-lg tabular-nums" data-t>{tons(o.t) ?? <span className="text-sm text-muted">t CO2 not held: {o.tWhy}</span>}</p>
      {o.rows?.length ? (
        <dl className="mt-1 text-xs">
          {o.rows.map(([k, v]) => (
            <div key={k} className="mt-0.5"><dt className="inline font-semibold">{k}: </dt><dd className="inline">{v}</dd></div>
          ))}
        </dl>
      ) : null}
      <details className="mt-1 text-xs">
        <summary className="cursor-pointer text-muted">Assumptions ({o.assumptions.length})</summary>
        <ul className="ml-4 list-disc">{o.assumptions.map((s) => <li key={s}>{s}</li>)}</ul>
      </details>
    </div>
  );
}

function Record({ r, onRemove }: { r: DecisionRecord; onRemove?: () => void }) {
  const [copied, setCopied] = useState(false);
  const du = difference(r.a.usd, r.b.usd), dt = difference(r.a.t, r.b.t);
  const copy = async () => {
    try { await navigator.clipboard.writeText(citation(r)); setCopied(true); setTimeout(() => setCopied(false), 2000); } catch { setCopied(false); }
  };
  return (
    <article className="mb-6 border-t-2 border-ink pt-2" data-record={r.id} data-record-from={r.from}>
      <h2 className="text-lg font-semibold">{r.question}</h2>
      <p className="text-xs text-muted">{r.period}. Dollars: {r.usdWords}. Tons: {r.tWords}.</p>
      <div className="mt-2 grid gap-2 md:grid-cols-[1fr_1fr_14rem]">
        <Side o={r.a} />
        <Side o={r.b} />
        <div className="border border-rule bg-panel p-2" data-difference>
          <p className="text-sm font-semibold">B less A</p>
          <p className="mt-1 text-lg tabular-nums">{usd(du, true) ?? <span className="text-sm text-muted">not held</span>}</p>
          <p className="text-lg tabular-nums">{tons(dt, true) ?? <span className="text-sm text-muted">not held</span>}</p>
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
              <td className="pr-2">{t.license}{t.status ? ` (${t.status})` : ""}</td>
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

export function Decisions({ worked }: { worked: DecisionRecord[] }) {
  const [mine, setMine] = useState<DecisionRecord[]>([]);
  const [read, setRead] = useState(false);
  useEffect(() => { setMine(loadRecords()); setRead(true); }, []);
  const all = [...mine, ...worked];
  const c = countOf(all), cw = countOf(worked);
  return (
    <>
      <p className="mb-4 border border-rule bg-panel p-2 text-sm" data-count={c.records} role="status">
        <strong>{c.records.toLocaleString("en-US")}</strong> records ({worked.length} worked, {read ? mine.length : "…"} made in this browser), covering{" "}
        <strong>{c.mw.toLocaleString("en-US", { maximumFractionDigits: 0 })} MW</strong> across both options of each, and{" "}
        <strong>{c.tDifference.toLocaleString("en-US", { maximumFractionDigits: 0 })} t CO2</strong> between the options, the size of each difference summed over the{" "}
        {c.tHeld} records where both are held (the worked records alone: {cw.tDifference.toLocaleString("en-US", { maximumFractionDigits: 0 })} t). Modeled, at average rates; not savings.
      </p>
      {mine.length ? <h2 className="mb-2 text-xl">Made in this browser</h2> : null}
      {mine.map((r) => <Record key={r.id} r={r} onRemove={() => { removeRecord(r.id); setMine(loadRecords()); }} />)}
      <h2 className="mb-2 text-xl">Worked records</h2>
      {worked.map((r) => <Record key={r.id} r={r} />)}
    </>
  );
}
