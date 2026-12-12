// Energy Research Warehouse (ERW) site, chain 870 (session 17020, Samuel's part C of 11 December 2026): the figures
// /internal/ask prints against the public ceilings, summed the way the database decides.
//
// site_ask_admit (migration 035, session 314) decides whether Ask answers. It sums the spend of the public steps alone:
// every row of site_api_calls whose step is not site_ask_eval, today (UTC) for the day ceiling and from the first of the
// month for the month ceiling, and it closes the tools while a public call of the current month has no price. Until this
// file the page summed every step, so an evaluation's spend (window 1's tests on 11 December) made the "Today" line say
// "reached: not answering" while Ask answered. The page now prints the public figure that decides, and the evaluation's
// own spend on a line of its own, against its own ceiling (ASK_EVAL_DAILY_USD, lib/chat/limits.ts, admitEvaluation).
// No request, no write: a pure function of the rows internal_ask_spend returns.

export const EVAL_STEP = "site_ask_eval";   // the same word as lib/chat/limits.ts and migration 035

export type SpendRow = { day: string; step: string; usd: number | string | null; unpriced?: number | string | null };

export type Deciding = {
  /** the public steps' spend today, as site_ask_admit sums it for the day ceiling */
  day: number;
  /** the public steps' spend this month, as site_ask_admit sums it for the month ceiling */
  month: number;
  /** the public steps' calls this month with no price: one closes the tools (site_ask_admit's reason "unpriced") */
  unpricedMonth: number;
  /** the evaluation's spend today and this month, which no public ceiling counts */
  evalDay: number;
  evalMonth: number;
};

const n = (v: number | string | null | undefined) => (v === null || v === undefined || v === "" ? 0 : Number(v) || 0);

/** The figures that decide, from internal_ask_spend's rows (one a UTC day and step) and today's UTC day. */
export function deciding(rows: SpendRow[], today: string): Deciding {
  const month = today.slice(0, 7);
  const out: Deciding = { day: 0, month: 0, unpricedMonth: 0, evalDay: 0, evalMonth: 0 };
  for (const r of rows) {
    if (!r.day.startsWith(month)) continue;
    const isEval = r.step === EVAL_STEP;
    if (isEval) {
      out.evalMonth += n(r.usd);
      if (r.day === today) out.evalDay += n(r.usd);
      continue;
    }
    out.month += n(r.usd);
    out.unpricedMonth += n(r.unpriced);
    if (r.day === today) out.day += n(r.usd);
  }
  return out;
}

/** The state word of a ceiling line: as site_ask_admit compares (spend at or above the ceiling closes the tools). */
export function stateOf(spent: number, ceiling: number | null | undefined): string {
  if (ceiling === null || ceiling === undefined) return "no ceiling set";
  return spent >= ceiling ? "reached: not answering" : "under";
}
