// Chain 1010, item BAT-04 (session 49100; chain 1003's row C1003-24): what ERCOT's reserve prices did in the storm week
// of February 2021, beside the offer cap of the time and the cap that replaced it. One sentence pair, drawn in the year
// chart's tip (where the page said the prices stood close to the cap) and beside the stress test's repeats. Every figure
// is the page file's (lib/battery/storm.ts): the counts are the table's, the caps are their publishers' with a link.
// It states what the prices were and what the caps were. It gives no figure for a week under the lower cap: the model
// was not solved again on capped prices, so none is printed.
// (BAT-04's second commit, lane gen: StormCapped below gives that figure. The model's own day solver was run on the
// storm window with every price held to the cap since 2022, and the two sums are in the page file. The owner's list
// asked for a repeat held to a figure under a rule that lowers the cap again after twelve hours; that figure could not
// be worked out again from the rows, so it is not printed and the repeats are not changed.)
import { stormCapped, stormFacts } from "@/lib/battery/storm";

/** What the model gives the battery in view for the storm's days with every price held to the cap since 2022, beside
 * what it gives at the prices as they cleared. Drawn beside the stress test's repeats; nothing when the file has no
 * such battery. */
export function StormCapped({ strat, dur }: { strat: string; dur: number }) {
  const f = stormCapped(strat, dur);
  if (!f) return null;
  return (
    <span data-storm-capped={f.capped.toFixed(2)} data-storm-cleared={f.cleared.toFixed(2)}>
      With every hour&apos;s price for energy and for each reserve held to that cap of USD {f.cap}, the model gives this battery
      USD {f.cappedWords} per kW for the {f.days} days of the storm ({f.when}) at its own settings, not {f.clearedWords}. That is
      a flat cap and nothing more, and the repeats on this page are not held to it: each still pays the prices as they cleared.
    </span>
  );
}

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
