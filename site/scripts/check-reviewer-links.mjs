// Energy Research Warehouse (ERW) site, chain 800, session 14100 (Samuel's rule of 6 December 2026: "every link and button
// on every reviewer page leads to a page a reviewer can open, never to the in-review page"): every link a reviewer's page
// carries in the HTML its server renders, judged.
//
//   node scripts/check-reviewer-links.mjs                       start the built site (next start) on a free port as a
//                                                               reviewer, read every page a reviewer may open, stop it
//   node scripts/check-reviewer-links.mjs --pages /start,/grid  only these pages
//   node scripts/check-reviewer-links.mjs --port 3871           on a named port (refused when taken)
//
// The server is started as check-reviewer-payload.mjs starts its own (the reviewer switch on and one test token made here
// at random, in that process's environment only; the token goes through the door /r/<token>). The pages are that
// script's addresses() (lib/reviewer.ts REVIEWER_PAGES and the static pages under them, the Grid tool's views, the
// Datacenters page's All grids, every open method note and Research card), less NEVER.
//
// In each page's HTML every <a href> and every <form action> is read. A link FAILS when:
//   - it is a page of this site that lib/reviewer.ts reviewerMay does not open (the reviewer would land on the in-review
//     page), or that answers the reviewer anything but 200 with the page (a 404, the in-review page);
//   - it is a file or an /api/ address of this site that answers the reviewer anything but 200;
//   - it is the public repository's address (github.com/<owner>/erw: session 13010's P8, no repository link for a
//     reviewer).
// A place on the same page (#...) and another site's address pass (they are listed with --external). Each internal
// target is asked for once, with the reviewer's cookie, as a fresh load of the address would be.
//
// Exit codes: 0 no fault; 1 a fault, or a listed page did not open; 2 bad input or no build; 3 the server did not answer.
// No network beyond 127.0.0.1, no model, no data written.
import { spawn, execFileSync } from "node:child_process";
import { createHash, randomBytes } from "node:crypto";
import { existsSync, readFileSync } from "node:fs";
import net from "node:net";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { addresses, reviewerMay } from "./check-reviewer-payload.mjs";

const SITE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const IN_REVIEW = /data-in-review="1"/;
export const REPO = /github\.com\/[A-Za-z0-9_.-]+\/erw(?![A-Za-z0-9_-])/i;

const ent = (s) => s.replace(/&quot;/g, '"').replace(/&#x27;|&#39;|&apos;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");

/** Every link of an HTML page: [{kind, href, text}] for each <a href> and <form action>. */
export function linksOfHtml(html) {
  const out = [];
  const body = html.replace(/<script\b[\s\S]*?<\/script>/gi, "");
  for (const m of body.matchAll(/<a\b([^>]*)>([\s\S]*?)<\/a>/gi)) {
    const h = /\shref="([^"]*)"/i.exec(m[1]);
    if (h) out.push({ kind: "a", href: ent(h[1]), text: ent(m[2].replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim().slice(0, 80) });
  }
  for (const m of body.matchAll(/<form\b([^>]*)>/gi)) {
    const a = /\saction="([^"]*)"/i.exec(m[1]);
    if (a) out.push({ kind: "form", href: ent(a[1]), text: "(form)" });
  }
  return out;
}

/** What a link is, read from the page at `page`: "same" (a place on the page), "external", "repo", "page" or "file"
 *  (a file or an /api/ address of this site), with the address resolved against the page. */
