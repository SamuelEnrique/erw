// Chain 1017: what one design pass of /design/home looks like, measured and filmed, in one command and with nothing to install.
//
//   bash docs/state/c1017/tools/capture.sh NN [port]          (port 4317; the page is http://localhost:<port>/design/home)
//   node docs/state/c1017/tools/capture.mjs NN [port] [--again] [--url <address>] [--out <folder>] [--scroll-to <selector>]
//        [--hover <selector>] [--settle <ms>] [--reduce] [--no-cursor] [--no-film] [--no-mp4] [--keep] [--html <folder outside the repository>]
//
// Writes docs/state/c1017/pass-NN/: first-1440.png and page-1440.png (1440 x 900, scale 1), first-390.png and page-390.png
// (390 x 844 as a phone: scale 2, touch on), film.gif (ten seconds at 1440 x 900, drawn 720 px wide), film.mp4 when the
// browser can code H.264, and measure.json. Everything is made in a folder of the state folder first and copied to the
// pass folder only when the whole run is good, so a pass folder is whole or absent. A pass folder that already holds one
// of these files is left as it is unless --again is given.
//
// The page is in review. The view is opened without the door where that is possible, and through the door at most once:
//   1. the cookies kept from an earlier run (<state>/cookies.json; the state folder is C1017_STATE, or the system's
//      temporary folder + /c1017, and is refused when it lies inside the repository),
//   2. the cookie worked out here from INTERNAL_COSTS_TOKEN (site/.env.local), as chain 1001's see.mjs does: no request,
//   3. the door, /internal/unlock, by a POST (browser.mjs unlockPost). The site counts every try, 30 an hour for the
//      whole machine, so this tool goes there once a run and at most C1017_DOOR_MAX (2) times an hour by its own record.
// The token and the cookie's value are never printed and never written anywhere but the cookie file.
// --url <address> reads another address (a file:// page for a trial) and opens no view at all.
//
// The run stops with a message and a code other than 0, and writes nothing to the pass folder, when the address answers
// with the in-review page, with a status of 400 or more, with Next's error dialog open, or with no page root.
// Exit: 0 written, 1 the page is not the page, 2 a wrong call or a pass folder already filled, 3 the tool itself failed.
//
// The film: the page is loaded anew with the recording on; the first screen stands for six seconds while its own motion
// plays; an eased scroll of 2.2 s goes to the second screen ([data-home-cards], or --scroll-to, or one screen down);
// then a drawn pointer glides to a card ([data-home-card], or --hover, or the second card-sized link in view) and stays
// on it to the end. The pointer is a drawing laid over the page for the film only (a headless browser draws none); the
// stills and the counts are taken before it exists. Pictures come from the browser's own stream (Page.startScreencast)
// and are placed by their own times, so the film keeps its true speed when the machine is slow.
//
// The word count (measure.json, "rule") is of text a reader can see: text nodes under the root ([data-design="home"],
// or main), each word's own box, with display none, visibility hidden, opacity 0, closed folds, .sr-only, clip and
// boxes cut away by an ancestor's overflow left out. A word is in the first screen when the middle of its box is inside
// the viewport before any scroll. Words inside [data-home-head] and [data-home-foot] are given apart.
import fs from "node:fs";
import http from "node:http";
import os from "node:os";
import path from "node:path";
import { spawn, spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(here, "..", "..", "..", "..");
const { browserPath, env, sleep, unlockPost } = await import(pathToFileURL(path.join(ROOT, "site", "scripts", "browser.mjs")).href);

class Stop extends Error { constructor(message, code = 1) { super(message); this.code = code; } }

// ---- the call
const TAKES = new Set(["--url", "--page", "--out", "--scroll-to", "--hover", "--settle", "--html"]);
const flags = {}, plain = [];
for (let a = process.argv.slice(2), i = 0; i < a.length; i += 1) {
  if (TAKES.has(a[i])) { flags[a[i]] = a[i + 1]; i += 1; } else if (a[i].startsWith("--")) flags[a[i]] = true; else plain.push(a[i]);
}
const FILES = ["first-1440.png", "page-1440.png", "first-390.png", "page-390.png", "film.gif", "film.mp4", "measure.json"];
const VIEWS = [{ w: 1440, h: 900, dsf: 1, phone: false }, { w: 390, h: 844, dsf: 2, phone: true }];
const FILM = { w: 1440, h: 900, seconds: 10, fps: 24, gifFps: 12, first: 6.0, scroll: 2.2, rest: 0.45, glide: 0.5 };
const TALLEST = 16000;             // device pixels: past this a whole-page picture is drawn smaller, then cut
const GIF_BYTES = Number(process.env.C1017_GIF_BYTES ?? 4200000), GIF_WIDTH = 720;   // GitHub draws a GIF in the page; about 4 MB is the size asked for

// ---- the browser: as site/scripts/browser.mjs starts it, with its events in reach for the picture stream
let chrome = null;                 // the one browser of the run, so the clock at the foot can stop it
async function withChrome(run) {
  const exe = browserPath();
  if (!exe) throw new Stop("no Chrome or Edge was found on this machine (set BROWSER_PATH)", 3);
  const profile = fs.mkdtempSync(path.join(os.tmpdir(), "c1017-profile-"));
  const child = spawn(exe, ["--headless=new", "--remote-debugging-port=0", `--user-data-dir=${profile}`, "--window-size=1440,900", "--no-first-run", "--no-default-browser-check",
    "--disable-background-networking", "--disable-component-update", "--disable-sync", "--disable-extensions", "--hide-scrollbars", "--enable-unsafe-swiftshader", "about:blank"], { stdio: ["ignore", "ignore", "pipe"] });
  chrome = child;
  let bye = () => {};            // the browser is asked to close itself: a kill of its first process leaves the others alive
  try {
    const port = await new Promise((ok, no) => {
      let b = ""; const t = setTimeout(() => no(new Stop("the browser did not open its DevTools port in 30 s", 3)), 30000);
      child.stderr.on("data", (d) => { b += d; const m = /ws:\/\/[^:]+:(\d+)\//.exec(b); if (m) { clearTimeout(t); ok(m[1]); } });
      child.on("exit", (c) => { clearTimeout(t); no(new Stop(`the browser exited (${c})`, 3)); });
    });
    const tab = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: "PUT" })).json(), ws = new WebSocket(tab.webSocketDebuggerUrl);
    await new Promise((ok, no) => { ws.onopen = ok; ws.onerror = () => no(new Stop("the DevTools socket did not open", 3)); });
    let id = 0, loads = 0, mainFrame = null;
    const waiting = new Map(), errors = [], subs = new Set(), nav = { status: null };
    const say = (text) => { const t = String(text).replace(/\s+/g, " ").trim().slice(0, 300); if (t && !t.includes("ERR_BLOCKED_BY_CLIENT")) errors.push(t); };
    ws.onmessage = (m) => {
      const d = JSON.parse(m.data);
      if (d.id) { const w = waiting.get(d.id); waiting.delete(d.id); if (!w) return; if (d.error) w.no(new Error(d.error.message)); else w.ok(d.result); return; }
      const p = d.params ?? {};
      if (d.method === "Page.loadEventFired") loads += 1;
      else if (d.method === "Network.responseReceived" && p.type === "Document" && p.frameId === mainFrame) nav.status = p.response.status;
      else if (d.method === "Runtime.exceptionThrown") say(p.exceptionDetails?.exception?.description ?? p.exceptionDetails?.text ?? "an exception");
      else if (d.method === "Runtime.consoleAPICalled" && p.type === "error") say(p.args.map((x) => x.value ?? x.description ?? x.type).join(" "));
      else if (d.method === "Log.entryAdded" && p.entry.level === "error") say(`${p.entry.text}${p.entry.url ? ` (${p.entry.url.split("?")[0]})` : ""}`);
      for (const f of subs) f(d.method, p);
    };
    const send = (method, params = {}) => new Promise((ok, no) => { id += 1; waiting.set(id, { ok, no }); ws.send(JSON.stringify({ id, method, params })); });
    bye = () => { send("Browser.close").catch(() => {}); };
    const evaluate = async (expression) => {
      const x = await send("Runtime.evaluate", { expression, returnByValue: true, awaitPromise: true });
      if (x.exceptionDetails) throw new Error(`in the page: ${x.exceptionDetails.exception?.description ?? x.exceptionDetails.text}`);
      return x.result.value;
    };
    const call = (fn, ...args) => evaluate(`(${fn.toString()})(${args.map((a) => JSON.stringify(a ?? null)).join(", ")})`);
    // a local server may be building the page when it is first asked for: three minutes for the load
    const go = async (url, ms = 180000) => {
      const n = loads; nav.status = null;
      const r = await send("Page.navigate", { url });
      if (r.errorText) throw new Stop(`nothing answers at ${url} (${r.errorText}); is the local server running on that port?`, 1);
      for (const t0 = Date.now(); loads === n && Date.now() - t0 < ms;) await sleep(100);
      if (loads === n) throw new Stop(`${url} did not finish loading in ${ms / 1000} s`, 1);
    };
    await send("Page.enable"); await send("Network.enable"); await send("Runtime.enable"); await send("Log.enable");
    mainFrame = (await send("Page.getFrameTree")).frameTree.frame.id;
    return await run({ send, evaluate, call, go, errors, subs, nav });
  } finally {
    const gone = new Promise((ok) => child.once("exit", ok));
    bye(); await Promise.race([gone, sleep(8000)]);
    try { child.kill(); } catch { /* already gone */ }
    child.stderr.destroy(); child.unref();
    try { await fs.promises.rm(profile, { recursive: true, force: true, maxRetries: 20, retryDelay: 400 }); } catch (e) { console.log(`left behind, still held by the browser: ${profile} (${e.code})`); }
  }
}

