// Energy Research Warehouse (ERW) site, chain 805 (session 12410): window 3's hostile read A13. A review link's question
// may not read a battery or storage table: runTool refuses a call that names one, before any read, when the closed rule
// is given; without it the same call goes on as before (no table is read here: a refused call returns before the read).
//   node --import ./scripts/alias-register.mjs scripts/test-ask-closed.mjs
import { CLOSED_MESSAGE, CLOSED_TO_REVIEWER, closedTablesIn, runTool } from "../lib/chat/tools.ts";

let failed = 0;
const check = (ok, what) => { if (!ok) { failed++; console.error("FAIL:", what); } };

for (const t of ["battery_stack_monthly", "caiso_battery_storage", "storage_buildout_monthly", "eia930_all_storage", "shoulder_hours_monthly"])
  check(CLOSED_TO_REVIEWER.test(t), `${t} is closed to a reviewer`);
for (const t of ["iso_rtm_hub_prices", "eia930_all_demand", "cost_of_power_monthly", "carbon_intensity_hourly", "caiso_curtailment_monthly"])
  check(!CLOSED_TO_REVIEWER.test(t), `${t} stays open`);

check(JSON.stringify(closedTablesIn("query", { table: "battery_stack_monthly" })) === '["battery_stack_monthly"]', "query names its table");
check(JSON.stringify(closedTablesIn("compare", { a: { table: "iso_rtm_hub_prices" }, b: { table: "eia930_all_storage" } })) === '["iso_rtm_hub_prices","eia930_all_storage"]', "compare names both");
check(closedTablesIn("list_tables", {}).length === 0, "list_tables names none");

for (const [name, input] of [["query", { table: "battery_stack_monthly", aggregation: "mean" }], ["describe_table", { table: "caiso_battery_storage" }],
  ["compare", { a: { table: "iso_rtm_hub_prices", aggregation: "mean" }, b: { table: "eia930_all_storage", aggregation: "mean" } }]]) {
  const r = await runTool(name, input, null, CLOSED_TO_REVIEWER);
  check(r.isError === true && r.out.error === CLOSED_MESSAGE, `${name} of a closed table is refused: ${JSON.stringify(r)}`);
}

if (failed) { console.error(`${failed} failed`); process.exit(1); }
console.log("ok: a review link's question reads no battery or storage table");
