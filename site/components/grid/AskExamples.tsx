// Energy Research Warehouse (ERW) site, session 1157 (chain 077): the stored example answers under the Ask box of the
// Grid tool (/grid), for the grid on screen (lib/gridask.ts, data/grid_ask_examples.json). Each is an answer a recorded
// evaluation of /api/ask graded right, shown as stored, with each figure's source: the table, the filter of the call
// that returned it, and the day it was asked. Folded, one <details> each, so the live box above stays first. No model
// is called and no question is sent: these are stored texts, not figures read from the database, so they carry no
// data-check key (check-values has nothing to recompute in them). An example whose figures come from a table held for
// the grid today is not shown; in its place stand the live Ask's words for that read (lib/license.ts licenseReason).
import { examplesLine, gridAskExamples, runWords } from "@/lib/gridask";
import type { GridChoice } from "@/lib/gridtool";
import { Tip } from "@/components/tool/ToolPage";

const dayWords = (iso: string) => {
  const d = new Date(iso);
  return Number.isNaN(d.getTime()) ? iso.slice(0, 10) : new Intl.DateTimeFormat("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(d);
};

export function AskExamples({ grid, now = new Date() }: { grid: GridChoice; now?: Date }) {
  const { label, shown } = gridAskExamples(grid.slug, now);
  return (
    <section className="mt-8 border-t border-rule pt-3" data-grid-panel={`grid_ask_${grid.slug}`} data-ask-examples={shown.length} data-ask-stored="1" aria-labelledby={`ask-examples-${grid.slug}`}>
      {/* chain 800 (the Grid's look B, session 13041): the first-visit read's G5-8 and G5-9 as its second reader worded
          them; the line they replace (the count, graded right, a recorded evaluation, the figures as of that day) is the
          hover tip, word for word, so nothing is lost and lib/gridask.ts examplesLine is unchanged */}
      <h3 id={`ask-examples-${grid.slug}`} className="mb-1 font-serif text-base">Example answers</h3>
      <p className="mb-2 text-sm leading-relaxed text-ink" data-ask-examples-line="1">
        Answers this box gave earlier, each with its tables and the day it was asked. Opening one sends nothing.<Tip label="these answers" id={`ask-examples-tip-${grid.slug}`}>{examplesLine(shown.length, label)} Each is the text a recorded evaluation of this box stored, with the table and filter behind each figure and the day it was asked; nothing here is sent or asked again, so the figures are as of that day.</Tip>
      </p>
      {shown.map((e) => (
        <details key={e.id} className="border-b border-rule py-2 text-sm" data-ask-example={e.id} data-ask-example-held={e.held ? e.held.table : undefined}>
          <summary className="cursor-pointer text-accent">{e.question}</summary>
          {e.held ? (
            <p className="mt-2 leading-relaxed" data-ask-held={e.held.table}>
              {e.held.words}. The stored answer read <code className="font-mono">{e.held.table}</code>, which is held for {label} today, so it is not shown.
            </p>
          ) : (
            <>
              <p className="mt-2 whitespace-pre-line leading-relaxed" data-ask-example-answer="1">{e.answer}</p>
              {e.sources.length ? (
                <ul className="mt-2 space-y-1 text-xs leading-relaxed text-muted" data-ask-example-sources={e.sources.length}>
                  {e.sources.map((s, i) => (
                    <li key={i} data-ask-example-source={s.tables.join(",")}>
                      <span className="font-mono">{s.figures.join(", ")}</span>: {s.tables.map((t, j) => <span key={t}>{j ? ", " : ""}<code className="font-mono">{t}</code></span>)}, {s.tool}{s.filter ? <> with <span className="font-mono">{s.filter}</span></> : null}, read {dayWords(e.asked_at_utc)}.
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="mt-2 text-xs text-muted">No figure: the answer says what the warehouse does not hold.</p>
              )}
            </>
          )}
          <p className="mt-2 text-xs text-muted" data-ask-example-run={e.file}>
            From {runWords(e.run)}: <code className="font-mono">{e.file}</code>, question {e.question_id}.
          </p>
        </details>
      ))}
    </section>
  );
}
