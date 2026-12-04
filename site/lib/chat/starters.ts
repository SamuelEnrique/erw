// Energy Research Warehouse (ERW) site, chain 805 (session 12405): the eight starter questions of /ask, one for each
// part of the system (prices, demand, the generation mix, interchange, the interconnection queue, datacenters,
// emissions, one comparison across grids). None is about a battery (Samuel's ruling of 4 December 2026). A question
// stays here only when five askings of it on a local build were all right against the tables and all cited them; the
// figures of the day are on the review page (docs/reviews/scv-2026-12-04/window2.md).
export type Starter = { topic: string; question: string };

export const STARTERS: readonly Starter[] = [
  { topic: "prices", question: "What was the average real-time price at ERCOT's Houston hub over the last 7 days?" },
  { topic: "demand", question: "What was CAISO's highest hourly demand in the last 30 days, and when?" },
  { topic: "generation mix", question: "What share of ERCOT's electricity came from wind and solar last month?" },
  { topic: "interchange", question: "How much power did CAISO import on average over the last 7 days?" },
  { topic: "queues", question: "How many megawatts of solar are waiting in ERCOT's interconnection queue?" },
  { topic: "datacenters", question: "How many megawatts of large loads, such as datacenters, have asked ERCOT to connect?" },
  { topic: "emissions", question: "What was the carbon intensity of SPP's generation last month, in kg of CO2 per MWh?" },
  { topic: "across grids", question: "Which had the higher average real-time price yesterday, ERCOT's North hub or SPP's South hub?" },
];
