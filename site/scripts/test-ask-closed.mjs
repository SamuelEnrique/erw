// Energy Research Warehouse (ERW) site, chain 805 (session 12410): window 3's hostile read A13. A review link's question
// may not read a battery or storage table: runTool refuses a call that names one, before any read, when the closed rule
// is given; without it the same call goes on as before (no table is read here: a refused call returns before the read).
//   node --import ./scripts/alias-register.mjs scripts/test-ask-closed.mjs
import { CLOSED_MESSAGE, CLOSED_TO_REVIEWER, closedArgsIn, closedCall, closedGuide, closedTablesIn, hideClosed, runTool } from "../lib/chat/tools.ts";
import * as P from "../lib/chat/panel.ts";   // session 13519 (LB45)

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

// session 13519 (the laptop's audit rows LB44 to LB46)
check(CLOSED_TO_REVIEWER.test("merchant_revenue_monthly"), "LB44: the seller's table is closed");
for (const [name, input] of [["query", { table: "caiso_reliability_daily", aggregation: "mean", variable: "battery_share_pct" }],
  ["query", { table: "energy_projects", aggregation: "count", entity: "queue:ercot:battery" }],
  ["query", { table: "energy_projects", aggregation: "count", where: { technology: ["solar", "Battery"] } }],
  ["query", { table: "eia860m_operating_generators", aggregation: "count", where: { technology: "BESS" } }],
  ["compare", { a: { table: "iso_rtm_hub_prices", aggregation: "mean" }, b: { table: "caiso_curtailment_profile", aggregation: "mean", variable: "battery_charging_mwh" } }]])
  check(closedCall(name, input, CLOSED_TO_REVIEWER), `LB46: ${JSON.stringify(input)} is closed`);
for (const [name, input] of [["query", { table: "generation_mix_hourly_profile", aggregation: "sum", variable: "storage_mwh" }],
  ["query", { table: "iso_rtm_hub_prices", aggregation: "mean", entity: "ercot:HB_HUBAVG" }], ["list_tables", {}]])
  check(!closedCall(name, input, CLOSED_TO_REVIEWER), `LB46: ${JSON.stringify(input)} stays open (a fuel mix keeps its storage group)`);
check(JSON.stringify(closedArgsIn("query", { table: "t", entity: "e", variable: "v", where: { a: "x", b: ["y", "z"], c: 3 } })) === '["e","v","x","y","z"]', "LB46: the values a call names");
const res = { result: [{ entity: "queue:ercot:battery", count: 3 }, { entity: "queue:ercot:solar", count: 9 }, { variable: "battery_share_pct", mean: 1 }, { count: 4 }] };
hideClosed("query", res, CLOSED_TO_REVIEWER);
check(JSON.stringify(res.result) === '[{"entity":"queue:ercot:solar","count":9},{"count":4}]', `LB46: a result loses its battery rows: ${JSON.stringify(res.result)}`);
const guide = "9. The site's economics pages and the tables behind them: the battery page (/cost-of-power/battery) reads battery_stack_monthly; the generator page (/cost-of-power/seller) reads merchant_revenue_monthly, whose battery rows (battery_4h_revenue_per_mw and its kin) are the generator page's rule for a battery; the datacenter page (/cost-of-power) reads cost_of_power_monthly.\n| What 1 MW earns | `merchant_revenue_monthly` (energy only) |\n| A hub's price | `iso_rtm_hub_prices` |\n\n## merchant_revenue_monthly (public, tier derived)\nWhat a merchant plant earned.\n\n## cost_of_power_monthly (public)\nWhat a MWh cost.";
const g = closedGuide(guide);
check(!/merchant_revenue|cost-of-power\/seller|battery page/.test(g) && g.includes("the datacenter page (/cost-of-power) reads cost_of_power_monthly") && g.includes("`iso_rtm_hub_prices`") && g.includes("## cost_of_power_monthly (public)\nWhat a MWh cost."), `LB44: the closed guide: ${g}`);

// session 13519 (LB45): a closed question's page_figures reads no battery or storage row of the board, and its words offer
// none (here and not in test-ask-panel.mjs, whose count of nine cases tests 137 and 5264 hold)
{
  const open = P.boardRows("ERCOT").filter((r) => P.closedBoardRow(r));
  check(open.length > 0, "LB45: the board holds battery rows for ERCOT");
  const found = P.pageFigures({ page: "board", find: "battery spread" }, "ercot", "ERCOT", true);
  check(!(found.rows ?? []).some((r) => /batter|storage/i.test(`${r.row} ${r.label}`)), `LB45: no battery row found: ${JSON.stringify(found.rows ?? found).slice(0, 300)}`);
  check(String(P.pageFigures({ page: "board", series: open[0].id }, "ercot", "ERCOT", true).error).includes("no row"), "LB45: a battery row by its id is not read");
  check(!P.pageFigures({ page: "board", series: open[0].id }, "ercot", "ERCOT").error, "LB45: open to the internal view as before");
  const d = P.unclosedWords(P.PAGE_TOOL.description);
  check(!/battery spreads/.test(d) && d.includes("day-ahead less real time, reserve prices"), "LB45: the tool's words offer no battery spread");
  check(P.unclosedWords("Use the tables of the guide first for ERCOT's prices, demand, generation and batteries.") === "Use the tables of the guide first for ERCOT's prices, demand and generation.", "LB45: the addendum offers no battery");
}

if (failed) { console.error(`${failed} failed`); process.exit(1); }
console.log("ok: a review link's question reads no battery or storage table");
