// Energy Research Warehouse (ERW) site, chain 810 (session 12600): Research's one finding a day, drawn to HTML with the
// site's own code, without a build.
//   node --import ./scripts/tsx-register.mjs scripts/test-research-daily-render.mjs [folder for the last frames]
// Checks, for every finding of data/findings/daily/findings.json: the frame draws at its first instant, in the middle
// and at its last frame, at a desk's size and a phone's, with no NaN and nothing undefined in it; the header "ERW
// Research", the title and the source line with its "Source:" label are there; the last frame carries the figures for
// the pointer (data-tip); the card's picture carries its marks; the title is plain and fits two lines; neither the
// title nor the sentence claims more than a figure (lib/dailyrules.ts CLAIMS) or is about a battery; every figure of
// the sentence is in the finding's own data; no two findings of the queue share a chart; the days run one after
// another; no em dash. And the rules of the day: the day's finding is the one of that day, a day with none shows the
// newest before it, and nothing dated later is ever shown.
// With a folder given, each finding's last frame is written there as an SVG picture of its own (the chart alone at
// 1200 by 470 and at 330 by 340), for the review document's stills. Exit 0 when all hold, 1 otherwise. No network.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const here = path.dirname(fileURLToPath(import.meta.url));
const findings = JSON.parse(fs.readFileSync(path.join(here, "..", "data", "findings", "daily", "findings.json"), "utf-8"));
const { Stage } = await import("../components/research/motion/Stage.tsx");
const { Daily } = await import("../components/research/Daily.tsx");
const charts = { ...(await import("../components/research/motion/charts-a.tsx")), ...(await import("../components/research/motion/charts-b.tsx")) };
const { BATTERY, CLAIMS, csvOf, daysBefore, pickDay, todayPacific } = await import("../lib/dailyrules.ts");

const fails = [];
const check = (ok, what) => { if (!ok) fails.push(what); };
const dash = String.fromCharCode(0x2014);
const PART = { columns: "ColumnsChart", line: "LineChart", area: "AreaChart", bars: "BarsChart", multiples: "MultiplesChart", ribbon: "RibbonChart", slope: "SlopeChart", stairs: "StairsChart",
  blocks: "BlocksChart", heat: "HeatChart", stack: "StackChart", grid100: "Grid100Chart", diverging: "DivergingChart", dots: "DotsChart" };
const part = (f, t, w, hh) => renderToStaticMarkup(h("svg", { viewBox: `0 0 ${w} ${hh}` }, h(charts[PART[f.chart.type]], { c: f.chart, t, w, h: hh, uid: "u" })));

check(findings.length >= 14, `fewer than fourteen findings: ${findings.length}`);
const types = findings.map((f) => f.chart.type);
check(new Set(types).size === types.length, `two findings share a chart: ${types.join(", ")}`);
check(new Set(types).size >= 5, "fewer than five chart types");
const ids = findings.map((f) => f.id);
check(new Set(ids).size === ids.length, "two findings share an id");

// every number written in a finding's own data, as text, for the sentence's figures
const numbersOf = (f) => {
  const out = [];
  const walk = (v) => { if (typeof v === "number") out.push(v); else if (Array.isArray(v)) v.forEach(walk); else if (v && typeof v === "object") Object.values(v).forEach(walk); };
  walk(f.chart); walk(f.csv.rows);
  return out;
};