// ---- in the page (each is sent as its own text: nothing outside its body is in reach)
function verdictInPage() {
  const portal = document.querySelector("nextjs-portal"), dialog = portal && portal.shadowRoot && portal.shadowRoot.querySelector("[data-nextjs-dialog]");
  return { review: !!document.querySelector("[data-in-review]"), home: !!document.querySelector('[data-design="home"]'), main: !!document.querySelector("main"),
    overlay: dialog ? String(dialog.textContent).replace(/\s+/g, " ").trim().slice(0, 200) : null, title: document.title, path: location.pathname };
}

async function settleInPage(least, most) {
  await document.fonts.ready;
  const pause = (ms) => new Promise((r) => setTimeout(r, ms)), t0 = performance.now();
  await pause(least);
  const moving = () => document.getAnimations().some((a) => a.playState === "running" && a.effect && Number.isFinite(a.effect.getComputedTiming().endTime));
  while (moving() && performance.now() - t0 < most) await pause(150);
  for (const e of document.querySelectorAll("nextjs-portal")) e.style.setProperty("display", "none", "important");   // the local server's own badge
  return { waited: Math.round(performance.now() - t0), still: !moving() };
}

function measureInPage(vw, vh) {   // the viewport as it was asked for: a phone draws a page that is too wide smaller, and innerWidth grows with it
  const root = document.querySelector('[data-design="home"]') || document.querySelector("main") || document.body;
  const rootName = root.matches('[data-design="home"]') ? '[data-design="home"]' : root.tagName.toLowerCase();
  const de = document.documentElement;
  const WORD = /[\p{L}\p{N}]/u, info = new Map();
  const cut = (a, b) => (!a ? b : !b ? a : { l: Math.max(a.l, b.l), r: Math.min(a.r, b.r), t: Math.max(a.t, b.t), b: Math.min(a.b, b.b) });
  // for an element: why a reader cannot see what is in it (or null), and the box its content is cut to (or null)
  const of = (el) => {
    if (!el || el === de || el === document.body) return { why: null, box: null };
    if (info.has(el)) return info.get(el);
    const up = of(el.parentElement), cs = getComputedStyle(el);
    let why = up.why, box = up.box;
    if (cs.position === "fixed") box = null;
    else if (cs.position === "absolute") box = el.offsetParent ? of(el.offsetParent).box : null;
    if (!why) {
      if (!el.checkVisibility()) why = "display";
      else if (!el.checkVisibility({ visibilityProperty: true, checkVisibilityCSS: true })) why = "visibility";
      else if (!el.checkVisibility({ opacityProperty: true, checkOpacity: true })) why = "opacity";
      else if (el.classList.contains("sr-only")) why = "sr-only";
      else if ((cs.position === "absolute" || cs.position === "fixed") && /^rect\(0px,? 0px,? 0px,? 0px\)$/.test(cs.clip)) why = "clip";
      else if (/inset\((50|100)%/.test(cs.clipPath)) why = "clip";
    }
    if (cs.overflowX !== "visible" || cs.overflowY !== "visible") {
      const r = el.getBoundingClientRect();
      box = cut(box, { l: cs.overflowX !== "visible" ? r.left : -1e9, r: cs.overflowX !== "visible" ? r.right : 1e9, t: cs.overflowY !== "visible" ? r.top : -1e9, b: cs.overflowY !== "visible" ? r.bottom : 1e9 });
    }
    const v = { why, box }; info.set(el, v); return v;
  };
  const blank = () => ({ root: 0, head: 0, foot: 0 }), page = blank(), first = blank(), not = {};
  const range = document.createRange(), walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walk.nextNode()) {
    const node = walk.currentNode, el = node.parentElement;
    if (!el || !/\S/.test(node.data) || el.closest("script, style, noscript, template, title, desc, metadata, nextjs-portal, [data-c1017-cursor]")) continue;
    const inRoot = root.contains(el), inHead = !!el.closest("[data-home-head]"), inFoot = !!el.closest("[data-home-foot]");
    if (!inRoot && !inHead && !inFoot) continue;
    const add = (o) => { if (inRoot) o.root += 1; if (inHead) o.head += 1; if (inFoot) o.foot += 1; };
    const v = of(el);
    for (const m of node.data.matchAll(/\S+/g)) {
      if (!WORD.test(m[0])) continue;
      let why = v.why;
      if (!why) {
        range.setStart(node, m.index); range.setEnd(node, m.index + m[0].length);
        const r = range.getClientRects()[0];
        if (!r) why = "no box";
        else {
          const b = cut(v.box, { l: r.left, r: r.right, t: r.top, b: r.bottom });
          if (b.r - b.l <= 1 || b.b - b.t <= 1) why = "cut away";
          else if (b.r + window.scrollX <= 0 || b.b + window.scrollY <= 0) why = "off the page";
          else { add(page); const y = (b.t + b.b) / 2; if (y >= 0 && y < vh && b.r > 0 && b.l < vw) add(first); }
        }
      }
      if (why && inRoot) not[why] = (not[why] ?? 0) + 1;
    }
  }
  const headIn = document.querySelector("[data-home-head]"), footIn = document.querySelector("[data-home-foot]");
  const between = (o) => o.root - (headIn && root.contains(headIn) ? o.head : 0) - (footIn && root.contains(footIn) ? o.foot : 0);
  const wide = de.scrollWidth > de.clientWidth ? [...document.body.querySelectorAll("*")].filter((e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.right > de.clientWidth + 1 && !of(e.parentElement).why; })
    .slice(0, 6).map((e) => `${e.tagName.toLowerCase()}${e.id ? `#${e.id}` : ""}${typeof e.className === "string" && e.className ? `.${e.className.trim().split(/\s+/).slice(0, 2).join(".")}` : ""} right ${Math.round(e.getBoundingClientRect().right)}`) : [];
  return { root: rootName, head_found: !!headIn, foot_found: !!footIn, scrollY: Math.round(window.scrollY), inner: [window.innerWidth, window.innerHeight], scrollWidth: de.scrollWidth, clientWidth: de.clientWidth,
    sideways: de.scrollWidth > de.clientWidth, wider_than_the_page: wide, scrollHeight: de.scrollHeight,
    page: { ...page, between: between(page) }, first: { ...first, between: between(first) }, not_counted: not };
}

async function walkDownInPage() {
  const pause = (ms) => new Promise((r) => setTimeout(r, ms)), step = Math.round(innerHeight * 0.8);
  for (let y = 0, n = 0; y < document.documentElement.scrollHeight && n < 80; y += step, n += 1) { window.scrollTo({ top: y, behavior: "instant" }); await pause(110); }
  window.scrollTo({ top: 0, behavior: "instant" }); await pause(600);
  return document.documentElement.scrollHeight;
}

function scrollTargetInPage(asked) {
  const most = Math.max(0, document.documentElement.scrollHeight - innerHeight);
  let el = null, how = "one screen down";
  for (const s of [asked, "[data-home-cards]", "[data-home-second]"]) { if (s && (el = document.querySelector(s))) { how = s; break; } }
  const head = document.querySelector("[data-home-head]"), pinned = head && ["fixed", "sticky"].includes(getComputedStyle(head).position) ? head.getBoundingClientRect().height : 0;
  const y = el ? el.getBoundingClientRect().top + scrollY - pinned : innerHeight;
  return { y: Math.max(0, Math.min(most, Math.round(y))), how, most };
}

function scrollInPage(to, ms) {
  return new Promise((done) => {
    const from = scrollY, t0 = performance.now(), ease = (t) => (t < 0.5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2);
    const step = (now) => { const k = Math.min(1, Math.max(0, (now - t0) / ms)); window.scrollTo({ top: from + (to - from) * ease(k), behavior: "instant" }); if (k < 1) requestAnimationFrame(step); else done(Math.round(scrollY)); };
    requestAnimationFrame(step);
  });
}

function cardInPage(asked) {
  const box = (e) => e.getBoundingClientRect(), seen = (e) => e.checkVisibility({ visibilityProperty: true, opacityProperty: true });
  const whole = (e) => { const r = box(e); return r.top >= 0 && r.bottom <= innerHeight && r.left >= 0 && r.right <= innerWidth; };
  const mid = (e) => { const r = box(e), x = r.left + r.width / 2, y = r.top + r.height / 2; return x > 0 && x < innerWidth && y > 0 && y < innerHeight; };
  const sized = (e) => box(e).width >= 160 && box(e).height >= 100, out = (e) => !e.closest("[data-home-head], [data-home-foot]");
  const pools = [
    [asked, asked ? [...document.querySelectorAll(asked)] : []],
    ["[data-home-card]", [...document.querySelectorAll("[data-home-card]")]],
    ["a card-sized link or article in [data-home-cards]", [...document.querySelectorAll("[data-home-cards] a, [data-home-cards] article, [data-home-cards] li")].filter(sized)],
    ["a card-sized link or article in view", [...document.querySelectorAll('[data-design="home"] a, [data-design="home"] article, main a, main article')].filter((e) => sized(e) && out(e))],
  ];
  for (const fits of [whole, mid]) for (const [how, pool] of pools) {
    const c = pool.filter((e) => seen(e) && fits(e));
    if (!c.length) continue;
    const e = c[Math.min(1, c.length - 1)], r = box(e);     // the second when there are two: the first sits at the edge
    return { x: Math.round(r.left + r.width / 2), y: Math.round(r.top + r.height / 2), how, of: c.length, what: `${e.tagName.toLowerCase()}: ${String(e.textContent).replace(/\s+/g, " ").trim().slice(0, 60)}` };
  }
  return null;
}

function pointerInPage(x, y) {
  let c = document.querySelector("[data-c1017-cursor]");
  if (!c) {
    const NS = "http://www.w3.org/2000/svg";
    c = document.createElementNS(NS, "svg"); c.setAttribute("data-c1017-cursor", "1"); c.setAttribute("aria-hidden", "true"); c.setAttribute("width", "22"); c.setAttribute("height", "22"); c.setAttribute("viewBox", "0 0 22 22");
    const p = document.createElementNS(NS, "path"); p.setAttribute("d", "M3 2 L3 17 L7 13.4 L9.8 19.6 L12.4 18.4 L9.6 12.4 L15 12.2 Z"); p.setAttribute("fill", "#111"); p.setAttribute("stroke", "#fff"); p.setAttribute("stroke-width", "1.3"); p.setAttribute("stroke-linejoin", "round");
    c.appendChild(p);
    for (const [k, v] of [["position", "fixed"], ["left", "0"], ["top", "0"], ["z-index", "2147483647"], ["pointer-events", "none"]]) c.style.setProperty(k, v);
    document.body.appendChild(c);
  }
  c.style.setProperty("transform", `translate(${x - 3}px, ${y - 2}px)`);
  return true;
}

// ---- the view: kept cookies, then the cookie worked out here, then the door once
const insideRepo = (p) => { const rel = path.relative(ROOT, path.resolve(p)); return rel === "" || (!rel.startsWith("..") && !path.isAbsolute(rel)); };
const readJson = (f, d) => { try { return JSON.parse(fs.readFileSync(f, "utf-8")); } catch { return d; } };

async function door(origin, token, state) {
  const file = path.join(state, "door.json"), most = Number(process.env.C1017_DOOR_MAX ?? 2);
  const recent = readJson(file, []).filter((t) => Date.now() - t < 3600e3);
  if (recent.length >= most) { console.log(`the door: tried ${recent.length} times in the last hour by this tool, not tried again (the site counts 30 an hour for the whole machine)`); return null; }
  fs.writeFileSync(file, JSON.stringify([...recent, Date.now()]));
  const res = await unlockPost(origin, token);
  const jar = res.headers.getSetCookie().map((s) => s.split(";")[0]).map((s) => ({ name: s.slice(0, s.indexOf("=")), value: s.slice(s.indexOf("=") + 1) })).filter((c) => c.name === "erw_internal" || c.name === "erw_view");
  if (!jar.some((c) => c.name === "erw_internal")) { console.log(`the door answered ${res.status} and gave no cookie: a token the server does not hold, or the hour's tries are used up`); return null; }
  return jar;
}

async function openView(h, url, state) {
  const origin = new URL(url).origin, token = env("INTERNAL_COSTS_TOKEN"), keptFile = path.join(state, "cookies.json"), kept = readJson(keptFile, null);
  const worked = () => [{ name: "erw_internal", value: createHash("sha256").update(`erw-internal-view:${token}`).digest("hex") }, { name: "erw_view", value: "internal" }];
  const ways = [["the kept cookies", async () => kept?.cookies ?? null], ["the cookie worked out from the token", async () => (token ? worked() : null)], ["the door", async () => (token ? door(origin, token, state) : null)]];
  const tried = new Set();
  for (const [how, get] of ways) {
    const jar = await get(), value = jar?.find((c) => c.name === "erw_internal")?.value;
    if (!value || tried.has(value)) continue;
    tried.add(value);
    for (const c of jar) await h.send("Network.setCookie", { name: c.name, value: c.value, url: origin, httpOnly: c.name === "erw_internal" });
    await h.go(url);
    const v = await h.call(verdictInPage);
    if (v.review) { console.log(`${how}: the in-review page still`); continue; }
    if (how !== "the kept cookies") fs.writeFileSync(keptFile, JSON.stringify({ saved: new Date().toISOString(), by: how, cookies: jar.map((c) => ({ name: c.name, value: c.value })) }));
    return how;
  }
  throw new Stop(`${url} answers with the in-review page${token ? "" : " (INTERNAL_COSTS_TOKEN was not found in site/.env.local)"}: the view did not open, nothing is written`, 1);
}

async function proven(h, url, real) {
  const v = await h.call(verdictInPage), web = /^https?:/.test(url);
  if (v.review) throw new Stop(`${url} answers with the in-review page: nothing is written`, 1);
  if (web && h.nav.status !== null && h.nav.status >= 400) throw new Stop(`${url} answered ${h.nav.status} ("${v.title}"): nothing is written`, 1);
  // One dialog is the local server's own and no fault of the page: the site's content policy (next.config.ts) allows no eval, and React's
  // development build asks for one. The built site never asks. It is said on the run's output and the run goes on; any other dialog stops it.
  if (v.overlay && /eval\(\) is not supported in this environment/.test(v.overlay)) console.log("dev only: React's development build asked for eval, which the site's content policy refuses; the built site does not ask");
  else if (v.overlay) throw new Stop(`Next's error dialog is open on ${url}: ${v.overlay}`, 1);
  if (real && !v.home && !v.main) throw new Stop(`${url} has neither [data-design="home"] nor main ("${v.title}"): nothing is written`, 1);
  return v;
}

const tally = (list) => { const m = new Map(); for (const t of list) m.set(t, (m.get(t) ?? 0) + 1); return [...m].slice(0, 20).map(([text, count]) => ({ text, count })); };

// ---- the stills and the counts of one width
function markupInPage() { return document.documentElement.outerHTML; }
async function still(h, v, url, real, stage, settleMs) {
  h.errors.length = 0;
  await h.send("Emulation.setDeviceMetricsOverride", { width: v.w, height: v.h, deviceScaleFactor: v.dsf, mobile: v.phone });
  await h.send("Emulation.setTouchEmulationEnabled", v.phone ? { enabled: true, maxTouchPoints: 5 } : { enabled: false });
  await h.go("about:blank"); await h.go(url);
  await proven(h, url, real);
  const rest = await h.call(settleInPage, settleMs, 8000);
  const before = await h.call(measureInPage, v.w, v.h);
  const shot = async (name, clip, beyond) => fs.writeFileSync(path.join(stage, name), Buffer.from((await h.send("Page.captureScreenshot", { format: "png", captureBeyondViewport: beyond, clip })).data, "base64"));
  await shot(`first-${v.w}.png`, { x: 0, y: 0, width: v.w, height: v.h, scale: 1 }, false);
  const tall = await h.call(walkDownInPage);
  const after = await h.call(measureInPage, v.w, v.h);
  await proven(h, url, real);
  // --html <folder>: the page's markup as the browser holds it, for an accessibility audit; never inside the repository
  if (flags["--html"]) { const to = path.resolve(flags["--html"]); if (insideRepo(to)) throw new Stop(`--html ${to} lies inside the repository`, 2); fs.mkdirSync(to, { recursive: true }); fs.writeFileSync(path.join(to, `page-${v.w}.html`), `<!doctype html>\n${await h.call(markupInPage)}`); }
  // one tall picture: drawn at half size when its height in device pixels is past what the browser draws well, then cut
  const scale = tall * v.dsf > TALLEST ? 0.5 : 1, height = Math.min(tall, Math.floor(TALLEST / (v.dsf * scale)));
  // the tall picture shows the whole page at once, which no reader ever sees: a piece the scroll draws (animation-timeline: view())
  // would stand undrawn in it, so for this one picture each such piece is shown as it stands once it has come into view
  await h.evaluate(`{ const s = document.createElement("style"); s.textContent = "[data-design] *, [data-design] *::before, [data-design] *::after { animation-timeline: auto !important; }"; document.head.append(s); }`);
  await h.call(settleInPage, 300, 1500);
  await shot(`page-${v.w}.png`, { x: 0, y: 0, width: v.w, height, scale }, true);
  return { viewport: [v.w, v.h], device_scale: v.dsf, touch: v.phone, root: after.root, head_found: after.head_found, foot_found: after.foot_found,
    words: { page: after.page, first_screen: before.first, page_before_any_scroll: before.page.root, not_counted: after.not_counted },
    scrollWidth: after.scrollWidth, clientWidth: after.clientWidth, sideways_scroll: after.sideways, wider_than_the_page: after.wider_than_the_page,
    scrollHeight: tall, screens: Math.round((tall / v.h) * 100) / 100, settled: rest,
    page_picture: { height_css: height, scale: v.dsf * scale, cut: height < tall }, console_errors: tally(h.errors) };
}

// ---- the film's pictures
async function film(h, url, real, dir) {
  const F = FILM, shots = [], N = F.seconds * F.fps;
  let committed = false, t0 = null, t0Here = null, n = 0;
  h.errors.length = 0;
  await h.send("Emulation.setDeviceMetricsOverride", { width: F.w, height: F.h, deviceScaleFactor: 1, mobile: false });
  await h.send("Emulation.setTouchEmulationEnabled", { enabled: false });
  await h.go("about:blank");
  const keep = (data, ts) => { n += 1; fs.writeFileSync(path.join(dir, `s${n}.jpg`), Buffer.from(data, "base64")); shots.push({ n, ts }); };
  const on = (method, p) => {
    if (method === "Page.frameNavigated" && !p.frame.parentId && p.frame.url !== "about:blank") committed = true;
    if (method !== "Page.screencastFrame") return;
    h.send("Page.screencastFrameAck", { sessionId: p.sessionId }).catch(() => {});
    if (!committed) return;
    if (t0 === null) { t0 = p.metadata.timestamp; t0Here = Date.now(); }
    keep(p.data, p.metadata.timestamp);
  };
  h.subs.add(on);
  const cast = { format: "jpeg", quality: 88, maxWidth: F.w, maxHeight: F.h, everyNthFrame: 2 };
  const until = async (s) => { const ms = t0Here + s * 1000 - Date.now(); if (ms > 0) await sleep(ms); };
  const outright = async () => { const r = await h.send("Page.captureScreenshot", { format: "jpeg", quality: 88 }); keep(r.data, t0 + (Date.now() - t0Here) / 1000); };
  const note = { scroll: null, hover: null };
  try {
    await h.send("Page.startScreencast", cast);
    await h.go(url);
    if (t0 === null) { await h.send("Page.startScreencast", cast).catch(() => {}); for (let i = 0; i < 100 && t0 === null; i += 1) await sleep(50); }   // a stream that did not follow the page to its new process
    if (t0 === null) throw new Stop("the browser gave no picture of the page in 5 s after its load: no film", 3);
    note.loaded_s_after_first_picture = Math.round((Date.now() - t0Here) / 10) / 100;
    await h.evaluate(`for (const e of document.querySelectorAll("nextjs-portal")) e.style.setProperty("display", "none", "important")`);
    await until(F.first - 0.12); await outright();          // the stream can leave out the last change before a page comes to rest
    await until(F.first);
    const to = await h.call(scrollTargetInPage, flags["--scroll-to"]);
    note.scroll = { to: to.y, by: to.how, page_scrolls: to.most > 0 };
    if (to.y > 0) await h.call(scrollInPage, to.y, F.scroll * 1000);
    await until(F.first + F.scroll + F.rest);
    const card = await h.call(cardInPage, flags["--hover"]);
    note.hover = card ? { at: [card.x, card.y], by: card.how, candidates: card.of, what: card.what } : null;
    if (card) {
      const fx = Math.min(F.w - 40, card.x + 260), fy = Math.min(F.h - 40, card.y + 190), steps = 10;
      for (let i = 0; i <= steps; i += 1) {
        const k = 1 - (1 - i / steps) ** 3, x = Math.round(fx + (card.x - fx) * k), y = Math.round(fy + (card.y - fy) * k);
        if (!flags["--no-cursor"]) await h.call(pointerInPage, x, y);
        await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y });
        await sleep((F.glide * 1000) / steps);
      }
    }
    await until(F.seconds); await outright();
    await sleep(120);
  } finally { h.subs.delete(on); await h.send("Page.stopScreencast").catch(() => {}); }
  await proven(h, url, real);
  // picture k of the film is the last one the browser drew by its moment
  shots.sort((a, b) => a.ts - b.ts);
  const picked = []; let j = 0;
  for (let k = 0; k < N; k += 1) { const at = t0 + k / F.fps; while (j + 1 < shots.length && shots[j + 1].ts <= at) j += 1; picked.push(path.join(dir, `s${shots[j].n}.jpg`)); }
  const used = new Set(picked).size, last = fs.statSync(picked[N - 1]).size;
  return { picked, note: { ...note, seconds: F.seconds, pictures_from_the_browser: shots.length, different_pictures_used: used, last_picture_bytes: last, console_errors: tally(h.errors) } };
}

