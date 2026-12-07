// Energy Research Warehouse (ERW) site, chain 805 (session 14505): one line beside a draft at /internal/findings, what
// the checks of the audit of 26 November 2026 found on the draft's own yearly file (lib/findingreview.ts). Words on
// hover only (the page standard). A flag names what to look at; nothing here approves or stops a draft.
import { Tip } from "@/components/tool/ToolPage";
import { REVIEW, reviewMeasures, reviewNotes, reviewWords, type ReviewRow } from "@/lib/findingreview";

const tipId = (id: string, part: string) => `${id}-${part}`.replace(/[^a-z0-9-]/gi, "-");

export function ReviewLine({ id, row }: { id: string; row: ReviewRow | null }) {
  if (!row) return null;
  const notes = reviewNotes(row);
  return (
    <p className="mb-2 text-xs" data-review-id={id} data-review-flags={row.flags.length} data-review-order={row.order}>
      Read again, {REVIEW.made}: <strong data-review-words={id}>{reviewWords(row)}</strong>
      {notes ? <span data-review-notes={id}> Noted: {notes}.</span> : null}
      <Tip label="what was measured" id={tipId(id, "review")}>
        {reviewMeasures(row)} A flag names what to look at before the sentence is used; it does not say the figure is wrong, and a draft with no flag is not approved.
      </Tip>
    </p>
  );
}
