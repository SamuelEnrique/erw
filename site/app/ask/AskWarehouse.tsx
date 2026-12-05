"use client";
// Energy Research Warehouse (ERW) site, chain 805 (session 12405): the box of /ask, a page of its own again. Built from
// the form the page had until session 299 (app/ask/AskForm.tsx, which the Grid tool's panel still uses until it becomes
// a link here), brought to the brand (docs/brand.md): one box, eight starter questions placed in it and never sent until
// the reader presses Ask, and each answer drawn as a short piece of writing, not a chat bubble, with every table it read
// beside its source report and the day the table was last read. How an answer was made (the queries, the model, its
// cost) is in a hover tip, not in grey words on the page.
import { useRef, useState } from "react";
import { SiteLink as Link } from "@/components/SiteLink";
import { SeriesBlock, type Series } from "@/components/ask/AskPanel";
import { readWords, sourceHref } from "@/components/ask/AnswerSources";
import { Tip } from "@/components/tool/ToolPage";
import { TIER_LABEL, TIER_TITLE } from "@/lib/tiers";
import { publishersRead } from "@/lib/chat/publishers";

type Citation = { table: string; source_report: string; data_version: string; tier?: string };
type Read = { table: string; entity?: string; variable?: string; start?: string; end?: string; aggregation?: string; group_by?: string; tz?: string };
type Result = {
  answer: string; citations: Citation[]; status: string; model: string; tool_calls: number; retried: boolean; cost_usd: number | null;
  seconds?: number; reads?: Read[]; nearest?: { table: string; holds: string }[]; series?: Series[];
};
type Turn = { question: string; res: Result };
const MAX_HISTORY = 3;   // session 1129: the turns the general chat holds

const STATUS: Record<string, string> = {
  answered: "Answered from the warehouse",
  not_in_warehouse: "Not in the warehouse",
  refused_unverified: "The warehouse does not hold that figure",
  model_refusal: "No answer",
};

/** The day a cited table was last read into the live set, from its data_version ("...; table last run 2026-12-04T06:10Z"). */
export function readDay(version: string): string | null {
  const m = /last run (\d{4}-\d{2}-\d{2})/.exec(version ?? "") ?? /built (\d{4}-\d{2}-\d{2})/.exec(version ?? "");
  if (!m) return null;
  const d = new Date(`${m[1]}T00:00:00Z`);
  return Number.isNaN(d.getTime()) ? null : d.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
}

function Sources({ citations, reads }: { citations: Citation[]; reads: Read[] }) {
  if (!citations.length) return null;
  return (
    <table className="mt-4 w-full border-t border-rule text-left text-sm" data-ask-sources={citations.length}>
      <caption className="sr-only">The tables this answer read</caption>
      <thead>
        <tr className="text-xs text-muted">
          <th scope="col" className="py-1.5 pr-3 font-normal">Table</th>
          <th scope="col" className="py-1.5 pr-3 font-normal">Source</th>
          <th scope="col" className="py-1.5 font-normal">Read</th>
        </tr>
      </thead>
      <tbody>
        {citations.map((c) => {
          const src = sourceHref(c.table);
          const day = readDay(c.data_version);
          const what = reads.filter((r) => r.table === c.table);
          return (
            <tr key={c.table} className="border-t border-rule align-top" data-ask-source={c.table}>
              <td className="py-1.5 pr-3">
                <Link href={src.href} className="font-mono text-xs" gate="plain">{c.table}</Link>
                {c.tier === "model_extracted" ? <> <span className="border border-rule px-1 text-xs" title={TIER_TITLE.model_extracted}>{TIER_LABEL.model_extracted}</span></> : null}
                {what.length ? (
                  <Tip label={`what was read from ${c.table}`} id={`read-${c.table.replace(/[^a-z0-9]/gi, "-")}`}>
                    {what.map((r, i) => <span key={i} className="block">{r.entity ?? "every entity"}{r.variable ? `, ${r.variable}` : ""}{readWords(r)}</span>)}
                  </Tip>
                ) : null}
              </td>
              {/* session 12410, hostile read A5: the publishers of the rows read, the codes in the title */}
              <td className="py-1.5 pr-3" title={c.source_report || undefined} data-ask-publishers="1">{publishersRead(c.source_report, what.map((r) => r.entity)).join(", ") || "Not stated"}</td>
              <td className="whitespace-nowrap py-1.5" data-ask-read-day={day ?? ""}>{day ?? "Not stated"}</td>
            </tr>
          );
        })}
      </tbody>
    </table>
  );
}

