// Energy Research Warehouse (ERW) site, chain 805 (session 12410, window 3's hostile read, rows R1 and L1): what Research
// leaves out for a reader who is not the internal view (site/lib/researchhide.ts), without a server and without a network.
//
//   node --import ./scripts/alias-register.mjs scripts/test-research-no-battery.mjs
//
// Sample cards, catalogue entries, tables, templates, weeks and Digest charts are put to the filter: every battery or
// storage one is left out, every other one is kept, and a week's model-and-cost note is emptied. Then the committed
// finding cards and catalogue (site/data/findings/) are read: the four battery cards and the three battery entries go,
// the others stay. Exits 1 on the first failure.
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const h = await import("../lib/researchhide.ts");
const site = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");

let n = 0;
const test = (name, f) => { f(); n += 1; console.log(`ok   ${name}`); };

test("a battery card is left out by its id, its title or a table it read", () => {
  assert.equal(h.cardShown({ id: "batteries_lunch_grids", card_id: "batteries_lunch_grids", title: "BATTERIES ATE THEIR OWN LUNCH? FIVE GRIDS", tables: [] }), false);
  assert.equal(h.cardShown({ id: "siting_battery_swing", card_id: "siting_battery_swing", title: "WHERE A BATTERY'S DAY SWINGS MOST", tables: ["node_basis_daily"] }), false);
  assert.equal(h.cardShown({ id: "x", card_id: "x", title: "A question", tables: ["caiso_curtailment_daily", "caiso_battery_storage"] }), false);
  assert.equal(h.cardShown({ id: "x", card_id: "x", title: "A question", tables: ["storage_buildout_monthly"] }), false);
});

test("a card about something else is kept", () => {
  assert.equal(h.cardShown({ id: "gas_sets_price", card_id: "gas_sets_price", title: "GAS SETS THE PRICE LESS OFTEN?", tables: ["ercot_all_hub_prices_history", "eia_fuel_spot_prices"] }), true);
  assert.equal(h.cardShown({ id: "queue_divorce", title: "TILL QUEUE DO US PART", tables: ["lbnl_interconnection_queue"] }), true);
});

test("the Ask form's tables: no battery or storage table", () => {
  const kept = ["battery_stack_monthly", "caiso_battery_storage", "storage_buildout_monthly", "ercot_all_hub_prices_history", "eia_fuel_spot_prices"].filter(h.tableShown);
  assert.deepEqual(kept, ["ercot_all_hub_prices_history", "eia_fuel_spot_prices"]);
});

test("templates and result rows: a battery one is left out", () => {
  assert.equal(h.templateShown({ template: "storage_evening_peak", title: "Batteries and the evening peak" }), false);
  assert.equal(h.templateShown({ template: "watch_dam_awards", title: "What Texas's storage resources were awarded day-ahead" }), false);
  assert.equal(h.templateShown({ template: "peak_premium_block", title: "Peak premium" }), true);
  // chain 800, session 13060 (row LA2): a template named for a held grid is not shown; one that only reads a held grid's table among others is
  assert.equal(h.templateShown({ template: "watch_nyiso_reg", title: "NYISO regulation, day-ahead" }), false);
  assert.equal(h.templateShown({ template: "peak_premium_block", title: "Peak premium by time of day", tables: ["iso_rtm_hub_prices", "nyiso_rtm_zone_prices"] }), true);
  assert.equal(h.templateShown({ template: "watch_ulsd_ny", title: "New York Harbor diesel" }), true);
});

const week = (over) => ({ week: "2026-W45", template: "watch_wti", title: "WTI crude oil", subtitle: "", note: "", caption: "", note_by: "model claude-sonnet-5-5, literal-number check passed (attempt 1), USD 0.0090",
  source_line: "", citations: [], tables: ["eia_fuel_spot_prices"], params: {}, headline: { label: "", value: 1, unit: "", period: "" }, notability_z: 1, percentile: 50, history_n: 9,
  files: {}, option: {}, rule: "", also_moved: [{ template: "watch_storage_buildout_ercot", title: "Battery storage in operation in Texas", score: 1, new_this_week: false, finding: "ERCOT operating battery storage" },
    { template: "watch_crude_exports", title: "US crude oil exports", score: 1, new_this_week: false, finding: "US crude oil exports" }], ...over });

test("a week's battery chart is not shown; another week is, without its note and its battery measures", () => {
  assert.equal(h.weekShown(week({ template: "watch_battery_discharge_us", title: "Batteries discharging, Lower 48" })), false);
  assert.equal(h.weekShown(undefined), false);
  const w = week({});
  assert.equal(h.weekShown(w), true);
  const r = h.weekForReader(w);
  assert.equal(r.note_by, "");
  assert.deepEqual(r.also_moved.map((m) => m.template), ["watch_crude_exports"]);
  assert.match(w.note_by, /USD/);   // the internal view's copy is left as it was
});

