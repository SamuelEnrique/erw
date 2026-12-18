// Energy Research Warehouse (ERW) site, chain 805 (session 14502, Samuel's rulings of 6 December 2026): Thesis Builder's
// report, its Run box and the steps of a run, drawn to HTML as the server draws them first, without building the site
// (scripts/tsx-loader.mjs). What it holds:
//   - a report written before 6 December 2026 (no status, no latest round, no "last twelve months", no open questions)
//     draws exactly the columns and parts it drew: Company, Kind, Measure, Value, As of; no new heading;
//   - a report with the new fields draws them: the Companies tab's Company, Status, Role in the niche, Latest round,
//     As of (no "Measure"), the round with the row's sources, a placeholder where none is given; "The last twelve
//     months" under Timing, in the order given, each date in words; "Open questions" under the risks;
//   - the tab once labeled "Incumbents" reads "Companies" at the same address;
//   - a reviewer's Run box: the form is there, Run is disabled, one plain line says so, no count of runs and no promise
//     of minutes; the internal view's box has Run enabled and no such line;
//   - the "Try" examples are the niches of the finished reports the reader is shown, in order;
//   - the steps of a run are drawn in the runner's order.
// The reports are the stand-in's made-up ones (scripts/thesis-stub.mjs): no company's. No server, no network, no click.
//   node --no-warnings --import ./scripts/tsx-register.mjs scripts/test-thesis-report-render.mjs
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { MARKET, MARKET_NEW, DONE, fixtureReport, marketReport, marketReportNew } from "./thesis-stub.mjs";

const { ReportTabs } = await import("../components/thesis/Report.tsx");
const { RunForm } = await import("../components/thesis/RunForm.tsx");
const { RunSteps } = await import("../components/thesis/HowItWorks.tsx");
const view = await import("../lib/thesis/view.ts");
const progress = await import("../lib/thesis/progress.ts");
const showcase = await import("../lib/thesis/showcase.ts");
const runwords = await import("../lib/thesis/runwords.ts");

let n = 0, failed = 0;
const ok = (c, what) => { n += 1; if (c) console.log(`ok   ${what}`); else { failed += 1; console.log(`FAIL ${what}`); } };
const text = (html) => html.replace(/<[^>]+>/g, " ").replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/\s+/g, " ").trim();
const heads = (html) => [...html.matchAll(/<th class="[^"]*align-bottom[^"]*"[^>]*>([\s\S]*?)<\/th>/g)].map((m) => text(m[1]));
const LONG_DASH = new RegExp(`[${String.fromCharCode(0x2014, 0x2013)}]`);
const tab = (id, report, tabId) => renderToStaticMarkup(h(ReportTabs, { run: { run_id: id, report, pitchbook: null, pitchbook_request: null }, choice: { run: id, tab: tabId } }));
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);