for (const f of findings) {
  const where = f.id;
  check(PART[f.chart.type] !== undefined, `${where}: no chart part for ${f.chart.type}`);
  if (!PART[f.chart.type]) continue;
  for (const [w, hh] of [[1100, 430], [310, 316]]) {
    for (const t of [0, 0.37, 1]) {
      const svg = part(f, t, w, hh);
      check(!/NaN|undefined|Infinity/.test(svg), `${where}: NaN, undefined or Infinity in the chart at ${w} px, t ${t}`);
      if (t === 1) check((svg.match(/data-tip="/g) ?? []).length > 0, `${where}: the last frame carries no figure for the pointer at ${w} px`);
    }
  }
  const frame = renderToStaticMarkup(h(Stage, { f }));
  check(frame.includes('<span class="mo-erw">ERW</span> <span class="mo-research">Research</span>'), `${where}: the header is not "ERW Research"`);
  check(frame.includes(`<h3 class="mo-title">${f.title.replace(/&/g, "&amp;")}</h3>`), `${where}: the title is not drawn`);
  check(frame.includes('data-motion-source="waiting"') && frame.includes("Source: "), `${where}: the source line is not drawn, waiting, with its label`);
  check(frame.includes('data-motion-replay="1"'), `${where}: no replay control`);
  check(!frame.includes("erw-character") && !/character/i.test(frame), `${where}: a character in the frame`);
  const still = renderToStaticMarkup(h(Stage, { f, still: true }));
  check(still.includes('data-motion-done="1"') && still.includes('data-motion-source="shown"') && !still.includes("data-motion-replay"), `${where}: the still frame is not the last frame with its source`);
  const bare = renderToStaticMarkup(h(Stage, { f, bare: true }));
  check(bare.includes('class="mo-bare"') && /<(rect|polygon|polyline|circle|line)/.test(bare), `${where}: the card's picture has no mark`);

  check(f.source.startsWith("Source: "), `${where}: the source line does not begin "Source: "`);
  check(f.title.length <= 60, `${where}: the title is ${f.title.length} characters, past two lines of the frame`);
  check(f.source.length <= 320, `${where}: the source line is ${f.source.length} characters, past three lines of the frame`);
  for (const [name, text] of [["title", f.title], ["sentence", f.sentence]]) {
    check(!CLAIMS.test(text), `${where}: the ${name} claims more than a figure: "${text.match(CLAIMS)?.[0]}"`);
    check(!text.includes("!") && !text.includes("?"), `${where}: the ${name} is not a plain statement`);
  }
  check(!BATTERY.test(`${f.id} ${f.title} ${f.topic} ${f.sentence} ${f.source}`), `${where}: a finding about a battery or storage`);
  check(f.table.length > 0 && f.table.every((t) => f.source.includes(t)), `${where}: the source line does not name its table`);
  check(/^\d{4}-\d{2}-\d{2}$/.test(f.read) && /^\d{4}-\d{2}-\d{2}$/.test(f.retrieved) && f.publisher.length > 3, `${where}: no publisher, read day or retrieval day`);
  check(typeof f.approved === "boolean", `${where}: approved is not yes or no`);
  check(f.csv.rows.length > 0 && f.csv.rows.every((r) => r.length === f.csv.columns.length), `${where}: the data's rows do not fit its columns`);
  const csv = csvOf(f);
  check(csv.startsWith("# ERW Research: ") && csv.includes(`# ${f.source}`) && csv.split("\n").length === f.csv.rows.length + 6, `${where}: the CSV lacks its source lines or rows`);
  // the sentence's figures are the finding's own: each number in it is a year, or a figure of the data rounded as written
  const have = numbersOf(f);
  for (const m of f.sentence.matchAll(/(?<![\w.])\$?(\d[\d,]*(?:\.\d+)?)/g)) {
    const text = m[1].replace(/,/g, "");
    const v = Number(text), decimals = (text.split(".")[1] ?? "").length;
    if (Number.isInteger(v) && v >= 1900 && v <= 2100) continue;               // a year
    if (/^(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)/.test(f.sentence.slice(m.index))) continue;   // a day of a month
    const near = have.some((x) => Math.abs(Number(Math.abs(x).toFixed(decimals)) - v) < 1e-9);
    const derived = f.chart.type === "ribbon" && f.chart.upper.values.some((u, i) => Math.abs(Number((u - f.chart.lower.values[i]).toFixed(decimals)) - v) < 1e-9);
    const counted = Number.isInteger(v) && v <= 60;                              // a rank or a count ("number 4", "thirteen")
    check(near || derived || counted || f.source.includes(m[1]), `${where}: the sentence's figure ${m[1]} is not in the finding's data`);
  }
  for (const text of [f.title, f.sentence, f.source, frame]) check(!text.includes(dash), `${where}: an em dash`);
}

// the queue's days run one after another from its first
const days = findings.map((f) => f.date).sort();
for (let i = 1; i < days.length; i++) {
  const gap = (Date.parse(days[i]) - Date.parse(days[i - 1])) / 86400000;
  check(gap === 1, `the days do not run one after another at ${days[i]}`);
}

// the rules of the day (lib/dailyrules.ts), on a list of its own
const mk = (id, date) => ({ ...findings[0], id, date, approved: true });
const list = [mk("a", "2026-12-04"), mk("b", "2026-12-06"), mk("c", "2026-12-09")];
check(pickDay(list, "2026-12-06")?.id === "b", "the day's finding is not the one of that day");
check(pickDay(list, "2026-12-08")?.id === "b", "a day with none does not show the newest before it");
check(pickDay(list, "2026-12-03") === null, "a finding dated later is shown before its day");
check(daysBefore(list, list[2]).map((f) => f.id).join() === "b,a", "the days before are not newest first");
check(/^\d{4}-\d{2}-\d{2}$/.test(todayPacific()), "the day in Pacific time is not a date");
check(todayPacific(new Date("2026-12-05T07:59:00Z")) === "2026-12-04" && todayPacific(new Date("2026-12-05T08:01:00Z")) === "2026-12-05", "the day does not turn at midnight Pacific");

// the page's part, as a reader is sent it: the approved findings and no other; with none approved, no finding's words
const approved = findings.filter((f) => f.approved === true);
const page = renderToStaticMarkup(h(Daily, { approved, built: "2026-12-06" }));
for (const f of findings.filter((x) => x.approved !== true)) check(!page.includes(f.title) && !page.includes(f.id), `${f.id}: a finding that waits is in the page a reader is sent`);
// session 13503 (Samuel's word of 5 December 2026): with none approved a reader is sent nothing of this part, and the
// sentence "No finding has been approved yet" is gone from the code; the page opens on the library (app/research/page.tsx)
if (approved.length === 0) check(page === "" && !page.includes("No finding has been approved yet"), "with none approved a reader is sent part of the daily frame");
check(!fs.readFileSync(path.join(here, "..", "components", "research", "Daily.tsx"), "utf-8").includes("No finding has been approved yet"), "the sentence a reviewer must never read is still in Daily.tsx");
const one = renderToStaticMarkup(h(Daily, { approved: [{ ...findings[0], approved: true, date: "2026-12-04" }], built: "2026-12-06" }));
check(one.includes(`data-daily-shown="${findings[0].id}"`) && one.includes("The finding of 4 December 2026") && one.includes("data-daily-csv="), "a day with none approved does not show the newest approved one with its own date");

// the last frames, as pictures for the review document
const out = process.argv[2];
if (out) {
  fs.mkdirSync(out, { recursive: true });
  for (const f of findings) {
    if (!PART[f.chart.type]) continue;
    for (const [name, w, hh] of [["wide", 1200, 470], ["tall", 330, 340]]) fs.writeFileSync(path.join(out, `${f.id}_${name}.svg`), part(f, 1, w, hh));
  }
}

if (fails.length) {
  console.log(`${fails.length} failures`);
  for (const f of fails) console.log(" -", f);
  process.exit(1);
}
console.log(`ok: ${findings.length} findings, ${new Set(types).size} chart types, each drawn at two sizes and three instants; the rules of the day hold`);