test("the analysis bundle for a reader: no battery week, template, gallery entry, result or pick", () => {
  const a = {
    weeks: { "2026-W44": week({ week: "2026-W44" }), "2026-W45": week({ template: "watch_battery_discharge_us", title: "Batteries discharging, Lower 48" }) },
    results: { "2026-W45": { week: "2026-W45", picked: "watch_battery_discharge_us", skipped: [{ template: "watch_battery_model_ercot", reason: "no rows" }, { template: "watch_wti", reason: "old" }],
      results: [{ template: "watch_battery_discharge_us", title: "Batteries discharging, Lower 48", headline: { label: "Battery discharge" } }, { template: "watch_wti", title: "WTI crude oil", headline: { label: "WTI" } }] } },
    templates: [{ template: "storage_evening_peak", title: "Batteries and the evening peak", tables: [] }, { template: "peak_premium_block", title: "Peak premium", tables: [] }],
    gallery: { computed_at: "x", templates: [{ template: "storage_evening_peak", title: "Batteries and the evening peak" }, { template: "deals_by_month", title: "Deals" }] },
  };
  const r = h.analysisForReader(a);
  assert.deepEqual(Object.keys(r.weeks), ["2026-W44"]);
  assert.equal(r.weeks["2026-W44"].note_by, "");
  assert.equal(r.results["2026-W45"].picked, "");
  assert.deepEqual(r.results["2026-W45"].results.map((x) => x.template), ["watch_wti"]);
  assert.deepEqual(r.results["2026-W45"].skipped.map((x) => x.template), ["watch_wti"]);
  assert.deepEqual(r.templates.map((t) => t.template), ["peak_premium_block"]);
  assert.deepEqual(r.gallery.templates.map((t) => t.template), ["deals_by_month"]);
  assert.equal(r.gallery.computed_at, "x");
  assert.equal(JSON.stringify(r).match(/batter|storage/i), null);
});

test("a Digest chart of a battery table or title is not shown", () => {
  assert.equal(h.digestShown({ title: "RECORD HIGH", fact: "A record", table: "storage_buildout_monthly" }), false);
  assert.equal(h.digestShown({ title: "BATTERY STORAGE IN OPERATION IN TEXAS", fact: "", table: "x" }), false);
  assert.equal(h.digestShown({ title: "HENRY HUB", fact: "Gas at 3 USD", table: "eia_fuel_spot_prices" }), true);
});

test("the committed cards and catalogue: the battery ones go, the others stay", () => {
  const dir = path.join(site, "data", "findings");
  const cards = fs.readdirSync(dir).filter((f) => f.endsWith(".json") && f !== "catalogue.json").map((f) => JSON.parse(fs.readFileSync(path.join(dir, f), "utf8")));
  const gone = cards.filter((c) => !h.cardShown(c)).map((c) => c.card_id).sort();
  for (const id of ["batteries_curtailment", "batteries_curtailment_hourly", "batteries_lunch", "batteries_lunch_grids", "siting_battery_swing"]) {
    if (cards.some((c) => c.card_id === id)) assert.ok(gone.includes(id), id);
  }
  // session 30080: the two cards that hold the Texas commission's transmission charge go too, until its permission or the owner's word
  for (const id of ["siting_gigawatt", "siting_flexible"]) assert.ok(gone.includes(id), id);
  for (const id of ["gas_sets_price", "who_rescues_whom", "negative_prices_west"]) {
    if (cards.some((c) => c.card_id === id)) assert.ok(!gone.includes(id), id);
  }
  for (const c of cards.filter((x) => h.cardShown(x))) assert.equal(/batter|storage/i.test(`${c.card_id} ${c.title} ${(c.tables ?? []).join(" ")}`), false, c.card_id);
  const cat = JSON.parse(fs.readFileSync(path.join(dir, "catalogue.json"), "utf8"));
  for (const e of cat.filter((x) => h.cardShown(x))) assert.equal(/batter|storage/i.test(`${e.id} ${e.title} ${e.tables.join(" ")}`), false, e.id);
});

// session 13506 (first-visit /research, the Challenge's close): a card's own page, /research/card/<id>, is shut to a
// reviewer by the proxy alone (lib/reviewer.ts, NEVER, by the address's spelling). Every committed card that Research
// leaves out must also be an address a reviewer may not open, so a later battery card whose id lacks the word fails here
// before it lands.
const r = await import("../lib/reviewer.ts");
test("every card Research leaves out is shut at its own address for a reviewer", () => {
  const dir = path.join(site, "data", "findings");
  const cards = fs.readdirSync(dir).filter((f) => f.endsWith(".json") && f !== "catalogue.json").map((f) => JSON.parse(fs.readFileSync(path.join(dir, f), "utf8")));
  const gone = cards.filter((c) => c.card_id && !h.cardShown(c));
  assert.ok(gone.length > 0);
  for (const c of gone) assert.equal(r.reviewerMay(`/research/card/${c.card_id}`), false, c.card_id);
  for (const c of cards.filter((x) => x.card_id && h.cardShown(x))) assert.equal(r.reviewerMay(`/research/card/${c.card_id}`), true, c.card_id);
});

console.log(`${n} tests passed`);
