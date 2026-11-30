// Energy Research Warehouse (ERW) site, the stored decimals of /grid/caiso/alerts (session 7714, decided by chain 795 on
// 29 November 2026). The cells the page draws with its own rule (app/grid/caiso/alerts/page.tsx,
// `t`: toLocaleString en-US, at most two decimals) from a figure stored to four decimals (until then) and to six.
//   node scripts/alt-caiso-alerts-figures.mjs
const t = (x) => x.toLocaleString("en-US", { maximumFractionDigits: 2 });
const stored = (v, d) => Number(v.toFixed(d));
// the day's percent at the builder's full precision, as the replication sums it from the hours (docs/reviews/ruling-impact-caiso-alerts-2026-11-17.md, line 2)
const cases = { "2021-07-29 percent": -0.174972 };
const out = {};
for (const [k, v] of Object.entries(cases)) out[k] = { main: t(stored(v, 4)), branch: t(stored(v, 6)), true: t(v) };
process.stdout.write(JSON.stringify(out));
