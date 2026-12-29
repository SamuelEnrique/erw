// Energy Research Warehouse (ERW) site, chain 1010, item TEA-23: the tour's filter of shut stops and the Digest's stop
// while the newsletters are paused, by the plain function the three tour files share. No build, no network, no bundle.
//   node --import ./scripts/alias-register.mjs scripts/test-c1010-tea23.mjs
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const { STOPS, RULED_STOPS } = await import("../lib/tour.ts");
const { shownOf, minutesOf } = await import("../app/tour/shown.ts");

const here = path.dirname(fileURLToPath(import.meta.url));
const days = fs.readdirSync(path.join(here, "..", "..", "docs", "digest")).filter((f) => /^\d{4}-\d{2}-\d{2}\.md$/.test(f)).map((f) => f.slice(0, 10)).sort();
const newest = days[days.length - 1];
const every = () => true;

// 1. every page open and no pause: the path as it is written, the same stops in the same order
const whole = shownOf(STOPS, every, false, newest);
assert.deepEqual(whole, STOPS);
assert.equal(minutesOf(whole), Math.round(STOPS.reduce((a, s) => a + s.seconds, 0) / 60));

// 2. a shut page is on no stop: the address is asked without its query, and the rest keep their order
const asked = [];
const open = (href) => { asked.push(href); return href !== "/board" && href !== "/grid"; };
const some = shownOf(STOPS, open, false, newest);
assert.ok(asked.every((h) => !h.includes("?")), "the release list is asked for the page, not for its query");
assert.ok(!some.some((s) => s.href === "/board" || s.href.split("?")[0] === "/grid"));
assert.equal(some.length, STOPS.filter((s) => s.href !== "/board" && s.href.split("?")[0] !== "/grid").length);
assert.deepEqual(some.map((s) => s.href), STOPS.map((s) => s.href).filter((h) => some.some((s) => s.href === h)));
assert.ok(minutesOf(some) < minutesOf(whole));
assert.deepEqual(shownOf(STOPS, () => false, false, newest), []);
assert.equal(minutesOf([]), 0);

// 3. the Digest's stop while the newsletters are paused: an archive, with the day of the newest Digest held
const digest = RULED_STOPS[6];
assert.equal(digest.href, "/digest");
const paused = shownOf(STOPS, every, true, newest).find((s) => s.href === "/digest");
assert.equal(newest, "2026-11-12");
assert.ok(paused.line.includes("an archive, paused since 12 November 2026"), paused.line);
assert.ok(!paused.line.includes("the day's energy news"), paused.line);
assert.ok(!paused.look.includes("today's issue"), paused.look);
assert.ok(paused.look.includes("\"Archive\""), paused.look);
assert.deepEqual(paused.headings, digest.headings);
assert.equal(paused.title, digest.title);
// no other stop changes, and without a Digest held the stop is left as written
const others = shownOf(STOPS, every, true, newest).filter((s) => s.href !== "/digest");
assert.deepEqual(others, STOPS.filter((s) => s.href !== "/digest"));
assert.deepEqual(shownOf(STOPS, every, true, undefined), STOPS);
// not paused: the stop as written
assert.equal(shownOf(STOPS, every, false, newest).find((s) => s.href === "/digest").line, digest.line);

console.log(`ok   the tour: ${STOPS.length} stops written, a shut page is on none, and the Digest's stop says it is an archive paused since ${newest}`);
