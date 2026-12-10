"use client";
// Chain 825 (part B): the typed path. A question goes to POST /internal/research/ask, which queues it for the data
// machine's worker (finding research_question); the worker's research engine picks a question module by its words and
// the tables it reads, computes the answer from the warehouse, reruns the Python file on the CSV, and writes the card
// into the queue row, or a plain refusal saying what is held and what is not; a question no written answer takes goes to
// the one planner (chain 840: warehouse/analysis/research/general.py, which calls the site's Ask loop and reproduces its
// numbers from the warehouse's own copy). This reads the row every 15 seconds
// (GET /api/analysis?id=, internal view only) until it is done or has failed. Nothing in this file calls a model.
import { useEffect, useState } from "react";
import { ResearchAnswer, type ResearchCard } from "./ResearchAnswer";

type Row = { id: string; status: string; note: string; card: ResearchCard | null };
const WORDS: Record<string, string> = {
  queued: "queued: the data machine's worker takes a question within about a minute, and this page looks every 15 seconds",
  running: "running on the data machine", failed: "failed" };

export function ResearchAsk() {
  const [question, setQuestion] = useState("");
  const [id, setId] = useState<string | null>(null);
  const [row, setRow] = useState<Row | null>(null);
  const [note, setNote] = useState("");
  useEffect(() => {
    if (!id) return;
    let stop = false;
    let timer: ReturnType<typeof setTimeout> | undefined;
    const read = async () => {
      try {
        const r = await fetch(`/api/analysis?id=${encodeURIComponent(id)}`, { cache: "no-store" });
        const j = (await r.json()) as { request: Row | null; reason?: string };
        if (stop) return;
        if (!j.request) { setNote(j.reason ?? "The request could not be read."); return; }
        setRow(j.request);
        if (j.request.status === "queued" || j.request.status === "running") timer = setTimeout(read, 15000);
      } catch (e) {
        if (!stop) setNote((e as Error).message);
      }
    };
    timer = setTimeout(read, 0);
    return () => { stop = true; if (timer) clearTimeout(timer); };
  }, [id]);
  const ask = async (e: React.FormEvent) => {
    e.preventDefault();
    setRow(null); setId(null); setNote("Sending the question.");
    try {
      const r = await fetch("/internal/research/ask", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ question }) });
      const j = (await r.json()) as { ok: boolean; id?: string; reason?: string };
      if (!j.ok || !j.id) { setNote(`Not queued: ${j.reason ?? "no reason given"}.`); return; }
      setNote(""); setId(j.id);
    } catch (err) {
      setNote((err as Error).message);
    }
  };
  return (
    <div data-research-ask="1">
      <form onSubmit={ask} className="flex max-w-3xl flex-wrap gap-2">
        <label htmlFor="research-question" className="sr-only">Question</label>
        <input id="research-question" value={question} onChange={(e) => setQuestion(e.target.value)} maxLength={300} minLength={8} required
          className="min-w-0 flex-1 border border-rule bg-panel px-2 py-1 text-sm" placeholder="Ask the warehouse a question, in your own words" />
        <button type="submit" disabled={question.trim().length < 8} className="border border-rule px-3 py-1 text-sm disabled:opacity-50">Ask</button>
      </form>
      {note ? <p className="mt-2 text-xs text-muted" data-research-note="1">{note}</p> : null}
      {row && !row.card ? <p className="mt-2 text-xs text-muted" data-research-status={row.status}>Request {row.id}: {WORDS[row.status] ?? row.status}{row.note ? `: ${row.note}` : ""}.</p> : null}
      {row?.card ? <div className="mt-4"><ResearchAnswer card={{ ...row.card, question: row.card.question ?? question }} /></div> : null}
    </div>
  );
}
