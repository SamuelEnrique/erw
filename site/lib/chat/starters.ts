// Energy Research Warehouse (ERW) site, chain 805 (session 12405): the eight starter questions of /ask, one for each
// part of the system (prices, demand, the generation mix, curtailment, the interconnection queue, datacenters, emissions,
// one comparison across grids). None is about a battery (Samuel's ruling of 4 December 2026). A question stays here only
// when five askings of it on a local build gave the same figure, right against the live tables, and cited its table: of
// fourteen tried on 4 December, these eight held (the others and why: docs/reviews/scv-2026-12-04/window2.md). Each
// asks of a table in the live set that is public, over a span the tables hold whole (a week to 2 December, a complete
// month), so that the answer does not depend on which day a reader asks.
export type Starter = { topic: string; question: string };

export const STARTERS: readonly Starter[] = [
  { topic: "prices", question: "What was the average real-time price at ERCOT's Houston hub over the last 7 days?" },
  { topic: "demand", question: "What was CAISO's highest hourly demand in the last 30 days, and when?" },
  { topic: "generation mix", question: "By ERCOT's own count, how much electricity did its wind farms generate over the last 7 days?" },
  { topic: "curtailment", question: "How much solar and wind power did CAISO curtail last month?" },
  { topic: "queues", question: "How many megawatts of solar are waiting in ERCOT's interconnection queue?" },
  { topic: "datacenters", question: "What did power cost a datacenter running around the clock at ERCOT's hub average last month, in the real-time market?" },
  { topic: "emissions", question: "What was the carbon intensity of SPP's generation in the latest complete month, in kg of CO2 per MWh?" },
  { topic: "across grids", question: "Which had the higher average real-time price over the last 7 days, ERCOT's Houston hub or CAISO's SP15?" },
];
