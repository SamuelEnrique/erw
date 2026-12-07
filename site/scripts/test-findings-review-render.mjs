// Energy Research Warehouse (ERW) site, chain 805 (session 14505): the line "Read again" beside each draft at
// /internal/findings, drawn to HTML with the site's own code, without a build.
//   node --import ./scripts/tsx-register.mjs scripts/test-findings-review-render.mjs
// Checks: data/findings_review.json holds a row for every draft the audit of 19 November holds; each flag a row carries
// has its words; the reading list is drafts with no flag, outside the sheet's forty, in the file's order; the line says
// "no flag" with its place on the list, or counts the flags and writes each in the checks' words; the hover gives the
// years, the shape and the p; a draft the hunt did not write draws nothing; no held grid's figure and no dash in the
// file. Exit 0 when all hold, 1 otherwise. No network.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const here = path.dirname(fileURLToPath(import.meta.url));
const { REVIEW, reviewOf, reviewWords, reviewMeasures, reviewNotes } = await import("../lib/findingreview.ts");
const { AUDIT, SHEET } = await import("../lib/findingaudit.ts");
const { ReviewLine } = await import("../components/analysis/ReviewLine.tsx");
const fails = [];
let n = 0;
const check = (ok, what) => { n += 1; if (!ok) fails.push(what); };
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");

// every audited draft has a row, and the counts are the rows'
const ids = Object.keys(AUDIT.drafts);
check(ids.length === REVIEW.counts.drafts && ids.every((id) => REVIEW.drafts[id]), "a draft of the audit has no row in findings_review.json");
const sheet = new Set(SHEET.map((s) => s.id));
check(sheet.size === 40, "the sheet is not forty drafts");
const clean = (id) => REVIEW.drafts[id].flags.length === 0;
check(ids.filter((id) => sheet.has(id) && clean(id)).length === REVIEW.counts.forty_no_flag, "the count of the forty with no flag is not the rows'");
check(ids.filter((id) => !sheet.has(id) && clean(id)).length === REVIEW.counts.rest_no_flag, "the count of the other drafts with no flag is not the rows'");

// every flag has its words
for (const id of ids) for (const k of REVIEW.drafts[id].flags) if (!REVIEW.flags[k]) fails.push(`${id}: flag ${k} has no words`);

// the reading list: no flag, not on the sheet, in order, each row knowing its place
check(REVIEW.list.length === REVIEW.counts.listed && REVIEW.list.length > 50, "the reading list is not the count the file gives");
check(REVIEW.list.every((id, i) => clean(id) && !sheet.has(id) && REVIEW.drafts[id].order === i + 1), "a draft of the reading list has a flag, is on the sheet, or is out of place");
check(ids.every((id) => REVIEW.drafts[id].order === 0 || REVIEW.list[REVIEW.drafts[id].order - 1] === id), "a row's place is not the list's");

// the audit of 26 November's own counts on the forty: 12 a step (finding 6), one on hours by net load (finding 3), one a
// mean of clock hours (finding 4), two on EIA's rows for a held grid's region (finding 2)
const with40 = (k) => SHEET.filter((s) => REVIEW.drafts[s.id].flags.includes(k)).length;
const noted40 = (k) => SHEET.filter((s) => REVIEW.drafts[s.id].notes.includes(k)).length;
check(with40("step") === 12 && with40("net_load") === 1 && with40("clock") === 1 && noted40("held_area") === 2 && noted40("short") === 9, "the audit's counts on the forty are not found again");
// Samuel's answer 4 of 30 November 2026: EIA's rows for a held grid's area are public: a note, never a flag
check(!REVIEW.flags.held_grid && Boolean(REVIEW.notes.held_area) && Boolean(REVIEW.flags.event), "held_grid is still a flag, or the event flag has no words");

