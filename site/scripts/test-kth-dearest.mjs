// Energy Research Warehouse (ERW) site, session 11806: kthDearest (lib/datacenter.ts) is the k-th of the sorted list, on made
// lists (ties, negative prices, every k) and on every day of the committed ERCOT price files; no page figure moves.
//   node --experimental-strip-types --no-warnings scripts/test-kth-dearest.mjs
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { kthDearest, ruleThresholds, PRIOR_DAYS } from "../lib/datacenter.ts";

const here = path.dirname(fileURLToPath(import.meta.url));
let bad = 0, n = 0;
const same = (a, b, what) => { n += 1; if (!Object.is(a, b)) { bad += 1; if (bad < 5) console.log("FAIL", what, a, b); } };
let s = 11806;
const rnd = () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
for (let t = 0; t < 60; t += 1) {
  const xs = Array.from({ length: 1 + Math.floor(rnd() * 300) }, () => Math.round((rnd() * 200 - 40) * (rnd() < 0.3 ? 1 : 100)) / (rnd() < 0.5 ? 1 : 100));
  const sorted = [...xs].sort((a, b) => b - a);
  for (let k = 1; k <= xs.length; k += 1) same(kthDearest(xs, k) + 0, sorted[k - 1] + 0, `made ${t} k ${k}`);
}
const old = (da, k30) => { // the rule as it stood: the whole list sorted each day
  const out = [];
  for (let d = 24 * PRIOR_DAYS; d + 24 <= da.length; d += 24) {
    const prior = da.slice(d - 24 * PRIOR_DAYS, d).filter((v) => v !== null);
    prior.sort((a, b) => b - a);
    out.push(prior[k30(prior.length) - 1]);
  }
  return out;
};
const { expand, shedRank } = await import("../lib/datacenter.ts");
for (const y of [2021, 2026]) {
  const f = JSON.parse(fs.readFileSync(path.join(here, "..", "data", "datacenter", `ercot_${y}.json`), "utf8"));
  const da = expand(f, "LZ_NORTH", "da");
  for (const x of [{ run: "hours", n: 100, pct: 0, shift: 0 }, { run: "share", n: 0, pct: 5, shift: 0 }, { run: "hours", n: 2000, pct: 0, shift: 0 }]) {
    const got = ruleThresholds([da], x)[0].slice(PRIOR_DAYS), want = old(da, (held) => shedRank(x, held));
    got.forEach((v, i) => { if (v !== null) same(v, want[i], `${y} day ${i} ${x.run}`); });
  }
}
console.log(`${n} figures compared, ${bad} different`);
process.exitCode = bad ? 1 : 0;