// ---- a report written before: one company with no status, as every stored report holds them
const OLD_PLAYER = { name: "Fixture Old Co", kind: "public company", ticker: "FXO", metric: "Role in the niche", value: "Fixture: the old role.", as_of: "2026-10", sources: ["S1"] };
const old = { ...marketReport(), incumbents: { fact: { text: "Fixture incumbents fact.", sources: ["S1"] }, players: [OLD_PLAYER] },
  risks: [{ risk: "Fixture market risk.", how: "Fixture: how it would bite.", not_known: "Fixture: what is not known.", sources: ["S1"] }] };
{
  const inc = tab(MARKET, old, "incumbents");
  ok(same(heads(inc), ["Company", "Kind", "Measure", "Value", "As of"]) && text(inc).includes("Fixture Old Co") && text(inc).includes("FXO") && text(inc).includes("public company") && text(inc).includes("Role in the niche")
    && text(inc).includes("Fixture: the old role.") && text(inc).includes("Oct 2026") && !inc.includes("data-player-status") && !inc.includes("data-player-round"),
    `a report written before draws its companies as it did: ${heads(inc).join(", ")}`);
  const tim = tab(MARKET, old, "timing");
  ok(tim.includes('data-timing="being installed"') && text(tim).includes("Fixture timing text.") && text(tim).includes("Fixture evidence.") && !tim.includes("data-timing-changed") && !text(tim).includes("The last twelve months"),
    "its Timing tab holds the stage, the text and the evidence, and no last twelve months");
  const risks = tab(MARKET, old, "risks");
  ok(same(heads(risks), ["Risk", "How", "Not known"]) && text(risks).includes("Fixture: what is not known.") && !risks.includes("data-open-questions") && !text(risks).includes("Open questions"),
    "its Risks tab holds the table and no open questions");
  const v1 = fixtureReport();
  ok(text(tab(DONE, v1, "incumbents")).includes(view.EMPTY_TAB) && text(tab(DONE, v1, "risks")).includes("Fixture: what is not known.") && text(tab(DONE, v1, "timing")).includes("This run was written before the Timing tab existed."),
    "a run written before 9 October 2026 draws as it did: no company, its risk, no Timing tab");
  const empty = { ...marketReport(), risks: [] };
  ok(text(tab(MARKET, empty, "risks")).includes(view.EMPTY_TAB), "a Risks tab with no risk and no question says nothing was found");
}

