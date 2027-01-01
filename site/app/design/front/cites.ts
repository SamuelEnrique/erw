// Session 49503 (chain 1016, 1 January 2027; Samuel's review of 30 December 2026): the front page's citation cards, in place of its
// "Sources and methods" block. The standing words are in docs/methods/front_page.md; what changes with the week is each card's note.
// The time read is the page's own files': one run of warehouse/derived/design_pages.py writes home.json, week.json and yardstick.json.
import home from "@/data/design985/home.json";
import { citation } from "@/lib/citation";
import { boardBuilt, cheapFirst, cold, day, index, lead, mix, n0, n1, span, usDemand, week, years } from "./facts";

const method = "front_page", { past, taker } = lead;
const own = past?.all[past.all.length - 1];
/** The newest time among the strips' files: each strip is read on its own. */
const strips = Object.values(home.years).map((y) => y.built).sort()[0];

const small = past && past.rest.length > 0 ? ` Totals count small net flows with ${past.rest.map((r) => `${r.name} (at most ${r.at.toFixed(2)} GW either way)`).join(" and ")}.` : "";
const twice = past?.map && own && n1(past.map.gw) !== n1(own.gw) ? ` For this week the map has ${n1(past.map.gw)} GW where the bars have ${n1(own.gw)}.` : "";
export const importsCite = citation({ what: `${taker.name}\u2019s net imports`, read: home.built, method, part: "the-weeks-imports",
  tables: [...(past ? ["eia930_daily_interchange", "eia930_daily_demand"] : []), "eia930_all_interchange", "eia930_ba_demand_hourly"], note: `${span(week.from, week.to)}, Eastern time.${small}${twice}` });
export const flowsCite = citation({ what: "power between regions", read: home.built, method, part: "the-map", csv: ["eia930_all_demand"],
  tables: ["eia930_all_interchange", "eia930_all_demand", "ba_boundaries"], note: usDemand.every((v) => v !== null) ? "No hour of the demand line is missing." : "The demand line has hours missing." });
export const boardCite = citation({ what: "the price board", read: boardBuilt, method, part: "the-price-board",
  csv: ["eia_fuel_spot_prices"],
  tables: [["iso_hub_prices_history", ["caiso", "spp"]], "ercot_all_hub_prices_history", "eia_fuel_spot_prices", "eia_product_spot_prices", "eia_gas_storage_weekly", "carb_lcfs_credit_prices", "frb_treasury_yields"] });
const gone = years.filter((y) => y.missing).map((y) => `${n0(y.missing)} hours of ${y.grid}`), unmarked = cold.on.length > 0 ? cheapFirst.filter((y) => !(cold.on as string[]).includes(y.id)) : [];
export const yearCite = citation({ what: "a year of hourly prices", read: strips, method, part: "the-year-of-prices", tables: ["ercot_zone_prices_history", ["iso_hub_prices_history", ["caiso", "spp"]]],
  note: `At ${years.map((y) => y.node).join(", ")}.${gone.length ? ` Missing: ${gone.join(" and ")}.` : ""}${unmarked.map((y) => ` The cold spell is not marked for ${y.grid}${y.hot > 0 ? `, which had ${n0(y.hot)} hours at $80 or more on those days` : ""}.`).join("")}` });
export const mixCite = citation({ what: "a day\u2019s power by source", read: home.built, method, part: "one-day-of-generation", csv: ["eia930_all_generation"], tables: ["eia930_all_generation"], note: `${day(mix.date)}, Eastern time.` });
/** The tools whose entry gives no date: the days their figures run to. */
const UNDATED = ["/board", "/congestion", "/forecast", "/policy", "/conditions"].map((h) => new Date(`${index[h].when.match(/\d+ [A-Z][a-z]+ \d{4}$/)![0]} UTC`).toISOString().slice(0, 10)).sort();
export const toolsCite = (built: string) => citation({ what: "the tools\u2019 figures", read: built, method, part: "the-tools-figures", tables: [],
  note: `Each tool\u2019s own page names its tables. Where an entry gives no date, its figure is from ${UNDATED[0] === UNDATED[4] ? day(UNDATED[0]) : span(UNDATED[0], UNDATED[4])}.` });
