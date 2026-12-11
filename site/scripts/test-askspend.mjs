// Energy Research Warehouse (ERW) site, chain 870 (session 17020): the public figures /internal/ask prints against the
// ceilings are summed as site_ask_admit sums them (migration 035: every step but site_ask_eval), on written rows.
// No request, no package.
//
//   node --import ./scripts/alias-register.mjs scripts/test-askspend.mjs     (from site/)
//
// Exit 0 when every case holds, 1 otherwise.
import { deciding, stateOf, EVAL_STEP } from "../lib/askspend.ts";

let ran = 0;
const failed = [];
const near = (a, b, what) => { ran += 1; if (Math.abs(a - b) > 1e-9) failed.push(`${what}: ${a} is not ${b}`); };
const eq = (a, b, what) => { ran += 1; if (a !== b) failed.push(`${what}: ${JSON.stringify(a)} is not ${JSON.stringify(b)}`); };

// The case of 11 December 2026 at 18:15 UTC (friday.md, "Read item 3 with care"): the evaluation spent USD 3.6337 today,
// the public steps nothing; the page said "reached" while Ask answered.
const rows = [
  { day: "2026-12-11", step: "site_ask_eval", usd: "3.6337", unpriced: 0 },
  { day: "2026-12-11", step: "site_ask", usd: 0, unpriced: 0 },
  { day: "2026-12-10", step: "site_ask", usd: "0.21", unpriced: 0 },
  { day: "2026-12-10", step: "site_ask_eval", usd: "4.57", unpriced: 0 },
  { day: "2026-12-02", step: "site_ask_ercot", usd: "0.57", unpriced: 0 },
  { day: "2026-11-30", step: "site_ask", usd: "9.99", unpriced: 2 },          // last month: no ceiling counts it
];
const d = deciding(rows, "2026-12-11");
near(d.day, 0, "today's public spend leaves the evaluation out");
near(d.month, 0.78, "the month's public spend: 0.21 + 0.57");
near(d.evalDay, 3.6337, "the evaluation's day is on its own line");
near(d.evalMonth, 8.2037, "the evaluation's month");
eq(d.unpricedMonth, 0, "an unpriced call of last month does not close the tools");
eq(stateOf(d.day, 3), "under", "the day line says under while Ask answers");
eq(stateOf(3, 3), "reached: not answering", "at the ceiling the tools close, as site_ask_admit compares (>=)");
eq(stateOf(1, null), "no ceiling set", "no ceiling");

// a public call of this month with no price is counted (site_ask_admit closes the tools on it); an evaluation's is not
const u = deciding([
  { day: "2026-12-05", step: "site_ask", usd: null, unpriced: 1 },
  { day: "2026-12-05", step: EVAL_STEP, usd: null, unpriced: 3 },
  { day: "2026-12-11", step: "site_ask_ercot", usd: "1.25", unpriced: 0 },
], "2026-12-11");
eq(u.unpricedMonth, 1, "the public unpriced calls of the month");
near(u.day, 1.25, "Ask ERCOT counts against the public day");
near(u.month, 1.25, "and the public month");

if (failed.length) { for (const f of failed) console.log("FAIL " + f); }
console.log(`${ran - failed.length} of ${ran} cases hold`);
process.exit(failed.length ? 1 : 0);
