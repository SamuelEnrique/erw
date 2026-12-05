// Chain 820 (session 12801, the personal laptop): the look parts (docs/reviews/scv-2026-12-04/look-parts.md).
// HeadlineFigure: one figure very large in the serif and cardinal, its unit beside it in ink; up to two secondary
// figures beside it in mono, each with a one-line label; one sentence under it, at most 68 characters a line. No box,
// no edge, no tint: the figure is told by its size and its place. Every figure arrives as words already written by the
// page from its table; this part writes no number of its own.
import type { ReactNode } from "react";

export type SecondaryFigure = {
  /** the figure as the page writes it ("61.20"), or a client part that writes it (a figure scenario A sets) */
  value: ReactNode;
  /** its unit, beside it in the captions grey ("per MWh"); optional */
  unit?: string;
  /** one line, sentence case ("A bad month, the worst tenth") */
  label: string;
};

export type HeadlineFigureProps = {
  /** the figure ("47.80"); a figure the warehouse does not hold is written by the page ("not held"). Chain 800 (the
   *  Grid's look B, session 13041): or a page's own figure part (a Num with its check key and hover), as a secondary
   *  figure may be, so a figure moved into the part keeps its check key */
  value: ReactNode;
  /** its unit, in ink beside it ("USD per MWh") */
  unit: string;
  /** what the figure is, one line over it in the captions grey, as each secondary figure's label ("Market energy, last twelve months") */
  label: string;
  /** at most two; a third is not drawn */
  secondary?: SecondaryFigure[];
  /** one sentence under the figures */
  sentence?: ReactNode;
  /** the page's check key for the figure (data-stat), which scripts/check-values.mjs reads */
  stat?: string;
  /** the source line under it: the tables the figures are read from (12 px, the captions grey) */
  source?: ReactNode;
};

export const MAX_SECONDARY = 2;

export function HeadlineFigure({ value, unit, label, secondary = [], sentence, stat, source }: HeadlineFigureProps) {
  const two = secondary.slice(0, MAX_SECONDARY);
  return (
    <div data-look="headline-figure">
      <div className="flex flex-wrap items-end gap-x-12 gap-y-4">
        <p className="m-0">
          {/* session 12819: the label is shown, as the secondary figures' are (it was screen-reader text, so a reader saw a
              bare figure); it comes first, so a screen reader hears it before the figure */}
          <span data-headline-label="1" className="mb-1 block text-xs text-muted">{label}</span>
          <span data-headline-value="1" data-stat={stat} className="font-serif text-[44px] font-semibold leading-none text-accent sm:text-[64px]">{value}</span>
          <span data-headline-unit="1" className="ml-2 font-serif text-[20px] font-semibold text-ink sm:text-[24px]">{unit}</span>
        </p>
        {two.length ? (
          <dl className="m-0 flex flex-wrap gap-x-10 gap-y-3">
            {two.map((s) => (
              <div key={s.label} data-secondary="1" className="flex flex-col">
                <dt className="whitespace-nowrap text-xs text-muted">{s.label}</dt>
                <dd className="m-0 whitespace-nowrap font-mono text-[20px] text-ink">
                  {s.value}{s.unit ? <span className="ml-1 font-sans text-xs text-muted">{s.unit}</span> : null}
                </dd>
              </div>
            ))}
          </dl>
        ) : null}
      </div>
      {sentence ? <p data-headline-sentence="1" className="mb-0 mt-3 max-w-[68ch] font-serif text-[20px] font-semibold leading-[1.35] text-ink">{sentence}</p> : null}
      {source ? <p data-source="1" className="mb-0 mt-2 max-w-[68ch] text-xs text-muted">{source}</p> : null}
    </div>
  );
}
