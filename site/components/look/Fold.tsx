// Chain 820 (session 12801, the personal laptop): the look parts for the review of 6 December 2026
// (docs/reviews/scv-2026-12-04/look-parts.md). A Fold: a closed disclosure row that states its current value in its
// own summary ("Price years: the last twelve months"), ruled above and below, opening in place. Native <details>, so
// it opens with no script and by keyboard; a plain plus or minus marks it, never a chevron or a box.
import type { ReactNode } from "react";

export type FoldProps = {
  /** what the fold holds, as a noun in sentence case ("Price years") */
  label: string;
  /** the value the fold's contents are set to now, in words ("the last twelve months"); written after the label */
  value?: ReactNode;
  /** open when the page is drawn */
  open?: boolean;
  /** an id, so a link can open the fold by its hash */
  id?: string;
  /** folds that share a name open one at a time (the HTML name attribute of details) */
  name?: string;
  children: ReactNode;
};

export function Fold({ label, value, open, id, name, children }: FoldProps) {
  return (
    <details id={id} name={name} open={open} data-look="fold" className="group border-y border-rule [&+&]:border-t-0">
      <summary className="flex min-h-[44px] cursor-pointer list-none items-center gap-2 py-2 text-sm text-ink [&::-webkit-details-marker]:hidden">
        <span aria-hidden="true" className="w-[1ch] shrink-0 font-mono text-muted">
          <span className="group-open:hidden">+</span>
          <span className="hidden group-open:inline">{"−"}</span>
        </span>
        <span data-fold-label="1" className="font-medium">{label}{value !== undefined && value !== null ? ":" : ""}</span>
        {value !== undefined && value !== null ? <span data-fold-value="1">{value}</span> : null}
      </summary>
      <div className="pb-4 pl-[calc(1ch+8px)] pt-1">{children}</div>
    </details>
  );
}
