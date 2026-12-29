// Chain 1010, TEA-04: Uri's two sentences, written from site/data/uri_after_shed.json, and that file counted again from
// the merchant snapshot's hourly hub prices and its own 24 hours of Texas's solar output.
//   node --import ./scripts/alias-register.mjs scripts/test-c1010-tea04.mjs      (from site/)
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { uriAfterShedWords, uriOrderWords, URI_AFTER_SHED } from "../lib/uristorm.ts";

const here = path.dirname(fileURLToPath(import.meta.url));
const read = (name) => JSON.parse(fs.readFileSync(path.join(here, "..", "data", name), "utf8"));
const u = read("uri_after_shed.json"), e = read("merchant_snapshot.json").isos.ercot;

// the sentences of the owner's list, word for word
assert.equal(uriOrderWords(), "While customers were being cut off, the price ERCOT's market computed fell as low as 1,549 dollars in one hour of 15 February, so the Public Utility Commission of Texas ordered it held at the cap.");
assert.equal(uriAfterShedWords(), "28 percent of the storm's money came in the 33 hours after the last order to cut load was lifted.");
// written from the file: other figures give other words
assert.ok(uriOrderWords({ ...URI_AFTER_SHED, low_usd_mwh: 2100.4 }).includes("as low as 2,100 dollars"));
assert.ok(uriAfterShedWords({ ...URI_AFTER_SHED, share_after_pct: 31.2, hours_after: 30 }).startsWith("31 percent of the storm's money came in the 30 hours"));

// the file, counted again from the snapshot
const win = e.stress.uri_2021.days.filter((d) => d.window), by = Object.fromEntries(win.map((d) => [d.day, d]));
const hours = (day) => e.price.slice(by[day].i0, by[day].i1);
const p15 = hours("2021-02-15"), p18 = hours("2021-02-18"), p19 = hours("2021-02-19");
assert.equal(p15.length, 24);
assert.equal(Math.min(...p15), u.low_usd_mwh);
assert.equal(p15.indexOf(u.low_usd_mwh), u.low_hour_local);
assert.equal(Math.round(u.low_usd_mwh), 1549);
// every hour of 18 February at the cap, and the first nine of the 19th: 33 hours in one run, and the tenth is far below
let atCap = 0;
while (atCap < 24 && p19[atCap] >= u.cap_floor_usd_mwh) atCap++;
assert.ok(p18.every((v) => v >= u.cap_floor_usd_mwh));
assert.equal(24 + atCap, u.hours_after);
assert.equal(u.hours_after, 33);
assert.ok(p19[atCap] < 1000, `the hour after the run: ${p19[atCap]}`);
// the solar plant's money: the snapshot's days, with 19 February split at the hour by its solar output
const sun = u.split_day_solar_mw_by_local_hour;
assert.equal(sun.length, 24);
const money = sun.map((mw, h) => mw * p19[h]);
const part = money.slice(0, atCap).reduce((a, v) => a + v, 0) / money.reduce((a, v) => a + v, 0);
const total = win.reduce((a, d) => a + d.solar, 0);
const after = by["2021-02-18"].solar + part * by["2021-02-19"].solar;
assert.ok(Math.abs(100 * after / total - u.share_after_pct) < 0.006, `${100 * after / total} against ${u.share_after_pct}`);
assert.equal(Math.round(u.share_after_pct), 28);
// the split cannot move the rounded share: 18 February alone and both days whole bracket it
assert.ok(100 * by["2021-02-18"].solar / total < u.share_after_pct && u.share_after_pct < 100 * (by["2021-02-18"].solar + by["2021-02-19"].solar) / total);

console.log("ok: test-c1010-tea04");
