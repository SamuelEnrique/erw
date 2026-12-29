// Energy Research Warehouse (ERW) site, chain 1010 (AIE-15): what the Ask page says of the one time Ask was measured on
// questions it had not seen. The counts are those of site/data/ask_heldout.json, which
// warehouse/chat/eval/heldout_summary.py writes from the run's grades (session 6192, 14 November 2026); nothing is typed
// here. Pure: no file read, no request, so the page and a test read the same words.

export type AskHeldout = {
  day: string;        // the UTC day the set was asked, YYYY-MM-DD
  in_set: number;     // questions written for the set
  asked: number;      // asked before the API key's limit stopped the run
  answered: number;   // of those, the ones that came back with an answer
  right: number;      // answered and right by the committed keys
  wrong: number;
  no_answer: number;  // asked, and ended in the API's error
  not_asked: number;
};

const dayWords = (iso: string) =>
  new Date(`${iso}T00:00:00Z`).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });

/** The sentence under the Ask page's lead. */
export function askMeasuredWords(h: AskHeldout): string {
  return `On ${dayWords(h.day)} Ask answered ${h.answered} questions it had not seen, ${h.right} of them right. Its rules have changed since.`;
}

/** The hover's words: how many were written, asked and left, and that the figure is not of today's Ask. */
export function askMeasuredWhy(h: AskHeldout): string {
  return (
    `${h.in_set} questions were written after the last mends and never asked before. ${h.asked} were asked before the API key reached its limit: ` +
    `${h.answered} came back with an answer, ${h.right} right and ${h.wrong} wrong, and ${h.no_answer} ended in an error. ` +
    `${h.not_asked} were never asked. The rules Ask answers by have been changed since that day, so this is not a measure of Ask as it stands.`
  );
}
