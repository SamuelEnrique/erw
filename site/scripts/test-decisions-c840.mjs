// Energy Research Warehouse (ERW) site, chain 840 (part C, chain 845's walk rows BW2, BW4, BW6, BW7): the decision
// record's words and arithmetic, the library alone, no page and no browser.
//
//   node --import ./scripts/alias-register.mjs scripts/test-decisions-c840.mjs
//
// Prints one line per assertion; exits 1 if any fails.
import * as R from "../lib/decisionrecord.ts";

let failed = 0;
const ok = (cond, words) => { console.log(`${cond ? "ok  " : "FAIL"} ${words}`); if (!cond) failed += 1; };

// BW2: the direction in words, from the record's own words for its tons
ok(R.wayWords(2790, "t CO2 avoided over the twelve months") === "B avoids 2,790 t CO2 more", "a battery's +2,790 t: B avoids more");
ok(R.wayWords(-1682, "t CO2 avoided") === "B avoids 1,682 t CO2 less", "a battery's -1,682 t: B avoids less");
ok(R.wayWords(-415005, "t CO2 at the balancing authority's hourly average rate") === "B emits 415,005 t CO2 less", "a load's -415,005 t: B emits less");
ok(R.wayWords(508296, "t CO2: the grid at the hourly average rate") === "B emits 508,296 t CO2 more", "a load's +508,296 t: B emits more");
ok(R.wayWords(0.2, "t CO2 avoided") === "B and A the same", "under half a ton: the same");
ok(R.wayWords(null, "t CO2 avoided") === null, "not held: no words");

// BW6: the difference of the figures as printed
ok(R.printedDifference(-58393606.4, -56730962.6) === 1662643, "A -USD 58,393,606 and B -USD 56,730,963 differ by 1,662,643 as printed");
ok(R.printedDifference(null, 1) === null, "not held: no difference");

// BW4: one sentence, the dollars signed, the same CO2 inside it
const side = { label: "A", place: "ERCOT, HB_WEST", mw: 100, assumptions: [], usd: 1000000, t: 4721 };
const rec = { id: "r1", made: "2026-12-10T12:00:00Z", from: "battery", question: "Q?", period: "November 2025 to October 2026", usdWords: "USD of NPV", tWords: "t CO2 avoided",
  a: side, b: { ...side, label: "B", usd: 31719246 }, tables: [{ table: "battery_stack_monthly" }],
  tSame: "The same dispatch in A and B (round trip and cycles alike), so the same CO2: the scenarios differ in money only." };
const line = R.citation(rec);
ok(line.includes("B less A: USD +30,719,246; the same CO2 (the same dispatch in A and B)."), "the money-only record's line: signed dollars, the same CO2 in the sentence");
ok(!line.includes(".."), "no double full stop");
const line2 = R.citation({ ...rec, tSame: undefined, b: { ...rec.b, t: 7511 } });
ok(line2.includes("2,790 t CO2 (B avoids 2,790 t CO2 more)"), "a record whose tons differ: the direction in words beside the tons");

// BW7: a second press with nothing changed keeps one record
const store = new Map();
globalThis.window = { localStorage: { getItem: (k) => store.get(k) ?? null, setItem: (k, v) => store.set(k, v) } };
R.addRecord({ ...rec, id: "first", made: "2026-12-10T12:00:00Z" });
R.addRecord({ ...rec, id: "second", made: "2026-12-10T12:00:09Z" });
ok(R.loadRecords().length === 1 && R.loadRecords()[0].id === "second", "pressed twice with the same A and B: one record, the newer");
R.addRecord({ ...rec, id: "third", b: { ...rec.b, usd: 5 } });
ok(R.loadRecords().length === 2, "a record with another figure is kept beside it");

// the count carries the words
const c = R.countOf([{ ...rec, tSame: undefined, b: { ...rec.b, t: 7511 } }]);
ok(c.tByRecord[0].way === "B avoids 2,790 t CO2 more" && c.tByRecord[0].t === 2790, "the count's line says which way");

if (failed) { console.log(`${failed} failed`); process.exit(1); }
console.log("all pass");