// ---- a report with the fields of 6 December 2026
const now = marketReportNew();
{
  const inc = tab(MARKET_NEW, now, "incumbents");
  const t = text(inc);
  ok(same(heads(inc), ["Company", "Status", "Role in the niche", "Latest round", "As of"]) && !heads(inc).includes("Measure") && !heads(inc).includes("Kind"),
    `the Companies tab of a report with a status draws ${heads(inc).join(", ")}, and no Measure column`);
  const rows = [...inc.matchAll(/<tr[^>]*data-player="([^"]*)"[^>]*data-player-status="([^"]*)"[^>]*>([\s\S]*?)<\/tr>/g)].map((m) => ({ name: m[1], status: m[2], html: m[3], text: text(m[3]) }));
  ok(same(rows.map((r) => [r.name, r.status]), [["Fixture Listed Corp", "Public"], ["Fixture Private Co", "Private"], ["Fixture Unit LLC", "Subsidiary"], ["Fixture Quiet Co", ""]]),
    "each company is a row with its status, in the report's order");
  // chain 900 (session 21037), row AF6 of docs/state/after_freeze.md: "not disclosed" read as a claim that a round exists
  // and is kept private; a listed company or a subsidiary with no round has an empty cell, any other "none in a cited source"
  const cellOf = (r) => /data-player-round="1"[^>]*>([\s\S]*?)<\/td>/.exec(r.html)?.[1] ?? "?";
  ok(rows[0].text.includes("FXLC") && rows[0].text.includes("Public") && rows[0].text.includes("Fixture: builds the fixture machines.") && rows[0].text.includes("Nov 2026")
    && cellOf(rows[0]) === "" && !rows[0].text.includes("not applicable") && !rows[0].text.includes("not disclosed"),
    "a listed company keeps its ticker, and its round cell is empty");
  const round = /data-player-round="1"[^>]*>([\s\S]*?)<\/td>/.exec(rows[1].html)?.[1] ?? "";
  ok(text(round).startsWith("Series C, USD 650 million, February 2026, led by Fixture Fund One") && /data-sources="S1,S9"/.test(round),
    "a private company's latest round is the report's own words, followed by the row's sources");
  ok(cellOf(rows[2]) === "" && !rows[2].text.includes("not disclosed"), "a subsidiary whose round the report marks as not disclosed has an empty cell");
  ok(/>not stated</.test(rows[3].html) && /title="No cited source gives a funding round for this company\."[^>]*>none in a cited source</.test(rows[3].html)
    && !rows[3].text.includes("not disclosed"), "a company no source classifies reads not stated, and one with no round none in a cited source");
  ok(!t.includes("Role in the niche Role in the niche") && (t.match(/Role in the niche/g) ?? []).length === 1, "the constant Measure is not repeated in the rows: Role in the niche is the column's header, once");

  const tim = tab(MARKET_NEW, now, "timing");
  const items = [...tim.matchAll(/<li[^>]*data-changed="([^"]*)"[^>]*>([\s\S]*?)<\/li>/g)].map((m) => [m[1], text(m[2])]);
  ok(/data-timing-changed="4"/.test(tim) && text(tim).includes("The last twelve months") && same(items.map((i) => i[0]), ["2026-11-14", "2026-03", "2026", ""])
    && items[0][1].startsWith("14 Nov 2026 Fixture: the newest change.") && items[1][1].startsWith("Mar 2026 Fixture: a change in March.") && items[2][1].startsWith("2026 Fixture: a change dated by its year.")
    && items[3][1].startsWith("Fixture: a change with no date."),
    `Timing draws the last twelve months in the order given, each date in words (${items.map((i) => i[1].slice(0, 11)).join(" | ")})`);
  ok(/data-changed="2026-03"[\s\S]*?data-sources="S9"/.test(tim) && tim.indexOf("Evidence") < tim.indexOf("The last twelve months"), "each change carries its sources, under the evidence");

  // the Capital tab: a date at its source's precision in words, a bare year as the year, a placeholder as it was
  const cap = tab(MARKET_NEW, now, "capital");
  const dates = [...cap.matchAll(/<td[^>]*data-capital-date="([^"]*)"[^>]*>([\s\S]*?)<\/td>/g)].map((m) => [m[1], text(m[2])]);
  ok(same(dates, [["2025-11", "Nov 2025"], ["2024-09-30", "30 Sep 2024"], ["2026", "2026"]]) && /data-missing="not_confirmed"[^>]*>not confirmed</.test(cap) && !/Invalid Date|NaN/.test(cap),
    `Capital draws each round's date in words: ${dates.map((d) => `${d[0]} as ${d[1]}`).join(", ")}; a date no source gives stays a placeholder`);
  ok(!text(cap).includes("Fixture fact of capital.") && !/<p class="mb-3 max-w-4xl text-sm"><span|<p class="mb-3 max-w-4xl text-sm"><\/p>/.test(cap) && text(cap).includes("USD 650 million"), "a head sentence with no text draws nothing, not an empty line with its sources");
  const noHeads = { ...now, incumbents: { ...now.incumbents, fact: { text: "", sources: ["S1"] } }, timing: { ...now.timing, text: { text: "", sources: ["S1"] } } };
  ok(!text(tab(MARKET_NEW, noHeads, "incumbents")).includes("Fixture companies fact.") && /data-player="Fixture Listed Corp"/.test(tab(MARKET_NEW, noHeads, "incumbents"))
    && /data-timing-changed="4"/.test(tab(MARKET_NEW, noHeads, "timing")) && !text(tab(MARKET_NEW, noHeads, "timing")).includes("Fixture timing text."), "the Companies and Timing tabs draw their rows when their head sentence is empty");
  // a head sentence that cites many sources: the ids break between them (read at 390 px, a list of eighteen on one
  // line made the page 561 px wide); up to three stay on one line, as they did
  const many = ["S1", "S9", "S1", "S9", "S1", "S9", "S1", "S9"];
  const longHead = tab(MARKET_NEW, { ...now, incumbents: { ...now.incumbents, fact: { text: "Fixture companies fact with many sources.", sources: many } } }, "incumbents");
  const sup = (html, ids) => new RegExp(`<sup class="([^"]*)" data-sources="${ids}"`).exec(html)?.[1] ?? "none";
  ok(!sup(longHead, many.join(",")).includes("whitespace-nowrap") && sup(longHead, "S1,S9").includes("whitespace-nowrap") && sup(tab(MARKET, old, "incumbents"), "S1").includes("whitespace-nowrap"),
    "a long list of sources may break between ids; a list of up to three stays on one line");
  const oldCap = tab(DONE, fixtureReport(), "capital");
  ok(text(oldCap).includes("2025-03") && !text(oldCap).includes("Mar 2025"), "a run written before 9 October 2026 keeps its Capital dates as they were written");

  const risks = tab(MARKET_NEW, now, "risks");
  const qs =[...risks.matchAll(/<li[^>]*data-open-question="1"[^>]*>([\s\S]*?)<\/li>/g)].map((m) => text(m[1]));
  ok(/data-open-questions="2"/.test(risks) && text(risks).includes("Open questions") && qs.length === 2 && qs[0].startsWith("Fixture question one? Fixture: why question one matters.") && /data-open-question="1"[\s\S]*data-sources="S1,S9"/.test(risks)
    && risks.indexOf("Fixture market risk.") < risks.indexOf("Open questions"), "Risks draws the open questions under the table, each with its one line and its sources");
  const onlyQuestions = tab(MARKET_NEW, { ...now, risks: [] }, "risks");
  ok(!text(onlyQuestions).includes(view.EMPTY_TAB) && /data-open-questions="2"/.test(onlyQuestions), "open questions with no risk are still drawn");

  const trends = tab(MARKET_NEW, now, "trends");
  ok((trends.match(/data-chart="trend"/g) ?? []).length === 3 && (trends.match(/data-trend="/g) ?? []).length === 3 && !trends.includes('data-missing="no_series"'), "a report whose every trend is drawn shows three trends, three charts, and no trend without a series");
  // chain 900 (session 21037), row AF3: the license the run recorded follows the source line; a run that recorded none shows none
  ok((trends.match(/data-source-license="1"/g) ?? []).length === 1 && text(trends).includes("; license: public")
    && !tab(MARKET, marketReport(), "trends").includes("data-source-license"), "a drawn series names its table's license when the run recorded it, and only then");
}

// ---- the tab's label, and no long dash anywhere
{
  const any = tab(MARKET_NEW, now, "scope");
  const label = /<a[^>]*data-tab="incumbents"[^>]*>([^<]*)<\/a>/.exec(any)?.[1];
  ok(label === "Companies" && /href="\/thesis\?run=fixture-market-new&amp;tab=incumbents"[^>]*data-tab="incumbents"|data-tab="incumbents"[^>]*href="\/thesis\?run=fixture-market-new&amp;tab=incumbents"/.test(any) && !/>Incumbents</.test(any),
    `the tab reads "${label}" and keeps its address (tab=incumbents)`);
  ok(view.TABS.every((t) => !LONG_DASH.test(tab(MARKET_NEW, now, t.id)) && !LONG_DASH.test(tab(MARKET, old, t.id))), `none of the ${view.TABS.length} tabs of either report holds an em or en dash`);
  ok(view.TABS.every((t) => !/\bundefined\b|\bNaN\b|\[object Object\]/.test(text(tab(MARKET_NEW, now, t.id)))), "and none holds undefined, NaN or an object written as text");
}

// ---- the Run box
{
  const reviewerList = showcase.showcaseFor(true), internalList = showcase.showcaseFor(false);
  const examples = (html) => [...html.matchAll(/data-thesis-example="([^"]*)"/g)].map((m) => m[1].replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&#x27;/g, "'"));
  const rev = renderToStaticMarkup(h(RunForm, { reviewer: { preview: false, reports: reviewerList.length } }));
  const button = /<button[^>]*data-thesis-run="1"[^>]*>/.exec(rev)?.[0] ?? "";
  const line = /<p[^>]*data-thesis-off="1"[^>]*>([\s\S]*?)<\/p>/.exec(rev)?.[1] ?? "";
  ok(runwords.REVIEWER_RUNS_OFF === true && rev.includes('data-thesis-form-for="reviewer"') && /<input[^>]*name="niche"/.test(rev) && /<input[^>]*name="stage"/.test(rev) && /<input[^>]*name="geography"/.test(rev) && /\sdisabled=""/.test(button),
    "a reviewer still sees the form, and its Run button is disabled");
  ok(text(line) === runwords.runsOffWords(reviewerList.length) && text(line).startsWith("Live runs are off for this preview: each run calls a paid model.") && /aria-describedby="thesis-run-off"/.test(button),
    `one plain line under it says so: "${text(line)}"`);
  ok(!/Runs from this link|runs? left|runs a day|A run takes about|the report opens on this page|data-thesis-left|data-look="fold"/.test(rev), "nothing in a reviewer's box promises a run: no count of runs, no minutes, no fold");
  ok(same(examples(rev), reviewerList.map((s) => s.niche)), `a reviewer's Try examples are the niches of the reports a reviewer is shown, in order (${examples(rev).join("; ") || "none"})`);
  const preview = renderToStaticMarkup(h(RunForm, { reviewer: { preview: true, reports: reviewerList.length } }));
  ok(/\sdisabled=""/.test(/<button[^>]*data-thesis-run="1"[^>]*>/.exec(preview)?.[0] ?? "") && preview.includes('data-thesis-off="1"'), "the internal view's preview of a reviewer's page shows the same closed box");
  const own = renderToStaticMarkup(h(RunForm, {}));
  const ownButton = /<button[^>]*data-thesis-run="1"[^>]*>/.exec(own)?.[0] ?? "";
  ok(own.includes('data-thesis-form-for="internal"') && !/\sdisabled=""/.test(ownButton) && !own.includes("data-thesis-off") && !own.includes("Runs are switched off"), "the internal view's box runs as before: Run enabled, no such line");
  ok(same(examples(own), internalList.map((s) => s.niche)), `the internal view's Try examples are the niches of its own list, in order (${examples(own).join("; ") || "none"})`);
  ok(/<button[^>]*type="button"[^>]*data-thesis-example=/.test(own) || internalList.length === 0, "an example is a plain button: it fills the box and sends nothing");
}

// ---- the words of the closed box, for no, one and several reports
ok(runwords.runsOffWords(0) === "Live runs are off for this preview: each run calls a paid model." && runwords.runsOffWords(1) === "Live runs are off for this preview: each run calls a paid model. The report on this page was written by this tool."
  && runwords.runsOffWords(3) === "Live runs are off for this preview: each run calls a paid model. The reports on this page were written by this tool.", "the line names the finished report, or reports, only when one is listed");

// ---- the steps of a run
{
  const steps = renderToStaticMarkup(h(RunSteps));
  const ids = [...steps.matchAll(/data-thesis-step="([a-z]+)"/g)].map((m) => m[1]);
  ok(same(ids, ["niche", "research", "scope", "money", "series", "policy", "check", "open"]) && same(ids, progress.RUN_STEPS.map((s) => s.id)) && new RegExp(`data-thesis-steps="${ids.length}"`).test(steps) && /^<ol[\s>]/.test(steps),
    `the steps are one ordered list of ${ids.length}, in the runner's order`);
  ok(progress.RUN_STEPS.every((s) => text(steps).includes(s.label) && text(steps).includes(s.line) && s.line.length <= 100 && !LONG_DASH.test(s.label + s.line)) && !/<details|data-look="fold"/.test(steps),
    "each step shows its short name and one line, open, in no fold");
  ok(/report mills and licensed databases are never read/i.test(text(steps)) && /A number no source holds is not shown/.test(text(steps)) && /drawn only when a real series measures it/.test(text(steps)),
    "the steps say what is never read, when a trend is drawn, and what happens to a number no source holds");
}

console.log(`${n - failed} of ${n} checks pass`);
process.exitCode = failed ? 1 : 0;