// ---- the MP4: coded as H.264 by the browser itself (WebCodecs), boxed by the short writer of chain 985's record10.mjs
const CODER = `<!doctype html><title>coder</title><script>
window.code = async (n, w, h, fps) => {
  if (typeof VideoEncoder === 'undefined') throw new Error('this browser has no VideoEncoder');
  const config = { codec: 'avc1.640028', width: w, height: h, bitrate: 3000000, framerate: fps, avc: { format: 'avc' }, latencyMode: 'quality' };
  const can = await VideoEncoder.isConfigSupported(config);
  if (!can.supported) throw new Error('this browser does not code H.264 at ' + w + ' x ' + h);
  const parts = [], sizes = [], keys = []; let avcc = null, bad = null;
  const enc = new VideoEncoder({ error: (e) => { bad = String(e); }, output: (c, m) => { if (m && m.decoderConfig && m.decoderConfig.description) avcc = new Uint8Array(m.decoderConfig.description).slice(); const b = new Uint8Array(c.byteLength); c.copyTo(b); parts.push(b); sizes.push(b.length); keys.push(c.type === 'key'); } });
  enc.configure(config);
  const cv = new OffscreenCanvas(w, h), g = cv.getContext('2d');
  for (let i = 0; i < n; i += 1) {
    const bmp = await createImageBitmap(await (await fetch('/f/' + i)).blob());
    g.drawImage(bmp, 0, 0, w, h); const f = new VideoFrame(cv, { timestamp: Math.round(i * 1e6 / fps), duration: Math.round(1e6 / fps) });
    enc.encode(f, { keyFrame: i % 48 === 0 }); f.close(); bmp.close();
    while (enc.encodeQueueSize > 4) await new Promise((r) => setTimeout(r, 5));
    if (bad) throw new Error(bad);
  }
  await enc.flush(); enc.close();
  if (bad) throw new Error(bad);
  if (!avcc) throw new Error('the coder gave no description of its stream');
  await fetch('/meta', { method: 'POST', body: JSON.stringify({ sizes, keys, avcc: [...avcc] }) });
  await fetch('/data', { method: 'POST', body: new Blob(parts) });
  return parts.length;
};</script>`;
const u32 = (...v) => { const b = Buffer.alloc(4 * v.length); v.forEach((x, i) => b.writeUInt32BE(x >>> 0, 4 * i)); return b; };
const u16 = (...v) => { const b = Buffer.alloc(2 * v.length); v.forEach((x, i) => b.writeUInt16BE(x, 2 * i)); return b; };
const box = (t, ...c) => { const body = Buffer.concat(c.map((x) => (typeof x === "string" ? Buffer.from(x, "latin1") : Buffer.from(x)))); return Buffer.concat([u32(body.length + 8), Buffer.from(t, "latin1"), body]); };
const MATRIX = u32(0x10000, 0, 0, 0, 0x10000, 0, 0, 0, 0x40000000);
function mp4(data, { sizes, keys, avcc }, W, H, fps) {
  const n = sizes.length, scale = fps * 512, dur = n * 512, ftyp = box("ftyp", "isom", u32(512), "isomiso2avc1mp41");
  const moov = (offset) => box("moov",
    box("mvhd", u32(0, 0, 0, scale, dur, 0x10000), u16(0x100, 0), u32(0, 0), MATRIX, u32(0, 0, 0, 0, 0, 0, 2)),
    box("trak", box("tkhd", u32(3, 0, 0, 1, 0, dur, 0, 0), u16(0, 0, 0, 0), MATRIX, u32(W * 65536, H * 65536)),
      box("mdia", box("mdhd", u32(0, 0, 0, scale, dur), u16(0x55c4, 0)), box("hdlr", u32(0, 0), "vide", u32(0, 0, 0), "video\0"),
        box("minf", box("vmhd", u32(1), u16(0, 0, 0, 0)), box("dinf", box("dref", u32(0, 1), box("url ", u32(1)))),
          box("stbl",
            box("stsd", u32(0, 1), box("avc1", u32(0), u16(0, 1, 0, 0), u32(0, 0, 0), u16(W, H), u32(0x480000, 0x480000, 0), u16(1), Buffer.alloc(32), u16(24, 0xffff), box("avcC", avcc), box("colr", "nclx", u16(1, 13, 1), Buffer.from([0])))),
            box("stts", u32(0, 1, n, 512)), box("stss", u32(0, keys.filter(Boolean).length, ...keys.flatMap((k, i) => (k ? [i + 1] : [])))),
            box("stsc", u32(0, 1, 1, n, 1)), box("stsz", u32(0, 0, n, ...sizes)), box("stco", u32(0, 1, offset)))))));
  const at = ftyp.length + moov(0).length + 8;
  return Buffer.concat([ftyp, moov(at), u32(data.length + 8), Buffer.from("mdat"), data]);
}
async function codeMp4(h, picked, to) {
  let meta = null, data = null;
  const srv = http.createServer((q, r) => {
    if (q.method === "POST") { const c = []; q.on("data", (d) => c.push(d)); q.on("end", () => { const b = Buffer.concat(c); if (q.url === "/meta") meta = JSON.parse(b.toString()); else data = b; r.end("ok"); }); return; }
    const m = /^\/f\/(\d+)$/.exec(q.url);
    if (m && picked[Number(m[1])]) { r.writeHead(200, { "Content-Type": "image/jpeg" }); r.end(fs.readFileSync(picked[Number(m[1])])); return; }
    r.writeHead(200, { "Content-Type": "text/html" }); r.end(CODER);
  });
  await new Promise((r) => srv.listen(0, "127.0.0.1", r));
  try {
    await h.go(`http://127.0.0.1:${srv.address().port}/`);
    const n = await h.evaluate(`window.code(${picked.length}, ${FILM.w}, ${FILM.h}, ${FILM.fps})`);
    if (!meta || !data || n !== picked.length) throw new Error(`the coder gave ${n} of ${picked.length} frames`);
    fs.writeFileSync(to, mp4(data, meta, FILM.w, FILM.h, FILM.fps));
    return { width: FILM.w, height: FILM.h, fps: FILM.fps, frames: n, bytes: fs.statSync(to).size, by: "the browser's own H.264 coder (WebCodecs)" };
  } finally { srv.close(); srv.closeAllConnections(); }
}

