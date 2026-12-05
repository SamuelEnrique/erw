// Energy Research Warehouse (ERW) site, chain 805, session 13522: a publisher's hours that copy the day before
// (lib/chat/repeats.ts), as warehouse/chat/repeats.py holds them (tests/test_session13522_repeats.py). No build, no network.
//
//   node --import ./scripts/alias-register.mjs --test scripts/test-ask-repeats.test.mjs
//   node --import ./scripts/alias-register.mjs scripts/test-ask-repeats.test.mjs --case     prints the shared case's result, as JSON
import test from "node:test";
import assert from "node:assert/strict";
import { MIN_HOURS, publisherRepeats } from "../lib/chat/repeats.ts";

const H = 3_600_000, T0 = Date.parse("2026-12-02T00:00:00Z");
const iso = (ms) => new Date(ms).toISOString().replace(".000Z", "Z");
// two fuels over three days; from 4 December 07:00 UTC each hour copies the hour a day earlier (as EIA's SPP rows did)
function rows(copyFrom = 55) {
  const out = [];
  for (let h = 0; h < 72; h++) {
    for (const [variable, base] of [["net_generation_wind_mw", 9000], ["net_generation_coal_mw", 4000]]) {
      const v = h >= copyFrom ? out.find((r) => r.t === iso(T0 + (h - 24) * H) && r.variable === variable).v : base + ((h * 37 + base) % 997);
      out.push({ t: iso(T0 + h * H), v, entity: "eia930:SWPP", variable });
    }
  }
  return out;
}

if (process.argv.includes("--case")) {
  console.log(JSON.stringify(publisherRepeats(rows())));
} else {
  test("the newest hours that copy the day before are named from their first hour", () => {
    const r = publisherRepeats(rows());
    assert.equal(r.from, "2026-12-04T07:00:00Z");
    assert.equal(r.hours, 17);
    assert.match(r.note, /likely placeholders, not measurements; say so and do not state them as measured$/);
  });
  test("a series that does not copy the day before carries no note", () => {
    assert.equal(publisherRepeats(rows(1000)), null);
  });
  test("fewer than MIN_HOURS repeated hours carry no note", () => {
    assert.equal(publisherRepeats(rows(72 - (MIN_HOURS - 1))), null);
    assert.ok(publisherRepeats(rows(72 - MIN_HOURS)));
  });
  test("a flat series repeats by nature and carries no note", () => {
    const flat = [];
    for (let h = 0; h < 48; h++) flat.push({ t: iso(T0 + h * H), v: 1200, entity: "eia930:X", variable: "net_generation_nuclear_mw" });
    assert.equal(publisherRepeats(flat), null);
  });
  test("one value that moves at the newest hour ends the run", () => {
    const r = rows();
    r[r.length - 1] = { ...r[r.length - 1], v: r[r.length - 1].v + 1 };
    assert.equal(publisherRepeats(r), null);
  });
  test("rows with no time or no value are passed over, and no rows give no note", () => {
    assert.equal(publisherRepeats([]), null);
    assert.ok(publisherRepeats([...rows(), { t: null, v: 3, entity: "eia930:SWPP", variable: "x" }, { t: iso(T0), v: null, entity: "eia930:SWPP", variable: "y" }]));
  });
}
