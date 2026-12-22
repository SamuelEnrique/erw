// Chain 800, session 14000 (look B, the mockup "Ask": the question at the left, an answer at the right). Until the reader's
// first answer comes, the right of /ask shows one answer this box gave earlier, stored as given: an ERCOT answer from the
// Grid tool's stored examples (lib/gridask.ts, data/grid_ask_examples.json, the ones a recorded evaluation graded right),
// with the table and filter behind each figure and the day it was asked. No model is called and nothing is sent; the
// figures are the stored text's, as of that day, so they carry no data-check key (as components/grid/AskExamples.tsx).
// An answer whose table is held for the grid today is never chosen; with none left, nothing is drawn.
import { gridAskExamples, runWords, type ShownExample } from "@/lib/gridask";
import { Tip } from "@/components/tool/ToolPage";

const PREFER = "s302:q02";   // the load-weighted real-time price at HB_HUBAVG: the figure the Datacenters page computes
const dayWords = (iso: string) => {
  const d = new Date(iso);
  return Number.isNaN(d.getTime()) ? iso.slice(0, 10) : new Intl.DateTimeFormat("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(d);
};

export function pickStored(shown: ShownExample[]): ShownExample | null {
  const usable = shown.filter((e) => !e.held && e.sources.length > 0);
  return usable.find((e) => e.id === PREFER) ?? usable[0] ?? null;
}

export function StoredAnswer({ now = new Date() }: { now?: Date }) {
  const e = pickStored(gridAskExamples("ercot", now).shown);
  if (!e) return null;
  return (
    <section className="mt-6 border-t border-rule pt-4" data-ask-stored-answer={e.id} aria-labelledby="ask-stored-q">
      <p className="m-0 text-xs text-muted">An answer this box gave on {dayWords(e.asked_at_utc)}, stored as given</p>
      <p id="ask-stored-q" className="m-0 mt-1 max-w-[68ch] font-serif text-lg font-semibold leading-snug text-ink">{e.question}</p>
      <p className="m-0 mt-3 max-w-[68ch] whitespace-pre-line text-base leading-relaxed" data-ask-stored-text="1">{e.answer}</p>
      <ul className="m-0 mt-3 list-none space-y-1 p-0 text-xs leading-relaxed text-muted" data-ask-stored-sources={e.sources.length}>
        {e.sources.map((s, i) => (
          <li key={i}>
            Source of <span className="font-mono">{s.figures.join(", ")}</span>: {s.tables.map((t, j) => <span key={t}>{j ? ", " : ""}<code className="font-mono">{t}</code></span>)}, {s.tool}{s.filter ? <> with <span className="font-mono">{s.filter}</span></> : null}, read {dayWords(e.asked_at_utc)}.
          </li>
        ))}
      </ul>
      <p className="m-0 mt-2 text-xs text-muted" data-ask-stored-run={e.file}>
        {/* the run, its file and question in the hover, word for word (a cold read: the path read as plumbing on a first screen) */}
        Nothing here is sent or asked again. Ask your own at the left.<Tip label="where this answer is stored" id="ask-stored-run">From {runWords(e.run)}: {e.file}, question {e.question_id}.</Tip>
      </p>
    </section>
  );
}
