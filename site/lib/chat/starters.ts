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
export type Starter = { topic: string; question: string };

export const STARTERS: readonly Starter[] = [
  { topic: "prices", question: "What was the average real-time price at ERCOT's Houston hub over the last 7 days?" },
  { topic: "demand", question: "What was CAISO's highest hourly demand in the last 30 days, and when?" },
  { topic: "generation mix", question: "By ERCOT's own count, how much electricity did its wind farms generate over the last 7 days?" },
  { topic: "curtailment", question: "How much solar and wind power did CAISO curtail in November 2026?" },
  { topic: "queues", question: "How many megawatts of solar are waiting in ERCOT's interconnection queue?" },
  { topic: "datacenters", question: "What was the average real-time energy price at ERCOT's hub average in October 2026, for a datacenter drawing power around the clock?" },
  { topic: "emissions", question: "What was the carbon intensity of SPP's generation in September 2026, in kg of CO2 per MWh?" },
  { topic: "across grids", question: "Which had the higher average real-time price over the last 7 days, ERCOT's Houston hub or CAISO's SP15?" },
];
