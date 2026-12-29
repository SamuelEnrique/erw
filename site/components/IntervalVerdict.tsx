import { dayVerdict, intervalVerdict, type Placebo } from "@/lib/eventplacebo";

// Chain 1010 (ECO-03): what an event page says of its pooled interval and of its chart's dots. Until then the page
// read "The interval excludes zero." where it did, as if that settled that the event moved demand. The interval treats
// days as independent; tested on ordinary stretches of days it excludes zero more than half the time
// (lib/eventplacebo.ts, which reads the test's file). `file` is for a test; the page gives none.

/** After the pooled estimate. Where the interval includes zero the page still says so, as it did. */
export function IntervalVerdict({ clear, file }: { clear: boolean; file?: Placebo }) {
  const v = intervalVerdict(file);
  return (
    <>
      {clear ? null : <>The interval includes zero: the effect cannot be told apart from the baseline days&apos; own variation.{" "}</>}
      <span data-interval-verdict={v.kind} title={v.why}>{v.words}</span>
    </>
  );
}

/** Under the chart of the days, after the legend of its dots. */
export function DayVerdict({ file }: { file?: Placebo }) {
  const v = dayVerdict(file);
  return <span data-day-verdict={`${v.lo},${v.hi}`}>{v.words}</span>;
}