// ---- Pillow, from a Python this machine already has
function pythons() {
  const rel = process.platform === "win32" ? [".venv", "Scripts", "python.exe"] : [".venv", "bin", "python"], list = [];
  if (process.env.C1017_PYTHON) list.push(process.env.C1017_PYTHON);
  list.push(path.join(ROOT, ...rel));
  try { const m = /^gitdir:\s*(.+?)[\\/]\.git[\\/]worktrees[\\/]/m.exec(fs.readFileSync(path.join(ROOT, ".git"), "utf-8")); if (m) list.push(path.join(m[1], ...rel)); } catch { /* the main checkout: .git is a folder */ }
  list.push(process.platform === "win32" ? "python" : "python3");
  return list.filter((p, i, a) => a.indexOf(p) === i && (!path.isAbsolute(p) || fs.existsSync(p)));
}
function pillow(args) {
  const said = [];
  for (const exe of pythons()) {
    const r = spawnSync(exe, ["-B", path.join(here, "encode.py"), ...args], { encoding: "utf-8", env: { ...process.env, OPENBLAS_NUM_THREADS: "1" } });
    if (r.status === 0) return { exe, out: JSON.parse(r.stdout.trim().split(/\r?\n/).pop()) };
    said.push(`${exe}: exit ${r.status ?? r.error?.code} ${String(r.stdout ?? "").trim().slice(-200)} ${String(r.stderr ?? "").trim().slice(-400)}`);
  }
  throw new Stop(`Pillow did not do its work: ${said.join(" | ") || "no Python was found"}`, 3);
}