function Answer({ t, n }: { t: Turn; n: number }) {
  const r = t.res;
  const how = `${r.tool_calls} warehouse ${r.tool_calls === 1 ? "query" : "queries"} by ${r.model}${typeof r.seconds === "number" ? `, ${r.seconds.toFixed(1)} seconds` : ""}${r.retried ? "; a first draft was sent back because a number could not be traced" : ""}${r.cost_usd !== null ? `; model cost USD ${r.cost_usd.toFixed(3)}` : ""}.`;
  return (
    <article className="border-t border-rule pt-4" data-ask-answer={r.status} aria-live={n === 0 ? "polite" : undefined}>
      <h2 className="font-serif text-xl leading-snug text-ink">{t.question}</h2>
      <p className="mt-1 text-xs font-semibold text-accent">
        {STATUS[r.status] ?? r.status}
        <Tip label="how this answer was made" id={`how-${n}`}>{how} Every number in an answer is checked against the results of the queries made for it; a number that is not found there is not shown.</Tip>
      </p>
      <p className="mt-2 max-w-[68ch] whitespace-pre-wrap leading-relaxed">{r.answer}</p>
      {(r.nearest ?? []).length ? (
        <div className="mt-3 max-w-[68ch] border border-rule bg-panel px-3 py-2 text-sm" data-nearest={r.nearest!.length}>
          <p className="mb-1 font-semibold">{r.status === "not_in_warehouse" ? "The nearest the warehouse holds" : "The tables read"}</p>
          <ul>{r.nearest!.map((x) => <li key={x.table} className="py-0.5"><Link href={`/data#${x.table}`} className="font-mono text-xs" gate="plain">{x.table}</Link>: {x.holds}</li>)}</ul>
        </div>
      ) : null}
      {(r.series ?? []).map((s) => <SeriesBlock key={s.result_id} s={s} form="chart" />)}
      <Sources citations={r.citations} reads={r.reads ?? []} />
    </article>
  );
}

export function AskWarehouse({ grid = null, initial = "", placeholder, starters = [] }: { grid?: string | null; initial?: string; placeholder?: string; starters?: readonly string[] }) {
  const [q, setQ] = useState(initial);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  const [turns, setTurns] = useState<Turn[]>([]);
  const box = useRef<HTMLTextAreaElement>(null);

  async function send(e: React.FormEvent) {
    e.preventDefault();
    const question = q.trim();
    if (!question || busy) return;
    setBusy(true);
    setErr(null);
    const history = turns.filter((t) => t.res.status === "answered" || t.res.status === "not_in_warehouse").slice(-MAX_HISTORY)
      .map((t) => ({ question: t.question, answer: t.res.answer, reads: t.res.reads ?? [], citations: t.res.citations.map((c) => ({ table: c.table })) }));
    try {
      const r = await fetch("/api/ask", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ question, ...(grid ? { grid } : {}), ...(history.length ? { history } : {}) }) });
      const body = await r.json().catch(() => ({}));
      if (!r.ok) setErr(typeof body.error === "string" ? body.error : `The question could not be answered (HTTP ${r.status}).`);
      else { setTurns((t) => [...t, { question, res: body as Result }]); setQ(""); }
    } catch {
      setErr("The question could not be sent. Check the connection and try again.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div data-ask-page="1">
      <form onSubmit={send} className="max-w-3xl" data-ask-form="1">
        <label htmlFor="ask-q" className="block text-sm font-semibold">Your question</label>
        <textarea id="ask-q" ref={box} value={q} onChange={(e) => setQ(e.target.value)} maxLength={500} rows={2}
          onKeyDown={(e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); e.currentTarget.form?.requestSubmit(); } }}
          placeholder={placeholder ?? "For example: what was the average real-time price at ERCOT's Houston hub over the last 7 days?"}
          className="mt-1 w-full resize-y border border-muted bg-white px-3 py-2 text-base text-ink focus:border-accent focus:outline-none" />
        <div className="mt-2 flex flex-wrap items-center gap-2">
          <button type="submit" disabled={busy || !q.trim()} className="min-h-11 border border-accent bg-accent px-5 py-2 text-sm font-semibold text-white disabled:opacity-60" data-ask-send="1">
            {busy ? "Reading the tables" : turns.length ? "Ask next" : "Ask"}
          </button>
          {turns.length && !busy ? (
            <button type="button" onClick={() => { setTurns([]); setErr(null); setQ(""); box.current?.focus(); }} className="min-h-11 border border-rule bg-white px-4 py-2 text-sm" data-new-conversation="1">New conversation</button>
          ) : null}
          {busy ? <span className="text-sm" role="status">An answer takes several queries, up to two minutes.</span> : null}
        </div>
      </form>

      {starters.length && !turns.length ? (
        <section aria-label="Questions to start with" className="mt-6 max-w-3xl" data-ask-starters={starters.length}>
          <h2 className="mb-2 text-sm font-semibold">Questions to start with</h2>
          <ul className="grid gap-2 sm:grid-cols-2">
            {starters.map((x) => (
              <li key={x}>
                <button type="button" onClick={() => { setQ(x); box.current?.focus(); }} className="h-full w-full border border-rule bg-white px-3 py-2 text-left text-sm hover:border-accent" data-ask-starter={x}>{x}</button>
              </li>
            ))}
          </ul>
        </section>
      ) : null}

      {err ? <p className="mt-4 max-w-3xl border border-accent bg-white px-3 py-2 text-sm" role="alert" data-ask-error="1">{err}</p> : null}

      {turns.length ? (
        <div className="mt-8 grid max-w-4xl gap-8" data-turns={turns.length}>
          {[...turns].reverse().map((t, i) => <Answer key={turns.length - i} t={t} n={i} />)}
        </div>
      ) : null}
      {turns.length > 1 ? <p className="mt-4 max-w-3xl text-sm">A question is read as a follow-up to the last {Math.min(turns.length, MAX_HISTORY)}. Start a new conversation for a new subject.</p> : null}
    </div>
  );
}