export function kindOf(href, page) {
  if (/^(mailto|tel):/i.test(href) || href.startsWith("#")) return { kind: "same", to: href };
  const u = new URL(href, `http://site.invalid${page}`);
  if (u.origin !== "http://site.invalid") return { kind: REPO.test(u.href) ? "repo" : "external", to: u.href };
  const to = `${u.pathname}${u.search}`;
  if (/^\/(api|_next)\//.test(u.pathname) || /\.[a-z0-9]+$/i.test(u.pathname)) return { kind: "file", to };
  return { kind: "page", to };
}

/** The fault in one link, or null. `answer(to)` is what the reviewer is answered there ("open", "in-review", a status). */
export function judgeLink(href, page, answer) {
  const k = kindOf(href, page);
  if (k.kind === "same" || k.kind === "external") return null;
  if (k.kind === "repo") return "the repository's address";
  if (k.kind === "page" && !reviewerMay(k.to)) return "not on the reviewer's list (lib/reviewer.ts reviewerMay)";
  const a = answer ? answer(k.to) : "open";
  return a === "open" ? null : `answers the reviewer ${a}`;
}

const freePort = () => new Promise((res, rej) => { const s = net.createServer(); s.once("error", rej); s.listen(0, "127.0.0.1", () => { const p = s.address().port; s.close(() => res(p)); }); });
const portBusy = (port) => new Promise((res) => { const s = net.createServer(); s.once("error", () => res(true)); s.listen(port, "127.0.0.1", () => s.close(() => res(false))); });
const digestOf = (prefix, token) => createHash("sha256").update(`${prefix}${token}`).digest("hex");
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
/** An address read with the reviewer's cookie, a redirect on this site followed (at most three times). */
async function read(base, address, cookie) {
  let at = address, r;
  for (let hop = 0; hop < 4; hop += 1) {
    r = await fetch(`${base}${at}`, { redirect: "manual", headers: { Cookie: cookie, "User-Agent": "erw-check-reviewer-links" } });
    const to = r.headers.get("location");
    if (![301, 302, 303, 307, 308].includes(r.status) || !to || hop === 3) break;
    const next = new URL(to, `${base}${at}`);
    if (next.origin !== base) break;
    await r.arrayBuffer();
    at = `${next.pathname}${next.search}`;
  }
  const body = await r.text();
  return { status: r.status, body };
}
async function pool(items, n, f) {
  let i = 0;
  await Promise.all(Array.from({ length: n }, async () => { while (i < items.length) { const k = i++; await f(items[k], k); } }));
}

async function main() {
  const args = process.argv.slice(2);
  const opt = (k) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : undefined; };
  if (!existsSync(path.join(SITE, ".next", "BUILD_ID"))) { console.log("check-reviewer-links: no build (site/.next/BUILD_ID): run npm run build first"); process.exit(2); }
  let todo = addresses();
  if (opt("--pages")) {
    const want = opt("--pages").split(",").map((s) => s.trim()).filter(Boolean);
    const bad = want.filter((w) => !reviewerMay(w));
    if (bad.length) { console.log(`check-reviewer-links: not a reviewer's page: ${bad.join(", ")}`); process.exit(2); }
    todo = want;
  }
  const port = opt("--port") ? Number(opt("--port")) : await freePort();
  if (!Number.isInteger(port) || port <= 0) { console.log("check-reviewer-links: --port needs a number"); process.exit(2); }
  if (port === 3862 || port === 3700) { console.log(`check-reviewer-links: port ${port} belongs to a gate; name another`); process.exit(2); }
  if (await portBusy(port)) { console.log(`check-reviewer-links: port ${port} is taken`); process.exit(2); }
  const token = randomBytes(32).toString("base64url");
  const env = { ...process.env, REVIEWER_LINKS: "on", REVIEWER_TOKENS: `reviewer-1:${digestOf("erw-reviewer:", token)}`, REVIEWER_OFF: "", PORT: String(port), NODE_ENV: "production" };
  const nextBin = path.join(SITE, "node_modules", "next", "dist", "bin", "next");
  const child = spawn(process.execPath, [nextBin, "start", "-p", String(port), "-H", "127.0.0.1"], { cwd: SITE, env, stdio: ["ignore", "pipe", "pipe"], detached: process.platform !== "win32" });
  let serverLog = "";
  child.stdout.on("data", (d) => { serverLog += d; });
  child.stderr.on("data", (d) => { serverLog += d; });
  const base = `http://127.0.0.1:${port}`;
  let code = 0;
  try {
    if (!(await waitReady(base))) { console.log(`check-reviewer-links: ${base} did not answer\n${serverLog.slice(-2000)}`); code = 3; return; }
    const door = await fetch(`${base}/r/${token}`, { redirect: "manual" });
    const m = /erw_reviewer=([0-9a-f]{64})/.exec(door.headers.get("set-cookie") ?? "");
    const past = Date.now() > Date.parse(/export const EXPIRES = "([^"]+)"/.exec(readFileSync(path.join(SITE, "lib", "reviewer.ts"), "utf8"))[1]);
    if (!m) {
      if (past) { console.log("check-reviewer-links: past EXPIRES (lib/reviewer.ts): the reviewer link opens nothing"); return; }
      console.log(`check-reviewer-links: FAILED: the door /r/<token> set no reviewer cookie (status ${door.status})`); code = 1; return;
    }
    const cookie = `erw_reviewer=${m[1]}`;
    console.log(`check-reviewer-links: ${base}, ${todo.length} pages a reviewer may open`);
    const pages = new Map();
    let unread = 0;
    await pool(todo, 4, async (address) => {
      const r = await read(base, address, cookie);
      if (r.status !== 200 || IN_REVIEW.test(r.body)) { unread += 1; console.log(`FAIL ${address}: NOT READ (status ${r.status}${IN_REVIEW.test(r.body) ? ", the in-review page" : ""})`); return; }
      pages.set(address, linksOfHtml(r.body));
    });
    // every internal target, asked for once
    const targets = new Map();
    for (const [page, links] of pages) for (const l of links) { const k = kindOf(l.href, page); if ((k.kind === "page" && reviewerMay(k.to)) || k.kind === "file") targets.set(k.to, null); }
    await pool([...targets.keys()], 6, async (to) => {
      try { const r = await read(base, to, cookie); targets.set(to, r.status === 200 ? (IN_REVIEW.test(r.body) ? "the in-review page" : "open") : `status ${r.status}`); } catch (e) { targets.set(to, `not read (${e.message})`); }
    });
    let faults = 0, links = 0;
    const external = new Map();
    for (const [page, ls] of [...pages].sort((a, b) => a[0].localeCompare(b[0]))) {
      for (const l of ls) {
        links += 1;
        const k = kindOf(l.href, page);
        if (k.kind === "external") external.set(k.to, (external.get(k.to) ?? 0) + 1);
        const f = judgeLink(l.href, page, (to) => targets.get(to) ?? "open");
        if (f) { faults += 1; console.log(`FAIL ${page}: ${l.kind} "${l.text}" -> ${l.href}: ${f}`); }
      }
    }
    if (args.includes("--external")) for (const [u, n] of [...external].sort()) console.log(`  external ${u} (${n})`);
    console.log(`links ${links} on ${pages.size} pages; internal targets ${targets.size}; external ${external.size}; faults ${faults}; not read ${unread}`);
    if (faults || unread) code = 1;
    console.log(code === 0 ? "check-reviewer-links: passed" : "check-reviewer-links FAILED");
  } finally {
    stopTree(child);
    process.exitCode = code;
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) await main();