// ---- the run
const kb = (n) => (n >= 1e6 ? `${(n / 1e6).toFixed(2)} MB` : `${Math.round(n / 1000)} KB`);
async function main() {
  if (!/^\d{1,3}$/.test(plain[0] ?? "")) throw new Stop("usage: bash docs/state/c1017/tools/capture.sh NN [port]   (NN is the pass number; port 4317 when none is given)", 2);
  const NN = plain[0].padStart(2, "0"), port = plain[1] ?? "4317";
  if (!/^\d{2,5}$/.test(port)) throw new Stop(`the port "${port}" is not a number`, 2);
  // --page <id> reads the page a card opens into, /design/home/<id>, through the same view (chain 1017, pass 2)
  if (flags["--page"] && !/^[a-z0-9_-]+$/i.test(flags["--page"])) throw new Stop(`--page takes a card id, not "${flags["--page"]}"`, 2);
  const real = !flags["--url"], url = flags["--url"] ?? `http://localhost:${port}/design/home${flags["--page"] ? `/${flags["--page"]}` : ""}`;
  const out = path.resolve(flags["--out"] ?? path.join(ROOT, "docs", "state", "c1017", `pass-${NN}`));
  const state = path.resolve(process.env.C1017_STATE || path.join(os.tmpdir(), "c1017"));
  if (insideRepo(state)) throw new Stop(`the state folder ${state} lies inside the repository: set C1017_STATE to a folder outside it (it keeps the view's cookies)`, 2);
  const there = FILES.filter((f) => fs.existsSync(path.join(out, f)));
  if (there.length && !flags["--again"]) throw new Stop(`${out} already holds ${there.join(", ")}: nothing is written over (give --again to take this pass again)`, 2);
  fs.mkdirSync(state, { recursive: true });
  const stage = fs.mkdtempSync(path.join(state, `run-${NN}-`)), frames = path.join(stage, "frames");
  fs.mkdirSync(frames);
  const settleMs = Number(flags["--settle"] ?? 2000);
  const measure = { pass: NN, url, taken_utc: new Date().toISOString().slice(0, 19) + "Z", opened_by: null, motion: flags["--reduce"] ? "reduce" : "no-preference",
    rule: "Words a reader can see: text nodes under the root, split at white space, a word holding a letter or a digit; each word's own box; left out: display none, visibility hidden, opacity 0, closed folds, .sr-only, clip, a box cut away by an ancestor's overflow, a box off the page. Not counted: picture alt text, form values, text drawn by CSS content, and whether another part covers the word. first_screen: the middle of the word's box is in the viewport before any scroll, after the page's finite animations end. page: the same count after the page was scrolled to its foot and back. between = root less head and foot when they lie in the root.",
    widths: {}, film: null };
  const made = [];
  try {
    await withChrome(async (h) => {
      await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });   // no visit is counted and no model is asked
      await h.send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: flags["--reduce"] ? "reduce" : "no-preference" }] });
      // the local server's own badge is kept out of every picture from the moment it is put on the page (its error dialog is still read: verdictInPage)
      await h.send("Page.addScriptToEvaluateOnNewDocument", { source: `{ const o = new MutationObserver(() => { const p = document.querySelector("nextjs-portal"); if (p) { p.style.setProperty("display", "none", "important"); o.disconnect(); } }); o.observe(document, { childList: true, subtree: true }); }` });
      if (real) { measure.opened_by = await openView(h, url, state); console.log(`the view: opened by ${measure.opened_by}`); } else measure.opened_by = "--url: no view opened";
      for (const v of VIEWS) { measure.widths[v.w] = await still(h, v, url, real, stage, settleMs); made.push(`first-${v.w}.png`, `page-${v.w}.png`); console.log(`${v.w}: stills and counts taken`); }
      if (!flags["--no-film"]) {
        const f = await film(h, url, real, frames);
        measure.film = f.note;
        console.log(`film: ${f.note.pictures_from_the_browser} pictures from the browser, ${f.note.different_pictures_used} different ones used`);
        if (!flags["--no-mp4"]) {
          try { measure.film.mp4 = await codeMp4(h, f.picked, path.join(stage, "film.mp4")); made.push("film.mp4"); }
          catch (e) { measure.film.mp4 = null; measure.film.no_mp4 = String(e.message).slice(0, 200); console.log(`no film.mp4 (the GIF stands alone): ${measure.film.no_mp4}`); }
        }
        const job = path.join(stage, "gif.json"), step = FILM.fps / FILM.gifFps;
        fs.writeFileSync(job, JSON.stringify({ frames: f.picked.filter((_, i) => i % step === 0), fps: FILM.gifFps, out: path.join(stage, "film.gif"), max_width: GIF_WIDTH, max_bytes: GIF_BYTES }));
      }
    });
    // the browser is closed before Pillow starts: one heavy process at a time
    const stills = VIEWS.flatMap((v) => [`first-${v.w}.png`, `page-${v.w}.png`]).map((f) => path.join(stage, f));
    const shrunk = pillow(["png", ...stills]);
    if (measure.film) {
      const g = pillow(["gif", path.join(stage, "gif.json")]);
      measure.film.gif = { ...g.out, by: "Pillow" }; made.push("film.gif");
      if (g.out.over) console.log(`film.gif is ${kb(g.out.bytes)}, over ${kb(GIF_BYTES)} at the smallest try: look at it before it is committed`);
    }
    console.log(`encoder: Pillow of ${shrunk.exe}`);
    fs.writeFileSync(path.join(stage, "measure.json"), `${JSON.stringify(measure, null, 2)}\n`); made.push("measure.json");
    fs.mkdirSync(out, { recursive: true });
    for (const f of made) fs.copyFileSync(path.join(stage, f), path.join(out, f));
    for (const f of FILES.filter((x) => made.includes(x))) console.log(`${path.relative(ROOT, path.join(out, f)).split(path.sep).join("/")}  ${kb(fs.statSync(path.join(out, f)).size)}`);
    for (const v of VIEWS) {
      const m = measure.widths[v.w], p = m.words.page, s = m.words.first_screen;
      console.log(`${v.w} words: page ${p.root} (head ${p.head}, foot ${p.foot}, between ${p.between}); first screen ${s.root} (head ${s.head}, between ${s.between})`);
      console.log(`${v.w} width: scrollWidth ${m.scrollWidth}, clientWidth ${m.clientWidth}, ${m.sideways_scroll ? "SIDEWAYS SCROLL" : "no sideways scroll"}; ${m.scrollHeight} px tall (${m.screens} screens); console errors ${m.console_errors.reduce((a, e) => a + e.count, 0)}`);
    }
  } finally {
    if (flags["--keep"]) console.log(`kept: ${stage}`); else fs.rmSync(stage, { recursive: true, force: true, maxRetries: 5, retryDelay: 300 });
  }
}

const watch = setTimeout(() => { console.error("capture: STOPPED: the run took more than 9 minutes"); try { chrome?.kill(); } catch { /* already gone */ } process.exit(3); }, 9 * 60000);
watch.unref();
let code = 0;
try { await main(); } catch (e) { code = e instanceof Stop ? e.code : 3; console.error(`capture: STOPPED: ${e instanceof Stop ? e.message : e.stack ?? e}`); }
clearTimeout(watch);
process.exitCode = code;
setTimeout(() => process.exit(code), 4000).unref();   // a handle the browser left open does not keep the shell waiting
