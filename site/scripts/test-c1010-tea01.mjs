// Chain 1010, TEA-01: which days a problem set's "latest days" are (site/lib/problemdays.ts).
//   node --import ./scripts/alias-register.mjs scripts/test-c1010-tea01.mjs      (from site/)
import assert from "node:assert/strict";
import { dayCount, latestCommonDays, latestDays, latestRun, THIRTY } from "../lib/problemdays.ts";

const DAY = 86_400_000;
const days = (from, n) => Array.from({ length: n }, (_, i) => new Date(Date.parse(`${from}T00:00:00Z`) + i * DAY).toISOString().slice(0, 10));

assert.equal(THIRTY, 30);
assert.equal(dayCount(30), "thirty");
assert.equal(dayCount(7), "seven");
assert.equal(dayCount(12), "12");

// forty days held by both: the thirty latest, oldest first
const forty = days("2026-11-15", 40);
const both = latestCommonDays(forty, forty);
assert.equal(both.length, 30);
assert.deepEqual([both[0], both.at(-1)], ["2026-11-25", "2026-12-24"]);

// a day neither holds is passed over: still thirty, reaching a day further back
const noTenth = forty.filter((d) => d !== "2026-12-10");
const passed = latestCommonDays(noTenth, noTenth);
assert.equal(passed.length, 30);
assert.equal(passed[0], "2026-11-24");
assert.ok(!passed.includes("2026-12-10"));

// a day one grid holds and the other lacks would enter one sum over the range and not the other: the range starts after it
const oneSided = latestCommonDays(forty, noTenth);
assert.deepEqual([oneSided[0], oneSided.at(-1)], ["2026-12-11", "2026-12-24"]);
assert.equal(oneSided.length, 14);
// so each grid's days inside the range are the days named, and a sum over the range is the sum over them
for (const held of [forty, noTenth]) assert.deepEqual(held.filter((d) => d >= oneSided[0] && d <= oneSided.at(-1)), oneSided);

// one grid ends a day earlier: the last day is the last both hold
assert.equal(latestCommonDays(forty, forty.slice(0, -1)).at(-1), "2026-12-23");
assert.deepEqual(latestCommonDays(forty, []), []);

// one series: the thirty latest days it holds, whatever its gaps
assert.equal(latestDays(noTenth).length, 30);
assert.equal(latestDays(days("2026-12-20", 5)).length, 5);

// a run for a sum of hours: thirty days in a row, and it stops at a missing day
assert.equal(latestRun(forty).length, 30);
assert.deepEqual(latestRun(noTenth), days("2026-12-11", 14));
assert.deepEqual(latestRun(["2026-12-24"]), ["2026-12-24"]);
assert.deepEqual(latestRun([]), []);

console.log("ok: test-c1010-tea01");
