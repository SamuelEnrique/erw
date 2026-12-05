// Energy Research Warehouse (ERW) site, chain 805 (session 12404): Thesis Builder (/thesis), the strip "What a
// report covers" ("How a run works" until session 13505, first-visit FT13) above the reports: the seven stages of a report in order, each with one line and the kind of source it reads
// (site/lib/thesis/progress.ts, STAGES). A visual, read in fifteen seconds: numbered steps joined by a rule, the line
// under each, the source as a small caption. While a run is running, `at` marks the stage it is working on.
import { STAGES } from "@/lib/thesis/progress";

export function HowItWorks({ at = null, compact = false }: { at?: number | null; compact?: boolean }) {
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
