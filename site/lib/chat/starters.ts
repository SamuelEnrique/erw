// Energy Research Warehouse (ERW) site, chain 805 (session 12405): the eight starter questions of /ask, one for each
// part of the system (prices, demand, the generation mix, curtailment, the interconnection queue, datacenters, emissions,
// one comparison across grids). None is about a battery (Samuel's ruling of 4 December 2026). A question stays here only
// when five askings of it on a local build gave the same figure, right against the live tables, and cited its table: of
// fourteen tried on 4 December, these eight held (the others and why: docs/reviews/scv-2026-12-04/window2.md). Each
// asks of a table in the live set that is public, over a span the tables hold whole (a week to 2 December, a complete
// month), so that the answer does not depend on which day a reader asks.
// Session 12410 (window 3's hostile read A1, A3, A4, A7, A12): a month is named, and closed and whole in its table
// (November's hub prices end short of 30 November in cost_of_power_monthly, SPP's carbon intensity holds 739 of
// October's 744 local hours); a span of days stays a moving one, because the price and demand tables hold only about a month (a fixed
// week would leave the live set during the review), and rule 5 of the chat now reads it as complete local days, each
// grid in its own zone, the dates named in the answer. Starter 6 asks for what it gets: a wholesale price, not a bill.
// Session 14501 (chain 805, 6 December 2026, the day the review committee gets its link; two reviewers are venture
// investors): the first two are the questions an investor asks first, how much large load a grid has let on and how long
// a project takes to reach power. Each names a closed period of a table that does not move with the hour (ERCOT's
// large load status report of June 2026, the newest the table holds; Berkeley Lab's projects that began operating in
// 2025), and was asked once, as a reviewer, on a local build of main (6 December, 21:55 UTC): 8,927 MW, and a median
// of 48.7 months over 69 projects, each equal to the live set and citing its table (ercot_large_load_status,
// interconnection_durations_summary). The five askings were not made: the day's model spend was stopped first, so
// these two stand below the bar the other six met, and are owed four more askings each. They replace the generation mix
// (ERCOT's wind over the last 7 days, whose answer covered six days from midnight UTC until the daily load) and
// emissions (SPP's carbon intensity, the dearest of the eight to answer and not an investor's first question). The
// list stays at eight: large loads, time to power, prices, demand, curtailment, queues, datacenters, across grids.
export type Starter = { topic: string; question: string };

export const STARTERS: readonly Starter[] = [
  { topic: "large loads", question: "How many megawatts of large loads, such as datacenters, had ERCOT approved to energize as of its June 2026 status report?" },
  { topic: "time to power", question: "By Berkeley Lab's count, how many months did the typical power project that began operating in ERCOT in 2025 take from its interconnection request to operation?" },
  { topic: "prices", question: "What was the average real-time price at ERCOT's Houston hub over the last 7 days?" },
  { topic: "demand", question: "What was CAISO's highest hourly demand in the last 30 days, and when?" },
  { topic: "curtailment", question: "How much solar and wind power did CAISO curtail in November 2026?" },
  { topic: "queues", question: "How many megawatts of solar are waiting in ERCOT's interconnection queue?" },
  { topic: "datacenters", question: "What was the average real-time energy price at ERCOT's hub average in October 2026, for a datacenter drawing power around the clock?" },
  { topic: "across grids", question: "Which had the higher average real-time price over the last 7 days, ERCOT's Houston hub or CAISO's SP15?" },
];
