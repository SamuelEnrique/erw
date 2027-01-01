// Energy Research Warehouse (ERW) site, session 49510 (chain 1016): every page's words against its budget (scripts/word-budget.mjs).
//
//   node --import ./scripts/alias-register.mjs scripts/check-words.mjs http://localhost:3000
//
//   --new            the pages marked new alone (a few seconds)
//   --jobs N         browsers at once (default 3)
//   --json FILE      the rows, for a later comparison
//   WORDS_PAGES      addresses to read instead of the list, with commas between (an argument that begins with "/" is rewritten by Git Bash)
//
// It opens each page of the release list (lib/release.ts), and one of each family whose addresses carry a name, in the machine's own browser through the internal view, at 1440 by 900 and at 390
// by 844, scrolls it once to its foot and back, and counts the words a reader sees with nothing opened. It prints the table, worst first.
// Exit 0: no page marked new is over its budget (the pages over it that are not new are warnings). 1: one is. 2: bad input. 3: a page
// could not be read, so the table is not whole.
import fs from "node:fs";
import { RELEASE } from "@/lib/release";
import { env, sleep, unlockPost, withBrowser } from "./browser.mjs";
import { EXAMPLES, NEW, judge, measure, table, typeOf } from "./word-budget.mjs";

const args = process.argv.slice(2), base = args.find((a) => /^https?:/.test(a))?.replace(/\/$/, "");
const after = (name) => { const i = args.indexOf(name); return i < 0 ? undefined : args[i + 1]; };
if (!base) { console.error("check-words: give the address of a running site, for example http://localhost:3000"); process.exit(2); }
const jobs = Math.max(1, Math.min(4, Number(after("--jobs") ?? 3)));
const named = process.env.WORDS_PAGES?.split(",").map((p) => p.trim()).filter(Boolean);
const pages = (named ?? (args.includes("--new") ? NEW : [...new Set([...Object.keys(RELEASE), ...EXAMPLES, ...NEW])])).filter((p) => !/\[/.test(p) && typeOf(p) !== "reference");

// the internal view once, for every browser: the door counts each try (lib/guard.ts)
const door = await unlockPost(base, env("INTERNAL_COSTS_TOKEN")), cookies = door.headers.getSetCookie().map((c) => c.split(";")[0]).map((c) => [c.slice(0, c.indexOf("=")), c.slice(c.indexOf("=") + 1)]);
if (!cookies.length) { console.error(`check-words: the internal view did not open (HTTP ${door.status})`); process.exit(2); }

const queue = [...pages], rows = [], unread = [], moved = [], taken = new Set();
const read = async (b, page, width, height) => {
  await b.send("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: 1, mobile: width < 500 });
  await b.go(base + page);
  await b.evaluate("document.fonts.ready.then(() => 1)");
  await b.evaluate(`(async () => { for (let y = 0, k = 0; y < document.documentElement.scrollHeight && k < 60; y += ${height}, k += 1) { scrollTo(0, y); await new Promise((r) => setTimeout(r, 25)); } scrollTo(0, 0); })()`);
  await sleep(350);
  return b.evaluate(`(${measure})()`);
};
const work = () => withBrowser(async (b) => {
  for (const [name, value] of cookies) await b.send("Network.setCookie", { name, value, url: base });
  for (let page = queue.shift(); page; page = queue.shift()) {
    try {
      const wide = await read(b, page, 1440, 900), at = wide.path;
      // an old address is its new page's: that page has one row, under its own address and type
      if (at !== page) moved.push(`${page} leads to ${at}`);
      if (taken.has(at) || (at !== page && pages.includes(at)) || typeOf(at) === "reference") continue;
      taken.add(at);
      const phone = await read(b, page, 390, 844);
      rows.push(judge({ page: at, words: wide.words, wide: wide.first, phone: phone.first, screens: wide.screens }));
    } catch (e) { unread.push(`${page}: ${e.message}`); }
  }
  return true;
});
const opened = await Promise.all(Array.from({ length: Math.min(jobs, pages.length) }, work));
if (opened.some((o) => o === null)) { console.error("check-words: no browser on this machine: not proven here"); process.exit(3); }

console.log(table(rows));
const over = rows.filter((r) => r.over), failed = over.filter((r) => r.isNew);
console.log(`\n${rows.length} pages read, ${over.length} over their budget: ${over.length - failed.length} warned about, ${failed.length} marked new and failing.`);
for (const m of moved) console.log(`note: ${m}`);
for (const u of unread) console.log(`not read: ${u}`);
if (after("--json")) fs.writeFileSync(after("--json"), JSON.stringify(rows, null, 1));
process.exitCode = failed.length ? 1 : unread.length ? 3 : 0;
