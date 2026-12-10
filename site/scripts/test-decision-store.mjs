// Energy Research Warehouse (ERW) site, chain 820, session 15005 (the laptop's row FW26): the decision records kept in a
// browser are read with no page and no browser: the library alone.
//
//   node --import ./scripts/alias-register.mjs scripts/test-decision-store.mjs
//
// Six stores of another shape, each read as no records, and the count of what is read never throws; one well-shaped
// record is kept. Prints one line per assertion; exits 1 if any fails.
import * as R from "../lib/decisionrecord.ts";

let failed = 0;
const ok = (cond, words) => { console.log(`${cond ? "ok  " : "FAIL"} ${words}`); if (!cond) failed += 1; };

const side = { label: "A", place: "ERCOT, HB_WEST", mw: 100, assumptions: [], usd: 1, t: 2 };
const good = { id: "r1", made: "2026-12-10T12:00:00Z", from: "made", question: "Q?", period: "p", usdWords: "u", tWords: "t", a: side, b: { ...side, label: "B" }, tables: [] };
const stores = {
  "unreadable text": "{not json",
  "an object, not a list": JSON.stringify({ id: "x" }),
  "a list of numbers": JSON.stringify([1, 2, 3]),
  "an entry with an id and no options": JSON.stringify([{ id: "x", question: "Q?" }]),
  "an entry with options and no tables": JSON.stringify([{ id: "x", question: "Q?", a: side, b: side }]),
  "an entry whose option is a list": JSON.stringify([{ id: "x", question: "Q?", a: [], b: side, tables: [] }]),
};
for (const [what, raw] of Object.entries(stores)) {
  const rs = R.readStore(raw);
  ok(rs.length === 0, `${what}: read as no records`);
  let threw = false;
  try { R.countOf(rs); } catch { threw = true; }
  ok(!threw, `${what}: the count does not throw`);
}
const kept = R.readStore(JSON.stringify([good, { id: "y" }]));
ok(kept.length === 1 && kept[0].id === "r1", "a well-shaped record is kept beside one of another shape");
ok(R.countOf(kept).mw === 100, "and counted");
// FW23 (d): a project two records share is counted once
const twice = R.countOf([good, { ...good, id: "r2" }]);
ok(twice.mw === 100 && twice.shared === 1, "two records with option A at the same place and size: 100 MW, one shared");
// FW27 (a): a second counting travels with the citation line
const line = R.citation({ ...good, a: { ...side, t: 2473 }, b: { ...side, label: "B", t: 791 }, tAlt: { a: 680, b: 501, words: "if the charge left at a day's end is counted" } });
ok(line.includes("-1,682 t CO2, or -179 t CO2 if the charge left at a day's end is counted"), "the citation line carries both countings");

console.log(failed ? `${failed} failed` : "all pass");
process.exit(failed ? 1 : 0);
