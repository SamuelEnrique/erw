// Chain 1010, item BAT-04 (session 49100; chain 1003's row C1003-24): what ERCOT's reserve prices did in the storm week
// of February 2021, beside the offer cap of the time and the cap that replaced it. One sentence pair, drawn in the year
// chart's tip (where the page said the prices stood close to the cap) and beside the stress test's repeats. Every figure
// is the page file's (lib/battery/storm.ts): the counts are the table's, the caps are their publishers' with a link.
// It states what the prices were and what the caps were. It gives no figure for a week under the lower cap: the model
// was not solved again on capped prices, so none is printed.
import { stormFacts } from "@/lib/battery/storm";

export function StormCap() {
  const f = stormFacts();
  return (
    <span data-storm-cap="1" data-storm-above={f.above} data-storm-hours={f.hours} data-storm-highest={f.highest} data-storm-cap-2021={f.cap2021} data-storm-cap-since={f.capSince}>
      In {f.above} of the {f.hours} hours of {f.days}, the day-ahead price of {f.service} cleared above the offer cap of the time,
      USD {f.cap2021} per MWh (<a href={f.cap2021Url}>{f.cap2021Source}</a>), and it reached USD {f.highest} per MW an hour
      (ERCOT&apos;s day-ahead prices, ERW table {f.table}). The cap was lowered to USD {f.capSince} per MWh from {f.capSinceDay}{" "}
      (<a href={f.capSinceUrl}>{f.capSinceSource}</a>).
    </span>
  );
}
