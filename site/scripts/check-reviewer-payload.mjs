// Energy Research Warehouse (ERW) site, chain 800, session 13010 (Samuel's word of 5 December 2026, items G1 and P8): what
// a reviewer's browser RECEIVES on every page the reviewer link opens, read byte for byte, not only what it shows.
//
// G1: "decide reviewer status on the server so no battery or held-grid data is in the page payload a reviewer receives,
// not only hidden from view, with a test that greps the payload". P8: "no repository link in a reviewer's view".
//
//   node scripts/check-reviewer-payload.mjs                 start the built site (next start) on a free port, as a
//                                                           reviewer, scan every page, stop it
//   node scripts/check-reviewer-payload.mjs --port 3871     the same on a named port (refused when taken)
//   node scripts/check-reviewer-payload.mjs --pages /terms,/about     only these pages (and the controls)
//   node scripts/check-reviewer-payload.mjs --json runs/x.json        also write every finding as JSON
//   node scripts/check-reviewer-payload.mjs --strict        also fail on a battery word or held grid's name the page SHOWS
//
// The server this script starts is its own: the reviewer switch on (REVIEWER_LINKS=on) and one test token made here at
// random (REVIEWER_TOKENS=reviewer-1:<its digest>), in that process's environment only; nothing is written to any file
// but --json's, and no deployed site is read. The token goes through the door (/r/<token>) as a reviewer's does, and the
// cookie the door sets is the one every request carries.
//
// Every page a reviewer may open (lib/reviewer.ts REVIEWER_PAGES, less NEVER) is asked for four ways: the HTML (with the
// page's flight payload inside it, the self.__next_f.push chunks), the flight payload a client navigation asks for
// (header RSC: 1), the prefetch (RSC: 1 and Next-Router-Prefetch: 1, with an _rsc query), and the transport address
// <page>.rsc (next start answers 404 there; a host that serves it serves the same flight). Three words are looked for:
//   battery   battery, batteries, storage, BESS, and the two games' names (not inside a URL, a CSS name or a file name
//             joined by a hyphen: var(--color-fuel-storage) is a colour, eso.ky/storage/... a publisher's folder)
//   held      a held grid's name: PJM, MISO, NYISO, ISO-NE, their long names, and their slugs and EIA codes in an address
//             (pjm, miso, nyiso, isone, nyis, isne). A name a "license needed" note stands beside is the note, allowed
//   repo      the public repository's address, github.com/<owner>/erw
// and an answer FAILS on:
//   - any repo match, anywhere in it (P8: the repository's address is out of the page a reviewer receives);
//   - a battery or held match that the page carries but does not show (G1): a string of the flight payload, or an
//     attribute of the HTML, whose words around the match are not in the page's shown text. The shown text is what a
//     reviewer reads: the HTML's text, the title, aria-label, alt and placeholder attributes, the page's title and
//     description, and the hovers the page draws (a tip or why of the flight, a title of a link the reviewer may open).
// A battery word or held grid's name the page SHOWS is counted and listed, not failed (--strict fails on it): the pages a
// reviewer reads were opened by Samuel's rulings with what they show (the method notes, session 12206, less those NEVER
// shuts; the Grid tool's fuel mix, whose batteries and storage lines stay, his ruling that a grid's own totals stay
// whole; the Lower 48 tables, which list every grid's EIA-930 figures). What a page shows is a question of words for his
// ruling; what it carries unseen is G1's, and is always a fault.
//
// Two controls keep the scan from passing blind: a listed page that answers the in-review page, or not 200, fails (it
// was not read); and, when the build's environment holds INTERNAL_COSTS_TOKEN, the internal view's payload of the Grid
// tool (California) and of /terms must carry the battery words and the repository link (the internal view keeps both),
// so the rules do fire on a payload that carries them.
//
// Chain 800, session 13060 (the laptop's audit of main, 5 December 2026, rows LA1, LA2, LA10, LA11, LA29 and LA48): the
// addresses a reviewer reaches by typing, not by a link. Each of REFUSED must answer the reviewer 404 or the in-review
// page (a file of proxy.ts HELD_FILES, a route of the home battery game, a held grid chosen by ba, node or a spelling
// lib/gridtool.ts gridBy reads); each of NARROW must answer 200 with no battery or storage word in its body (the
// reviewer's form of a file the Grid tool fetches, lib/withoutstorage.ts); each of OPENED must answer 200 (a gallery chart
// /research fetches for a reviewer: the gate must not shut what the page needs). With the internal token, the internal
// view must read a refused file and the whole form of a narrow one, battery words and all.
//
// Exit codes: 0 no finding; 1 a finding, or a control failed; 2 bad input or no build; 3 the server did not answer.
// No network beyond 127.0.0.1, no model, no data written.
import { spawn, execFileSync } from "node:child_process";
import { createHash, randomBytes } from "node:crypto";
import { existsSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import net from "node:net";
import path from "node:path";
import { fileURLToPath } from "node:url";

const SITE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const ROOT = path.resolve(SITE, "..");

// ---- the words ---------------------------------------------------------------------------------------------------
export const RULES = {
  battery: /(?<![\w-])(?:batter(?:y|ies)|storage|BESS|home battery game|EV game)(?![\w-])/gi,
  held: /\b(?:PJM(?: Interconnection)?|MISO|NYISO|ISO-NE|ISO New England|New York (?:Independent System Operator|ISO)|Midcontinent(?: Independent System Operator)?)\b|(?<=[\s"'/=?&,(])(?:pjm|miso|nyiso|isone|nyis|isne)(?=[\s"'/&,)#.]|$)/g,
  repo: /github\.com\/[A-Za-z0-9_.-]+\/erw(?![A-Za-z0-9_-])/gi,
};
/** A held grid named beside one of these is named as held, in a note: allowed (NOTE_SPAN characters each side). */
export const HELD_NOTE = /licen[cs]e needed|licensed source needed|held for a license|licen[cs]e (?:is )?(?:held|review)|terms (?:bar|forbid)|paused/i;
const NOTE_SPAN = 160;
const CONTEXT = 90;
const PHRASE = 30;

const ent = (s) => s.replace(/&quot;/g, '"').replace(/&#x27;|&#39;|&apos;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&");
/** Letters and digits alone, in lower case: the shown text and a phrase compared so, a space, a tag or a dash between
 *  words cannot hide a match (a flight string and the HTML text it becomes differ in spaces and punctuation). */
const keyOf = (s) => s.replace(/<!-- -->/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "");
const tagless = (s) => ent(s.replace(/<[^>]+>/g, " "));
const HTML_STRING = /<\/?(?:p|td|th|tr|li|ul|ol|code|h[1-6]|a|span|strong|em|table|thead|tbody|div|details|summary|br|sub|sup|pre|blockquote)(?:\s[^>]*)?\/?>/i;

/** Undo the escapes a payload carries its text in: JSON and JS string escapes, HTML entities (for the repo rule). */
export function plainText(s) {
  return ent(s
    .replace(/\\u([0-9a-fA-F]{4})/g, (_, h) => String.fromCharCode(parseInt(h, 16)))
    .replace(/\\x([0-9a-fA-F]{2})/g, (_, h) => String.fromCharCode(parseInt(h, 16)))
    .replace(/\\([\\"'/])/g, "$1"));
}

/** The address the match at i of s stands in, if any: "web" for another site's (http, https), "site" for a path. */
function inUrl(s, i) {
  const start = s.lastIndexOf(" ", i) + 1;
  const token = s.slice(start, s.indexOf(" ", i) < 0 ? s.length : s.indexOf(" ", i));
  if (/https?:\/\//.test(token)) return "web";
  return /^\/[\w%./?=&-]*$/.test(token.replace(/[),.;:'"]+$/, "")) ? "site" : "";
}

/** The matches of the battery and held rules in s: [{rule, word, at}]. A held name beside a license note is left out. */
export function wordsIn(s) {
  const out = [];
  for (const rule of ["battery", "held"]) {
    const re = RULES[rule];
    re.lastIndex = 0;
    for (let m = re.exec(s); m; m = re.exec(s)) {
      const url = inUrl(s, m.index);
      if (rule === "battery" && url === "web") continue;   // a publisher's folder (eso.ky/storage/...); a site path to a battery page is judged
      if (rule === "held" && url) continue;               // a held grid in an address: see ADDRESS
      if (rule === "held" && HELD_NOTE.test(s.slice(Math.max(0, m.index - NOTE_SPAN), m.index + m[0].length + NOTE_SPAN))) continue;
      out.push({ rule, word: m[0], at: m.index });
    }
  }
  return out;
}

/** The repository's address anywhere in an answer: [{rule, word, context}]. */
export function repoIn(body) {
  const text = plainText(body);
  const out = [];
  RULES.repo.lastIndex = 0;
  for (let m = RULES.repo.exec(text); m; m = RULES.repo.exec(text)) {
    out.push({ rule: "repo", word: m[0], where: "anywhere", context: text.slice(Math.max(0, m.index - CONTEXT), m.index + m[0].length + CONTEXT).replace(/\s+/g, " ") });
  }
  return out;
}

// ---- what a reviewer may open, and so what a link shows ------------------------------------------------------------
/** The pages a reviewer may open, from lib/reviewer.ts itself (read as text: no TypeScript loader needed). */
export function reviewerRules() {
  const src = readFileSync(path.join(SITE, "lib", "reviewer.ts"), "utf8");
  const never = /export const NEVER = \/(.+)\/([a-z]*);\r?\n/.exec(src);
  const held = /export const HELD_GRID = \/(.+)\/([a-z]*);\r?\n/.exec(src);
  const pages = [...src.matchAll(/\{ path: "([^"]+)", under: (true|false) \}/g)].map((m) => ({ path: m[1], under: m[2] === "true" }));
  // chain 800, session 13060 (row LA11): the query's grid words, read from the same file (ba and node since then)
  const keys = /export const GRID_KEYS = \[([^\]]+)\];/.exec(src);
  if (!never || !held || !keys || pages.length < 5) throw new Error("lib/reviewer.ts: NEVER, HELD_GRID, GRID_KEYS or REVIEWER_PAGES not found");
  return { NEVER: new RegExp(never[1], never[2]), HELD_GRID: new RegExp(held[1], held[2]), GRID_KEYS: [...keys[1].matchAll(/"([a-z]+)"/g)].map((m) => m[1]), pages };
}
const RV = reviewerRules();
const plainPath = (p) => { let q = p.split(/[?#]/)[0].replace(/\/+$/, "") || "/"; try { q = decodeURIComponent(q); } catch { /* as it is */ } return q; };
/** lib/reviewer.ts queryMay: a word read as lib/gridtool.ts gridBy reads it (session 13060, row LA11). */
function queryMay(search) {
  const q = new URLSearchParams(search.replace(/^\?/, "").split("#")[0]);
  for (const k of RV.GRID_KEYS) for (const v of q.getAll(k)) for (const g of v.split(",")) if (RV.HELD_GRID.test(g.toLowerCase().replace(/[^a-z0-9]/g, ""))) return false;
  return true;
}
/** lib/reviewer.ts reviewerMay, as the proxy reads it. */
export function reviewerMay(address) {
  const p = plainPath(address);
  if (RV.NEVER.test(p)) return false;
  const at = address.indexOf("?");
  if (at >= 0 && !queryMay(address.slice(at + 1))) return false;
  return RV.pages.some((e) => p === e.path || (e.under && p.startsWith(e.path + "/")));
}
/** Does a reviewer see a link to this address drawn as a link (so its title is a hover the reviewer reads)? Another site,
 *  a place on the page, a file, or a page the reviewer may open; components/SiteLink.tsx draws any other as plain text. */
function linkShown(href) {
  if (/^(https?:|mailto:|#)/i.test(href)) return true;
  if (href.startsWith("?")) return queryMay(href);
  if (/^\/(api|_next)\//.test(href) || /\.[a-z0-9]+$/i.test(href.split(/[?#]/)[0])) return true;
  return reviewerMay(href);
}

// ---- the flight payload --------------------------------------------------------------------------------------------
/** The flight payload an HTML page carries: its self.__next_f.push([1, "..."]) chunks, joined. */
export function flightOfHtml(html) {
  let out = "";
  for (const m of html.matchAll(/self\.__next_f\.push\((\[[\s\S]*?\])\)<\/script>/g)) {
    try { const a = JSON.parse(m[1]); if (typeof a[1] === "string") out += a[1]; } catch { /* a chunk that is not data */ }
  }
  return out;
}

/** The rows of a flight payload: "<id>:<tag><data>", a T row carrying its length in bytes. */
function rowsOf(flight) {
  const buf = Buffer.from(flight, "utf8");
  const rows = [];
  let i = 0;
  while (i < buf.length) {
    const colon = buf.indexOf(0x3a, i);
    if (colon < 0) break;
    let j = colon + 1, tag = "";
    while (j < buf.length && buf[j] >= 0x41 && buf[j] <= 0x5a) { tag += String.fromCharCode(buf[j]); j += 1; }
    if (tag === "T") {
      const comma = buf.indexOf(0x2c, j);
      const len = parseInt(buf.subarray(j, comma).toString(), 16);
      if (comma > 0 && Number.isFinite(len)) { rows.push({ tag, text: buf.subarray(comma + 1, comma + 1 + len).toString() }); i = comma + 1 + len; continue; }
    }
    const nl = buf.indexOf(0x0a, j);
    const end = nl < 0 ? buf.length : nl;
    rows.push({ tag, text: buf.subarray(j, end).toString() });
    i = end + 1;
  }
  return rows;
}

/** Every string of a flight payload with what it is to a reviewer: "shown" (a hover the page draws), "text" (an
 *  element's text) or "prop" (any other value: an address, a data attribute, a value handed to a component). */
export function flightStrings(flight) {
  const out = [];
  const emit = (s, kind) => { if (typeof s === "string" && s.length > 2 && !/^\$[A-Za-z@]?[0-9a-fA-F]*$/.test(s)) out.push({ s, kind }); };
  const walk = (v, kind) => {
    if (typeof v === "string") return emit(v, kind);
    if (Array.isArray(v)) {
      if (v[0] === "$" && typeof v[1] === "string" && v.length >= 4) return element(v[1], v[3], kind === "shown");
      for (const x of v) walk(x, kind);
      return;
    }
    if (v && typeof v === "object") for (const x of Object.values(v)) walk(x, kind === "shown" ? "shown" : "prop");
  };
  const element = (type, props, inHover) => {
    if (!props || typeof props !== "object") return;
    const native = /^[a-z]/.test(type);
    for (const [k, val] of Object.entries(props)) {
      if (k === "children") walk(val, inHover ? "shown" : "text");
      else if (k === "dangerouslySetInnerHTML" && val && typeof val.__html === "string") emit(tagless(val.__html), inHover ? "shown" : "text");
      else if ((k === "title" || k === "aria-label") && typeof val === "string") emit(val, inHover || native || (typeof props.href === "string" && linkShown(props.href)) ? "shown" : "prop");
      else if (k === "tip" || k === "why") walk(val, "shown");
      else walk(val, inHover ? "shown" : "prop");
    }
  };
  /** A row that is not JSON as it stands: each of its string literals, and a literal that is itself a payload (a flight
   *  carried inside a string, as a transport address may answer) read again, at most twice deep. */
  const loose = (text, depth) => {
    for (const m of text.matchAll(/"((?:[^"\\]|\\.)*)"/g)) {
      let s;
      try { s = JSON.parse(`"${m[1]}"`); } catch { s = m[1]; }
      if (depth < 2 && /\["\$",/.test(s)) {
        let v;
        try { v = JSON.parse(s); } catch { v = undefined; }
        if (v !== undefined) walk(v, "text"); else loose(s, depth + 1);
      } else emit(s, "loose");
    }
  };
  for (const r of rowsOf(flight)) {
    if (r.tag === "T") { emit(r.text, "text"); continue; }
    if (r.tag && r.tag !== "") { if (r.tag === "I" || r.tag === "HL") continue; }
    let v;
    try { v = JSON.parse(r.text); } catch { loose(r.text, 0); continue; }
    walk(v, "text");
  }
  return out;
}

/** What a reviewer reads of an HTML page: its text, the hover and label attributes, its title and description. */
export function shownOfHtml(html) {
  const attrs = [...html.matchAll(/\s(?:title|aria-label|alt|placeholder)="([^"]*)"/g)].map((m) => m[1]);
  const head = [...html.matchAll(/<title>([^<]*)<\/title>|<meta name="description" content="([^"]*)"/g)].map((m) => m[1] ?? m[2]);
  const body = html.replace(/<head[\s\S]*?<\/head>/, " ").replace(/<script[\s\S]*?<\/script>/g, " ").replace(/<style[\s\S]*?<\/style>/g, " ").replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ");
  return keyOf(ent([body, ...attrs, ...head].join(" | ")));
}

/** The HTML's attribute values a reviewer does not read (an address, a data attribute, a value), outside its scripts. */
function attrsOfHtml(html) {
  return [...html.replace(/<script[\s\S]*?<\/script>/g, " ").matchAll(/\s([a-zA-Z:-]+)="([^"]*)"/g)]
    .filter((m) => !/^(title|aria-label|alt|placeholder|class|style)$/.test(m[1])).map((m) => ent(m[2]));
}

/** A held grid's name inside an address (a link's target, a publisher's query: EIA's grid monitor names its respondents
 *  PJM, MISO, NYIS and ISNE in its own addresses) or inside a figure's key (components/Num.tsx's check, "series|<table>|
 *  eia930:PJM|...") is not the grid's data: the figure the key names is judged where it is drawn, with its row's name
 *  and label. A battery word inside a key ("gridq|<queue>|active|storage|mw", the queue table's storage row) is passed
 *  the same way; a battery word inside an address on this site is judged (a link to a battery page carried unseen is a
 *  fault), and one inside another site's address is passed (wordsIn). */
const ADDRESS = /^(?:https?:\/\/|\/|\?|#)\S*$/;
const KEY = /^[^\s|~]*[|~]\S*$/;

/** One answer judged: the hidden matches (fail), the repo matches (fail), and the matches the page shows (counted). */
export function judge(body, shown, isHtml) {
  const hidden = [];
  const seen = { battery: 0, held: 0 };
  const check = (raw, kind, where) => {
    // a string of HTML (a rendered method note handed to a component) is read as its text; "iso:<grid>" is text, not a tag
    const s = HTML_STRING.test(raw) ? tagless(raw) : raw;
    const isAddress = ADDRESS.test(s.trim()), isKey = KEY.test(s.trim());
    for (const w of wordsIn(s)) {
      if (isKey || (w.rule === "held" && isAddress)) continue;   // see ADDRESS and KEY: a battery page's address is judged
      if (kind === "shown") { seen[w.rule] += 1; continue; }
      const phrase = keyOf(s.slice(Math.max(0, w.at - PHRASE), Math.min(s.length, w.at + w.word.length + PHRASE)));
      // a string cut out of a row that is not JSON ("loose") may end mid-tag: its words nearest the match are compared too
      const near = kind === "loose" ? keyOf(s.slice(Math.max(0, w.at - 12), Math.min(s.length, w.at + w.word.length + 12)).replace(/<[^>]*$/, "")) : "";
      if (shown.includes(phrase) || (near && shown.includes(near))) { seen[w.rule] += 1; continue; }
      hidden.push({ rule: w.rule, word: w.word, where, context: s.slice(Math.max(0, w.at - CONTEXT), w.at + w.word.length + CONTEXT).replace(/\s+/g, " ") });
    }
  };
  const flight = isHtml ? flightOfHtml(body) : body;
  for (const x of flightStrings(flight)) check(x.s, x.kind, `flight ${x.kind}`);
  if (isHtml) for (const v of attrsOfHtml(body)) check(v, "prop", "attribute");
  return { hidden, repo: repoIn(body), seen };
}

// ---- the pages -----------------------------------------------------------------------------------------------------
function walkPages(top) {
  const out = [];
  const dir = path.join(SITE, "app", top);
  const walk = (d, rel) => {
    for (const e of readdirSync(d, { withFileTypes: true })) {
      if (e.isDirectory()) { if (!e.name.startsWith("_") && !e.name.startsWith("(")) walk(path.join(d, e.name), `${rel}/${e.name}`); }
      else if (e.name === "page.tsx") out.push(rel || "");
    }
  };
  if (existsSync(dir)) walk(dir, "");
  return out.map((r) => `/${top}${r}`);
}

/** Every address to read: each listed page and the static pages under one, the views of the Grid tool and the
 *  Datacenters page, every open method note and every open Research card. */
export function addresses() {
  const list = new Set();
  for (const e of RV.pages) {
    list.add(e.path);
    if (e.under) for (const p of walkPages(e.path.slice(1))) if (!p.includes("[")) list.add(p);
  }
  // the Grid tool's views and the grids a reviewer may pick (the held four are refused at the door by HELD_GRID)
  for (const v of ["network", "mix", "clean", "gravity"]) list.add(`/grid?view=${v}`);
  for (const g of ["ercot", "caiso", "spp", "us48"]) for (const v of ["network", "mix", "clean", "gravity"]) list.add(`/grid?grid=${g}&view=${v}`);
  list.add("/cost-of-power?view=allgrids");
  // the method notes (docs/methods/*.md) and the Research cards (site/data/findings/*.json with a card_id)
  // the notes the site builds: its content bundle's (scripts/build-content.mjs; a note left out of it is no page), else docs/
  const bundle = path.join(SITE, "content", "docs.json");
  let notes = null;
  try { notes = Object.keys(JSON.parse(readFileSync(bundle, "utf8")).methods ?? {}); } catch { notes = null; }
  if (!notes?.length) notes = readdirSync(path.join(ROOT, "docs", "methods")).filter((f) => f.endsWith(".md")).map((f) => f.slice(0, -3));
  for (const n of notes) list.add(`/data/methods/${n}`);
  for (const f of readdirSync(path.join(SITE, "data", "findings"))) {
    if (!f.endsWith(".json")) continue;
    try { const j = JSON.parse(readFileSync(path.join(SITE, "data", "findings", f), "utf8")); if (j && typeof j.card_id === "string") list.add(`/research/card/${j.card_id}`); } catch { /* not a card */ }
  }
  return [...list].filter((a) => reviewerMay(a)).sort();
}

// ---- the addresses a reviewer reaches by typing (session 13060) ----------------------------------------------------
export const REFUSED = [
  // LA1: the battery and storage files of site/public/analysis-files, a week folder's, a battery Roundup's social picture
  "/analysis-files/findings/batteries_lunch_1600x900.png", "/analysis-files/findings/batteries_curtailment_1600x900.png",
  "/analysis-files/findings/gas_sets_price_1600x900.png",
  "/analysis-files/gallery/storage_evening_peak/window=30.json", "/analysis-files/gallery/watch_battery_discharge_us/.json",
  "/analysis-files/gallery/watch_dam_awards/.json", "/analysis-files/2026-W45/chart_of_the_week.json", "/analysis-files/2026-W45/results.json",
  "/analysis-files/social/2026-W45_watch_battery_discharge_us_social_1080x1080.png", "/analysis-files/social/2026-W45_watch_battery_discharge_us_caption.txt",
  "/analysis-files/gallery/index.json", "/analysis-files/templates.json", "/analysis-files/tables.json",
  // LA2: NYISO's own regulation prices, a held table
  "/analysis-files/gallery/watch_nyiso_reg/.json",
  // LA48: the Network view's stories as files, with their batteries
  "/network/story_east_heat_2025.json", "/network/story_uri_2021.json",
  // LA10: the home battery game's routes
  "/api/play/top?level=2026-12-01&preset=easy:13.5-5-90-v5",
  // LA11: a held grid chosen by ba, node or a spelling gridBy reads
  "/grid?ba=pjm", "/grid?ba=miso", "/grid?ba=nyis", "/grid?ba=isne", "/grid?node=PJM", "/grid?node=MISO", "/grid?node=NYIS",
  "/grid?node=ISNE", "/grid?grid=iso-ne", "/grid?grid=pjm.", "/grid?grid=p-j-m", "/grid?view=network&node=PJM", "/grid?view=mix&ba=pjm",
  // chain 800, session 13122 (LA71 to LA77): the problem sets' dated question files and /attention's week files, two
  // folders proxy.ts HELD_FILES closes whole
  "/problems/2026-10-15/prices-and-your-bill-b2.csv", "/problems/2026-11-21/networks-and-money-e3.csv", "/problems/2026-11-21/networks-and-money-e5.csv",
  "/problems/2026-11-21/know-your-grid-a3.csv", "/problems/2026-11-21/know-your-grid-a5.csv", "/problems/2026-11-21/when-the-grid-broke-c3.csv",
  "/attention/stories/2026-10-05.json", "/attention/stories/2026-11-02.json",
  // chain 800, session 13125 (LA84): one row of energy_projects, while the map is in review (lib/playgate.ts pageRouteClosed)
  "/api/entity?table=energy_projects&id=eia860m:56390",
];
// chain 800, session 13096 (the laptop's audit rows LA13 to LA19; Samuel's rulings of 4 December 2026: batteries are out of
// anything a reviewer reaches, and the storage group is folded into "Other"): the Grid tool's four views, for every grid
// a reviewer may open, must SHOW no battery or storage word, with or without --strict (the internal view keeps them)
export const GRID_NO_BATTERY = (address) => /^\/grid(?:\?|$)/.test(address);
/** The battery and storage words of what the page's body SHOWS a reader: its text and the words read on hover or aloud
 *  (title, aria-label, alt, placeholder) of the body, outside its scripts and styles. The head (the site's description,
 *  "... renewables, storage and transmission", on every page) and the data attributes (data-network-source="storage",
 *  the source of the network's copy) are not the tool's words to a reviewer. */
export function bodyBatteryWords(html) {
  const body = (html.match(/<body[\s\S]*<\/body>/) ?? [html])[0].replace(/<script[\s\S]*?<\/script>/g, " ").replace(/<style[\s\S]*?<\/style>/g, " ");
  const attrs = [...body.matchAll(/\s(?:title|aria-label|alt|placeholder)="([^"]*)"/g)].map((m) => m[1]);
  const text = ent([body.replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " "), ...attrs].join(" | "));
  return wordsIn(text).filter((w) => w.rule === "battery").map((w) => text.slice(Math.max(0, w.at - 50), w.at + w.word.length + 30).replace(/\s+/g, " "));
}
// chain 800, session 13123 (LA87): and two authorities whose plants carried "BESS" in a name; session 13124 (LA86): and
// the price map, which must also carry no held grid's price points ("nodes") and no table named for a held grid (NARROW_HELD)
export const NARROW = ["/grid/authority/erco", "/grid/authority/ciso", "/grid/authority/pjm", "/grid/story/east_heat_2025", "/grid/story/uri_2021",
  "/grid/authority/glhb", "/grid/authority/walc", "/grid/prices-map"];
export const NARROW_HELD = { "/grid/prices-map": /"nodes"|(?:^|[^a-z])(?:pjm|miso|nyiso|isone)_[a-z_]*prices/i };
// not a watch line's file: its name is ".json", which next start answers with 500 (a host serves it); these two have a name
export const OPENED = ["/analysis-files/gallery/forecast_error/ba=erco_window=7.json", "/analysis-files/gallery/negative_price_hours/hub=HB_BUSAVG_iso=ercot_months=12.json"];
const STORAGE_WORD = /batter|storage|(?:^|[^a-z])bess(?:[^a-z]|$)/i;   // session 13123: and "BESS" as a word (LA87)

// ---- the server ----------------------------------------------------------------------------------------------------
const freePort = () => new Promise((res, rej) => { const s = net.createServer(); s.once("error", rej); s.listen(0, "127.0.0.1", () => { const p = s.address().port; s.close(() => res(p)); }); });
const portBusy = (port) => new Promise((res) => { const s = net.createServer(); s.once("error", () => res(true)); s.listen(port, "127.0.0.1", () => s.close(() => res(false))); });

function stopTree(child) {
  if (!child || child.exitCode !== null) return;
  try {
    if (process.platform === "win32") execFileSync("taskkill", ["/pid", String(child.pid), "/T", "/F"], { stdio: "ignore" });
    else process.kill(-child.pid, "SIGTERM");
  } catch { /* already gone */ }
}

async function waitReady(base, ms = 90000) {
  const end = Date.now() + ms;
  while (Date.now() < end) {
    try { const r = await fetch(`${base}/api/reviewer`, { redirect: "manual" }); if (r.status > 0) return true; } catch { /* not yet */ }
    await new Promise((r) => setTimeout(r, 500));
  }
  return false;
}

const digestOf = (prefix, token) => createHash("sha256").update(`${prefix}${token}`).digest("hex");

function envValue(name) {
  if (process.env[name]) return process.env[name];
  const f = path.join(SITE, ".env.local");
  if (!existsSync(f)) return "";
  const m = new RegExp(`^${name}=(.*)$`, "m").exec(readFileSync(f, "utf8"));
  return m ? m[1].trim().replace(/^["']|["']$/g, "") : "";
}

// ---- the reads -----------------------------------------------------------------------------------------------------
const WAYS = [
  ["html", (a) => a, {}],
  ["rsc", (a) => a, { RSC: "1" }],
  ["prefetch", (a) => `${a}${a.includes("?") ? "&" : "?"}_rsc=g1${Math.random().toString(36).slice(2, 7)}`, { RSC: "1", "Next-Router-Prefetch": "1" }],
  ["rsc-path", (a) => { const [p, q] = a.split("?"); return `${p === "/" ? "/index" : p}.rsc${q ? `?${q}` : ""}`; }, {}],
];

/** One address read with a cookie. A redirect on this site is followed with the same headers, as a browser's router
 *  does (Next 16 answers a flight request whose _rsc does not match its headers with a 307 to the address with the
 *  right one; /data/methods redirects to its page), at most three times. */
async function read(base, address, headers, cookie) {
  const t0 = Date.now();
  let at = address, r;
  for (let hop = 0; hop < 4; hop += 1) {
    r = await fetch(`${base}${at}`, { redirect: "manual", headers: { ...headers, Cookie: cookie, "User-Agent": "erw-check-reviewer-payload" } });
    const to = r.headers.get("location");
    if (![301, 302, 303, 307, 308].includes(r.status) || !to || hop === 3) break;
    const next = new URL(to, `${base}${at}`);
    if (next.origin !== base) break;
    await r.arrayBuffer();
    at = `${next.pathname}${next.search}`;
  }
  const body = await r.text();
  return { status: r.status, body, ms: Date.now() - t0, type: r.headers.get("content-type") ?? "", final: at };
}

async function pool(items, n, f) {
  let i = 0;
  await Promise.all(Array.from({ length: n }, async () => { while (i < items.length) { const k = i++; await f(items[k], k); } }));
}

const IN_REVIEW = /data-in-review="1"|"data-in-review":"1"/;

async function main() {
  const args = process.argv.slice(2);
  const opt = (k) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : undefined; };
  const strict = args.includes("--strict");
  if (!existsSync(path.join(SITE, ".next", "BUILD_ID"))) { console.log("check-reviewer-payload: no build (site/.next/BUILD_ID): run npm run build first"); process.exit(2); }
  let todo = addresses();
  if (opt("--pages")) {
    const want = opt("--pages").split(",").map((s) => s.trim()).filter(Boolean);
    const bad = want.filter((w) => !reviewerMay(w));
    if (bad.length) { console.log(`check-reviewer-payload: not a reviewer's page: ${bad.join(", ")}`); process.exit(2); }
    todo = want;
  }
  const port = opt("--port") ? Number(opt("--port")) : await freePort();
  if (!Number.isInteger(port) || port <= 0) { console.log("check-reviewer-payload: --port needs a number"); process.exit(2); }
  if (port === 3862 || port === 3700) { console.log(`check-reviewer-payload: port ${port} belongs to a gate; name another`); process.exit(2); }
  if (await portBusy(port)) { console.log(`check-reviewer-payload: port ${port} is taken`); process.exit(2); }

  const token = randomBytes(32).toString("base64url");
  const reviewerDigest = digestOf("erw-reviewer:", token);
  const env = { ...process.env, REVIEWER_LINKS: "on", REVIEWER_TOKENS: `reviewer-1:${reviewerDigest}`, REVIEWER_OFF: "", PORT: String(port), NODE_ENV: "production" };
  const nextBin = path.join(SITE, "node_modules", "next", "dist", "bin", "next");
  const child = spawn(process.execPath, [nextBin, "start", "-p", String(port), "-H", "127.0.0.1"], { cwd: SITE, env, stdio: ["ignore", "pipe", "pipe"], detached: process.platform !== "win32" });
  let serverLog = "";
  child.stdout.on("data", (d) => { serverLog += d; });
  child.stderr.on("data", (d) => { serverLog += d; });
  const base = `http://127.0.0.1:${port}`;
  let code = 0;
  try {
    if (!(await waitReady(base))) { console.log(`check-reviewer-payload: ${base} did not answer\n${serverLog.slice(-2000)}`); code = 3; return; }
    // the door: /r/<token> sets the cookie (its digest) and goes to /start
    const door = await fetch(`${base}/r/${token}`, { redirect: "manual" });
    const set = door.headers.get("set-cookie") ?? "";
    const m = /erw_reviewer=([0-9a-f]{64})/.exec(set);
    const past = Date.now() > Date.parse(/export const EXPIRES = "([^"]+)"/.exec(readFileSync(path.join(SITE, "lib", "reviewer.ts"), "utf8"))[1]);
    if (!m) {
      if (past) { console.log("check-reviewer-payload: past EXPIRES (lib/reviewer.ts): the reviewer link opens nothing, so there is nothing a reviewer receives to scan"); return; }
      console.log(`check-reviewer-payload: FAILED: the door /r/<token> set no reviewer cookie (status ${door.status})`); code = 1; return;
    }
    if (m[1] !== reviewerDigest) { console.log("check-reviewer-payload: FAILED: the cookie the door set is not the token's digest"); code = 1; return; }
    const cookie = `erw_reviewer=${m[1]}`;
    console.log(`check-reviewer-payload: ${base}, ${todo.length} pages a reviewer may open, ${WAYS.length} ways each${strict ? ", strict" : ""}`);

    const report = [];
    const shownPages = [];
    let fails = 0, unread = 0, slow = 0, slowest = [0, ""];
    await pool(todo, 4, async (address) => {
      const lines = [];
      let shown = "", seenTotal = { battery: 0, held: 0 }, html = null;
      for (const [way, addr, headers] of WAYS) {
        let r;
        try { r = await read(base, addr(address), headers, cookie); } catch (e) { lines.push(`  ${way}: not read (${e.message})`); unread += 1; continue; }
        const isHtml = way === "html";
        const inReview = IN_REVIEW.test(r.body);
        if (isHtml) { html = r; shown = shownOfHtml(r.body); if (r.ms > slowest[0]) slowest = [r.ms, address]; if (r.ms > 3000) slow += 1; }
        if ((way === "html" || way === "rsc") && (r.status !== 200 || inReview)) {
          lines.push(`  ${way}: NOT READ (status ${r.status}${inReview ? ", the in-review page" : ""})`);
          unread += 1;
          continue;
        }
        if (r.status !== 200) { report.push({ address, way, status: r.status }); continue; }
        const j = judge(r.body, shown, isHtml);
        const strictHits = strict && isHtml ? Object.entries(j.seen).filter(([, n]) => n > 0) : [];
        report.push({ address, way, status: r.status, bytes: r.body.length, ms: r.ms, hidden: j.hidden, repo: j.repo, seen: j.seen });
        if (isHtml) seenTotal = j.seen;
        for (const [rule, xs] of [["hidden", j.hidden], ["repo", j.repo]]) {
          if (!xs.length) continue;
          fails += xs.length;
          lines.push(`  ${way} ${r.status}: ${xs.length} ${rule} (${[...new Set(xs.map((x) => `${x.rule}:${x.word}`))].slice(0, 6).join(", ")})`);
          const distinct = new Map();
          for (const x of xs) { const k = x.context.slice(40, 140); if (!distinct.has(k)) distinct.set(k, x); }
          for (const x of [...distinct.values()].slice(0, 4)) lines.push(`      [${x.where}] ...${x.context}...`);
        }
        if (strictHits.length) { fails += 1; lines.push(`  ${way}: --strict: the page shows ${strictHits.map(([k, n]) => `${n} ${k}`).join(", ")}`); }
      }
      const gridWords = GRID_NO_BATTERY(address) && html?.status === 200 ? bodyBatteryWords(html.body) : [];
      if (gridWords.length) { fails += 1; lines.push(`  html: the Grid tool shows ${gridWords.length} battery or storage words to a reviewer (session 13096): ${gridWords.slice(0, 3).map((w) => `...${w}...`).join(" ")}`); }
      if (seenTotal.battery || seenTotal.held) shownPages.push([address, seenTotal]);
      console.log(`${lines.length ? "FAIL" : "ok  "} ${address}  (html ${html?.status ?? "-"}, ${html ? (html.body.length / 1024).toFixed(0) : "-"} KB, ${html?.ms ?? "-"} ms; shown: battery ${seenTotal.battery}, held ${seenTotal.held})`);
      for (const l of lines) console.log(l);
    });

    // session 13060: the addresses a reviewer reaches by typing
    let typed = 0;
    for (const a of REFUSED) {
      const r = await read(base, a, {}, cookie);
      const refused = r.status === 404 || (r.status === 200 && IN_REVIEW.test(r.body));
      if (!refused) { fails += 1; console.log(`FAIL typed ${a}: a reviewer read it (status ${r.status}, ${r.body.length} bytes)`); } else typed += 1;
    }
    for (const a of NARROW) {
      const r = await read(base, a, {}, cookie);
      const m = STORAGE_WORD.exec(r.body) ?? (NARROW_HELD[a] ? NARROW_HELD[a].exec(r.body) : null);
      if (r.status !== 200 || IN_REVIEW.test(r.body) || m) { fails += 1; console.log(`FAIL typed ${a}: status ${r.status}${m ? `, carries "${r.body.slice(Math.max(0, m.index - 40), m.index + 40)}"` : ""}`); } else typed += 1;
    }
    for (const a of OPENED) {
      const r = await read(base, a, {}, cookie);
      if (r.status !== 200) { fails += 1; console.log(`FAIL typed ${a}: a file /research fetches for a reviewer answered ${r.status}`); } else typed += 1;
    }
    console.log(`typed addresses: ${typed} of ${REFUSED.length + NARROW.length + OPENED.length} as they should be (${REFUSED.length} refused, ${NARROW.length} narrow, ${OPENED.length} opened)`);

    // the controls: the internal view's payload carries what a reviewer's must not, so the rules can fire
    const internalToken = envValue("INTERNAL_COSTS_TOKEN");
    let controls = "skipped (no INTERNAL_COSTS_TOKEN in the environment or site/.env.local)";
    if (internalToken) {
      const ic = `erw_internal=${digestOf("erw-internal-view:", internalToken)}`;
      const miss = [];
      const g = await read(base, "/grid?grid=caiso&view=mix", {}, ic);
      if (g.status !== 200 || !wordsIn(tagless(plainText(g.body))).some((w) => w.rule === "battery")) miss.push(`/grid?grid=caiso&view=mix (battery, status ${g.status})`);
      const t = await read(base, "/terms", {}, ic);
      if (t.status !== 200 || !repoIn(t.body).length) miss.push(`/terms (repo, status ${t.status})`);
      // session 13060: the internal view still reads a gated file and a narrow file's whole form
      for (const a of ["/network/story_east_heat_2025.json", "/grid/story/east_heat_2025", "/grid/authority/erco"]) {
        const r = await read(base, a, {}, ic);
        if (r.status !== 200 || !STORAGE_WORD.test(r.body)) miss.push(`${a} (battery or storage, status ${r.status})`);
      }
      // session 13124: the price map's whole form, with the held grids' price points; session 13122: a file of each folder
      // closed whole still opens to the internal view
      const pm = await read(base, "/grid/prices-map", {}, ic);
      if (pm.status !== 200 || !NARROW_HELD["/grid/prices-map"].test(pm.body)) miss.push(`/grid/prices-map (held grids' points, status ${pm.status})`);
      for (const a of ["/problems/2026-11-21/know-your-grid-a3.csv", "/attention/stories/2026-11-02.json"]) {
        const r = await read(base, a, {}, ic);
        if (r.status !== 200) miss.push(`${a} (status ${r.status})`);
      }
      controls = miss.length ? `FAILED: the internal view's payload did not carry ${miss.join("; ")}: the scan may be blind` : "the internal view's payload carries the battery words and the repository link, so the rules fire";
      if (miss.length) code = 1;
    }
    console.log(`controls: ${controls}`);
    shownPages.sort((a, b) => a[0].localeCompare(b[0]));
    console.log(`pages that SHOW a battery word or a held grid's name (counted, not failed${strict ? "; --strict fails them" : ""}): ${shownPages.length}`);
    for (const [a, s] of shownPages.filter(([a]) => !a.startsWith("/data/methods/"))) console.log(`  shown | ${a} | battery ${s.battery} | held ${s.held}`);
    const notes = shownPages.filter(([a]) => a.startsWith("/data/methods/"));
    if (notes.length) console.log(`  shown | ${notes.length} method notes | battery ${notes.reduce((n, [, s]) => n + s.battery, 0)} | held ${notes.reduce((n, [, s]) => n + s.held, 0)}`);
    if (opt("--json")) writeFileSync(path.resolve(opt("--json")), JSON.stringify({ base, pages: todo.length, report }, null, 1));
    console.log(`failures ${fails}; not read ${unread}; html slower than 3 s ${slow} (slowest ${slowest[0]} ms, ${slowest[1]})`);
    if (fails || unread) code = 1;
    console.log(code === 0 ? "check-reviewer-payload: passed" : "check-reviewer-payload FAILED");
  } finally {
    stopTree(child);
    process.exitCode = code;
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) await main();
