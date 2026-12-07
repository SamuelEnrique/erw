// Energy Research Warehouse (ERW) site, chain 805 (session 12404): Thesis Builder (/thesis), the strip "What a
// report covers" ("How a run works" until session 13505, first-visit FT13) above the reports: the seven stages of a report in order, each with one line and the kind of source it reads
// (site/lib/thesis/progress.ts, STAGES). A visual, read in fifteen seconds: numbered steps joined by a rule, the line
// under each, the source as a small caption. While a run is running, `at` marks the stage it is working on.
import { RUN_STEPS, STAGES } from "@/lib/thesis/progress";

/** Session 14502 (Samuel's ruling of 6 December 2026: "how a run works, in order"): the steps of a run, drawn open as a
 *  numbered strip, so the page explains itself to a reader who starts no run. Each step is a numbered box joined to the
 *  next by a rule, a short name and one line (lib/thesis/progress.ts RUN_STEPS, the runner's own order). One column on a
 *  phone, the number beside the words; two columns from 640 px, four from 1280 px. No paragraph, no fold. */
export function RunSteps() {
  return (
    <ol className="m-0 grid list-none grid-cols-1 gap-x-5 gap-y-4 p-0 sm:grid-cols-2 xl:grid-cols-4" data-thesis-steps={RUN_STEPS.length}>
      {RUN_STEPS.map((s, i) => (
        <li key={s.id} className="grid min-w-0 grid-cols-[1.5rem_minmax(0,1fr)] gap-x-3 sm:block" data-thesis-step={s.id}>
          <div className="flex items-center gap-2">
            <span className="inline-flex h-6 w-6 shrink-0 items-center justify-center border border-ink bg-white font-mono text-xs tabular-nums text-ink" aria-hidden="true">{i + 1}</span>
            <span className="hidden h-px flex-1 bg-rule sm:block" aria-hidden="true" />
          </div>
          <div className="min-w-0 sm:mt-2">
            <p className="m-0 text-sm font-semibold leading-snug text-ink">{s.label}</p>
            <p className="m-0 mt-0.5 max-w-[68ch] text-xs leading-normal text-ink">{s.line}</p>
          </div>
        </li>
      ))}
    </ol>
  );
}

export function HowItWorks({ at = null, compact = false }: { at?: number | null; compact?: boolean }) {
  // chain 800 (session 13081, look B, from chain 820's wiring-thesis.patch): the page's strip is a plain numbered list
  // ruled between rows, drawn inside the page's Fold "What a report covers" (the Fold's summary carries the heading and
  // names the seven); the numbered boxes stay only in the compact strip of a running run (RunWatch.tsx)
  if (!compact) {
    return (
      <section aria-label="What a report covers" data-thesis-how="1">
        <ol className="m-0 list-none p-0">
          {STAGES.map((s, i) => (
            <li key={s.id} className="grid grid-cols-[2ch_minmax(0,1fr)] gap-x-2 border-b border-rule py-2 last:border-b-0" data-thesis-stage={s.id} aria-current={at === i ? "step" : undefined}>
              <span className="font-mono text-sm tabular-nums text-muted" aria-hidden="true">{i + 1}</span>
              <div className="min-w-0">
                <p className="m-0 max-w-[68ch] text-sm leading-snug"><span className="font-semibold">{s.label}</span>{". "}{s.line}</p>
                {s.reads ? <p className="m-0 mt-0.5 text-xs leading-snug text-muted">{s.reads}</p> : null}
              </div>
            </li>
          ))}
        </ol>
      </section>
    );
  }
  return (
    <section aria-label="What a report covers" className={compact ? "" : "mb-6"} data-thesis-how="1">
      {compact ? null : <h2 className="mb-3 text-sm font-semibold">What a report covers</h2>}
      <ol className="grid grid-cols-2 gap-x-3 gap-y-4 sm:grid-cols-4 lg:grid-cols-7">
        {STAGES.map((s, i) => {
          const on = at === i;
          const past = at !== null && i < at;
          return (
            <li key={s.id} className="relative min-w-0" data-thesis-stage={s.id} aria-current={on ? "step" : undefined}>
              <div className="flex items-center gap-2">
                <span
                  className={`inline-flex h-6 w-6 shrink-0 items-center justify-center border text-xs font-semibold tabular-nums ${on ? "border-accent bg-accent text-white" : past ? "border-ink bg-ink text-white" : "border-muted bg-white text-ink"}`}
                  aria-hidden="true"
                >
                  {i + 1}
                </span>
                <span className="text-sm font-semibold">{s.label}</span>
                <span className="hidden h-px flex-1 bg-rule lg:block" aria-hidden="true" />
              </div>
              {compact ? null : (
                <>
                  <p className="mt-1 text-xs leading-snug">{s.line}</p>
                  {/* session 13505 (first-visit FT10): a stage whose source is the lead's "cited sources" says nothing more */}
                  {s.reads ? <p className="mt-0.5 text-xs leading-snug text-muted">{s.reads}</p> : null}
                </>
              )}
            </li>
          );
        })}
      </ol>
    </section>
  );
}