// the line, for a draft with no flag on the list
const first = REVIEW.list[0];
let html = unesc(renderToStaticMarkup(h(ReviewLine, { id: first, row: reviewOf(first) })));
check(html.includes(`data-review-id="${first}"`) && html.includes('data-review-flags="0"') && html.includes('data-review-order="1"'), "the line of the list's first draft lacks its marks");
check(html.includes(`Read again, ${REVIEW.made}:`) && html.includes(`no flag; number 1 of ${REVIEW.counts.listed} on the reading list`), `the line's words for a draft with no flag: ${html.slice(0, 300)}`);
check(/\d+ full years, \d{4} to \d{4}\. By the engine's own rule: a trend\. A straight line through the years: p /.test(html), "the hover does not give the years, the shape and the p");
check(html.includes("it does not say the figure is wrong, and a draft with no flag is not approved"), "the hover does not say what a flag is");

// the line, for a draft with flags: the sheet's draft on hours chosen by net load (the audit's finding 3)
const d3 = SHEET.find((s) => REVIEW.drafts[s.id].flags.includes("net_load"));
html = unesc(renderToStaticMarkup(h(ReviewLine, { id: d3.id, row: reviewOf(d3.id) })));
const row3 = reviewOf(d3.id);
check(html.includes(`${row3.flags.length} ${row3.flags.length === 1 ? "flag" : "flags"}: `) && row3.flags.every((k) => html.includes(REVIEW.flags[k])), `the line's words for a flagged draft: ${html.slice(0, 300)}`);
check(reviewWords(row3).includes("hours chosen by net load, as the method note defines them (finding 3; ruled on 29 November to stay so)"), "the flag is not written in the checks' words");

// fewer than eight full years is a note and never a flag (the ruling decided on 29 November 2026: no floor of eight
// years): such a draft can be on the reading list, and its line says "Noted"
check(!REVIEW.flags.short && Boolean(REVIEW.notes.short), "fewer than eight years is a flag, or has no words as a note");
const shortListed = REVIEW.list.find((id) => REVIEW.drafts[id].notes.includes("short"));
check(Boolean(shortListed) && REVIEW.drafts[shortListed].years < 8, "no draft of under eight years is on the reading list");
html = unesc(renderToStaticMarkup(h(ReviewLine, { id: shortListed, row: reviewOf(shortListed) })));
check(html.includes('data-review-flags="0"') && html.includes(`data-review-notes="${shortListed}"`) && html.includes(`Noted: ${reviewNotes(reviewOf(shortListed))}.`) && html.includes("no floor of eight years"), `the line of a listed draft of under eight years: ${html.slice(0, 400)}`);
const noNote = REVIEW.list.find((id) => REVIEW.drafts[id].notes.length === 0);
check(!noNote || !renderToStaticMarkup(h(ReviewLine, { id: noNote, row: reviewOf(noNote) })).includes("Noted:"), "a draft with no note says Noted");

// a step names its year; a year that leaves and comes back is named
const step = ids.find((id) => REVIEW.drafts[id].shape === "step");
check(reviewMeasures(REVIEW.drafts[step]).includes(`a step at ${REVIEW.drafts[step].break_year}`), "a step does not name its year");
const spike = ids.find((id) => REVIEW.drafts[id].spike_years);
check(reviewMeasures(REVIEW.drafts[spike]).includes("A year that leaves and comes back: "), "a year that leaves and comes back is not named");
const none = ids.find((id) => REVIEW.drafts[id].years === null);
check(!none || reviewMeasures(REVIEW.drafts[none]).startsWith("The draft's yearly file does not hold"), "a draft whose yearly file was not read says so");

// a draft the hunt over the whole warehouse did not write (the daily scanner's) draws nothing
check(reviewOf("scan-record-000000000000") === null && renderToStaticMarkup(h(ReviewLine, { id: "x", row: null })) === "", "a draft with no row draws a line");

// the file: no sentence and no figure of any draft (so none of a held grid), and no dash
const text = fs.readFileSync(path.join(here, "..", "data", "findings_review.json"), "utf-8");
const keys = new Set();
for (const id of ids) for (const k of Object.keys(REVIEW.drafts[id])) keys.add(k);
check([...keys].sort().join(",") === "break_year,first_year,flags,last_year,notes,order,p_trend,shape,spike_years,years", `a row holds another field: ${[...keys].sort().join(",")}`);
check(!text.includes(String.fromCharCode(0x2014)) && !text.includes(String.fromCharCode(0x2013)), "a dash in findings_review.json");

if (fails.length) {
  console.error(`${fails.length} of ${n} checks fail`);
  for (const f of fails) console.error("FAIL " + f);
  process.exit(1);
}
console.log(`${n} of ${n} checks pass`);
