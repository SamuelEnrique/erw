// Energy Research Warehouse (ERW) site, chain 805 (session 12410): window 3's hostile read T12 and T14, the helpers the
// Thesis report draws with (lib/thesis/cells.ts).
//   node --import ./scripts/alias-register.mjs scripts/test-thesis-cells.mjs
import { erwSourceLine, oneAmount, publishersOf, sameAs } from "../lib/thesis/cells.ts";

let failed = 0;
const eq = (got, want, what) => { if (JSON.stringify(got) !== JSON.stringify(want)) { failed++; console.error("FAIL:", what, JSON.stringify(got)); } };

const SRC = [
  { source: "lbnl:queued_up", publisher: "Lawrence Berkeley National Laboratory (Berkeley Lab)", tables: "interconnection_durations_summary;lbnl_queue" },
  { source: "lbnl:gridtracker", publisher: "Lawrence Berkeley National Laboratory and GridTracker", tables: "interconnection_durations_summary" },
  { source: "erw:durations", publisher: "Energy Research Warehouse (ERW)", tables: "interconnection_durations_summary" },
];
eq(erwSourceLine("Source: ERW table interconnection_durations_summary, retrieved 4 December 2026.", SRC),
  "Source: Lawrence Berkeley National Laboratory (Berkeley Lab) and Lawrence Berkeley National Laboratory and GridTracker, via ERW table interconnection_durations_summary, retrieved 4 December 2026.",
  "an ERW table's line names its outside publishers, not the ERW");
eq(erwSourceLine("Source: ERW table unknown_table.", SRC), "Source: ERW table unknown_table.", "a table with no outside publisher: as it was");
eq(erwSourceLine("Source: U.S. Energy Information Administration (4 December 2026), x.", SRC), "Source: U.S. Energy Information Administration (4 December 2026), x.", "an EIA line as it was");
const real = publishersOf("interconnection_durations_summary");
if (!real.some((p) => /Berkeley/.test(p))) { failed++; console.error("FAIL: the registry names Berkeley Lab for interconnection_durations_summary", real); }

eq(oneAmount("66 million USD USD"), "66 million USD", "a currency written twice, once");
eq(oneAmount("49.5 million USD federal; 49.5 million USD recipient USD"), "49.5 million USD federal; 49.5 million USD recipient USD", "a currency after words other than itself stays");
eq(oneAmount("12 million USD"), "12 million USD", "a plain amount");
eq(oneAmount("not disclosed USD").missing, "not_disclosed", "no figure: the not disclosed mark");
eq(oneAmount({ missing: "not_held", note: "x" }).missing, "not_held", "a mark as it was");

const S = "Adding more features to grid-control platforms to help utilities manage increasingly complex interconnection challenges";
eq(sameAs(S, []), S, "the first time, the sentence");
eq(sameAs(S, ["other", S]).missing, "not_held", "the second time, a mark");
eq(sameAs("12 GW", ["12 GW"]), "12 GW", "a short value repeats as it is");

if (failed) { console.error(`${failed} failed`); process.exit(1); }
console.log("ok: Thesis report cells");
