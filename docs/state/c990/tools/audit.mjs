// Energy Research Warehouse (ERW), chain 985 (session 33000), extended by chain 990 (session 35000): the launch audit's
// measure of each page.
//
//   node docs/state/c990/tools/audit.mjs <base> <out-dir> <shard> <of> [--pages a,b] [--again]
//
// Reads each page of PAGES as a stranger does (no cookie), at 1280 by 800 and at 390 by 844 as a phone, and writes one
// JSON a page and width to <out-dir>, with a picture of the first screen and one of the whole page (cut at 7,000 px). A
// page already measured is skipped (--again reads it again), so a stopped run goes on where it was. The usage counter,
// Ask and Thesis are blocked in the browser: the audit writes nothing to the database and calls no model.
//
// The hover test moves the real mouse over up to eight charts, five points each, and says whether anything on the page
// changed (a DOM change, or a :hover style on a mark). It says a chart answered, not that the answer is right.
// Chain 990: at 390 px the same charts are tapped with a finger (touch events, read 700 ms after the lift); the visible
// text is saved to <page>_<width>.txt; marks of unfinished text (TELLS) and each "license needed" are kept with the
// words around them.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const SITE = path.resolve(here, "..", "..", "..", "..", "site");
const { withBrowser } = await import(pathToFileURL(path.join(SITE, "scripts", "browser.mjs")).href);
// the 390 px measure is check-390.mjs's own text, read rather than imported (that file runs when it is imported)
const M390 = /export const MEASURE = String\.raw`([\s\S]*?\n\}\)\(\))`;/.exec(fs.readFileSync(path.join(SITE, "scripts", "check-390.mjs"), "utf-8"))[1];

export const PAGES = `/ /start /about /subscribe /terms /privacy /in-review /home/v2
/demos /demos/battery /demos/network /demos/datacenter
/board /prices /prices?tab=ercot /prices/ercot%3AHB_HUBAVG /prices/compare /supply /equities /contracts
/cost-of-power /cost-of-power?view=grids /cost-of-power?view=allgrids /cost-of-power/battery /cost-of-power/battery/awards /cost-of-power/seller /battery/customer /shoulder
/severance /severance?tab=lease /severance/finder /severance/lease/real /impact
/grid /grid?grid=ercot /grid?view=network /grid?grid=us48&view=mix /grid?grid=ercot&view=clean /grid?grid=ercot&view=exchange /grid/caiso/alerts
/demand /demand?view=consumption /curtailment /curtailment/where-when /congestion /conditions /forecast /states
/explore/ercot-peak-premium /explore/demand-growth /explore/interconnection
/map /map?tab=queues /map?tab=resources /queues /queues/places /datacenters /datacenters?view=grids /storage /storage?tab=buildout /storage?tab=owners /storage/places
/deals /deals?tab=tracker /deals?tab=companies /deals/capital /companies /industry /ai-energy
/research /research/card/gas_sets_price /ask /ask/ercot /thesis /policy /policy?view=monitor&state=MD /attention
/events /events/uri-2021 /events/elliott-2022 /events/covid-2020 /events/caiso-heat-2020 /events/caiso-heat-2022 /events/ercot-heat-2023 /events/cold-2025 /events/east-heat-2025 /events/cold-2026
/play/battery /play/ev /learn/bill /learn/problems /learn/problems/know-your-grid /tour /tour/1
/digest /digest/2026-11-12 /roundup
/data /data/standard /data/methods /data/methods/grid_network /data/faults /data/licenses
/reports/draft/ai-gigawatts /reports/draft/shape-premium`.split(/\s+/);

const args = process.argv.slice(2);
const again = args.includes("--again");
const pi = args.indexOf("--pages");
const only = pi >= 0 ? args[pi + 1].split(",") : null;
const [base, out, shard = "0", of = "1"] = args;
if (!base || !out) { console.error("usage: audit.mjs <base> <out-dir> <shard> <of> [--pages a,b] [--again]"); process.exit(2); }
const slug = (p) => (p === "/" ? "home" : p.replace(/^\//, "").replace(/%3A/gi, "_").replace(/[^a-z0-9]+/gi, "_").replace(/_+$/, ""));

const READ = String.raw`(() => {
  const vis = (e) => { const r = e.getBoundingClientRect(); const c = getComputedStyle(e); return r.width > 0 && r.height > 0 && c.visibility !== "hidden" && c.display !== "none" && !(e.closest("details:not([open])") && !e.closest("summary")); };
  const text = document.body.innerText || "";
  const main = document.querySelector("main") || document.body;
  const H = innerHeight, first = [];
  const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const sizes = {}; let small = 0, chars = 0;
  while (walk.nextNode()) {
    const n = walk.currentNode, t = n.textContent.trim(); if (!t) continue;
    const e = n.parentElement; if (!e || /^(SCRIPT|STYLE|NOSCRIPT)$/.test(e.tagName) || !vis(e)) continue;
    const g = document.createRange(); g.selectNodeContents(n); const r = g.getBoundingClientRect();
    const px = Math.round(parseFloat(getComputedStyle(e).fontSize) * 10) / 10;
    sizes[px] = (sizes[px] || 0) + t.length; chars += t.length; if (px < 12) small += t.length;
    if (r.top < H && r.bottom > 0) first.push(t);
  }
  const count = (re) => (text.match(re) || []).length;
  const around = (re, n = 12) => [...text.matchAll(re)].slice(0, n).map((m) => text.slice(Math.max(0, m.index - 60), m.index + m[0].length + 60).replace(/\s+/g, " "));
  const TELLS = { stars: /\*\*/g, undefinedWord: /\bundefined\b|\bNaN\b|\[object Object\]|\bnull\b/g, path: /\b(?:docs|site|warehouse|runs)\/[\w./-]+/g, session: /\b(?:session|chain) \d{2,5}\b/gi, notRead: /\bnot read\b|could not be read|no answer from/gi, todo: /\bTODO\b|\bTBD\b|lorem ipsum|placeholder|coming soon/gi, table: /\b[a-z0-9]+(?:_[a-z0-9]+){1,}\b/g, code: /\b(?:HB_|LZ_|TH_|DLAP_)[A-Z0-9_-]+/g };
  const tells = {}; for (const [k, re] of Object.entries(TELLS)) { const n = count(re); if (n) tells[k] = { n, eg: around(re, 5) }; }
  const charts = [...document.querySelectorAll("svg,canvas")].filter((e) => { const r = e.getBoundingClientRect(); return r.width >= 180 && r.height >= 70 && vis(e) && !e.parentElement.closest("svg"); });
  const targets = [...document.querySelectorAll("a,button,input,select,summary,[role=tab],[role=button]")].filter(vis).filter((e) => { const r = e.getBoundingClientRect(); const inline = e.tagName === "A" && getComputedStyle(e).display === "inline"; return !inline && (r.width < 24 || r.height < 24); });
  const nav = performance.getEntriesByType("navigation")[0] || {};
  const res = performance.getEntriesByType("resource");
  return {
    title: document.title, desc: document.querySelector('meta[name=description]')?.content ?? null,
    h1: [...document.querySelectorAll("h1")].filter(vis).map((e) => e.innerText.trim()), h2: [...document.querySelectorAll("h2")].filter(vis).map((e) => e.innerText.trim()).slice(0, 30),
    height: document.documentElement.scrollHeight, words: text.split(/\s+/).filter(Boolean).length,
    first: first.join(" ").replace(/\s+/g, " ").slice(0, 1600), firstWords: first.join(" ").split(/\s+/).length,
    licenseNeeded: count(/license needed/gi), licensed: count(/\blicensed source needed\b/gi), noData: count(/\bno data\b/gi), notHeld: count(/\bnot held\b/gi), paused: count(/\bpaused\b/gi), inReview: count(/in review/gi),
    tells, licenseAt: around(/license needed/gi, 20), text, internal: /internal view/i.test(text),
    checked: document.querySelectorAll("[data-check]").length, tables: [...document.querySelectorAll("table")].filter(vis).length, details: document.querySelectorAll("details").length,
    charts: charts.length, chartBoxes: charts.slice(0, 8).map((e) => ({ tag: e.tagName, label: (e.getAttribute("aria-label") || e.querySelector?.("title")?.textContent || "").slice(0, 80) })),
    images: [...document.images].filter(vis).length, imagesBroken: [...document.images].filter((i) => i.complete && i.naturalWidth === 0 && vis(i)).length,
    animations: document.getAnimations().length, sizes, smallShare: chars ? Math.round(1000 * small / chars) / 10 : 0,
    smallTargets: targets.length, smallTargetNames: targets.slice(0, 6).map((e) => (e.innerText || e.getAttribute("aria-label") || e.name || e.tagName).trim().slice(0, 30)),
    ttfb: Math.round(nav.responseStart || 0), dcl: Math.round(nav.domContentLoadedEventEnd || 0), load: Math.round(nav.loadEventEnd || 0),
    kb: Math.round((res.reduce((a, r) => a + (r.transferSize || 0), 0) + (nav.transferSize || 0)) / 1024), htmlKb: Math.round((nav.decodedBodySize || 0) / 1024),
    lcp: Math.round(window.__lcp || 0), cls: Math.round((window.__cls || 0) * 1000) / 1000,
  };
})()`;

const CHARTS = String.raw`[...document.querySelectorAll("svg,canvas")].filter((e) => { const r = e.getBoundingClientRect(); const c = getComputedStyle(e); return r.width >= 180 && r.height >= 70 && c.visibility !== "hidden" && !e.parentElement.closest("svg") && !(e.closest("details:not([open])")); })`;

async function hover(h) {
  const n = Math.min(8, await h.evaluate(`${CHARTS}.length`));
  const rows = [];
  for (let i = 0; i < n; i += 1) {
    const box = await h.evaluate(`(() => { const e = ${CHARTS}[${i}]; if (!e) return null; e.scrollIntoView({ block: "center" }); const r = e.getBoundingClientRect(); window.__hit = 0; window.__obs?.disconnect(); window.__obs = new MutationObserver((m) => { window.__hit += m.length; }); window.__obs.observe(document.body, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ["d", "x", "y", "x1", "transform", "opacity", "style", "class", "hidden", "cx", "data-hover"] }); return { x: r.left, y: r.top, w: r.width, h: Math.min(r.height, innerHeight) }; })()`);
    if (!box) continue;
    await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x: 2, y: 2 });
    await h.sleep(120);
    const quiet = await h.evaluate("(() => { const q = window.__hit; window.__hit = 0; return q; })()");
    let marks = 0;
    for (const [fx, fy] of [[0.3, 0.5], [0.5, 0.45], [0.62, 0.6], [0.75, 0.5], [0.45, 0.75]]) {
      const x = Math.max(1, box.x + box.w * fx), y = Math.max(1, box.y + box.h * fy);
      await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y });
      await h.sleep(60);
      if (await h.evaluate(`(() => { const e = document.elementFromPoint(${x}, ${y}); return !!(e && (e.closest("[title]") || e.querySelector?.(":scope > title"))); })()`)) marks += 1;
    }
    const changes = await h.evaluate("window.__hit");
    rows.push({ i, changes, quiet, titles: marks, answers: changes > 0 && quiet < 200, onlyTitle: changes === 0 && marks > 0 });
  }
  await h.evaluate("window.__obs?.disconnect(); scrollTo(0, 0)").catch(() => {});
  return rows;
}

async function tap(h) {
  const n = Math.min(4, await h.evaluate(`${CHARTS}.length`));
  const rows = [];
  await h.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 1 });
  for (let i = 0; i < n; i += 1) {
    const box = await h.evaluate(`(() => { const e = ${CHARTS}[${i}]; if (!e) return null; e.scrollIntoView({ block: "center" }); const r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: Math.min(r.width, innerWidth - r.left), h: Math.min(r.height, innerHeight) }; })()`);
    if (!box) continue;
    const before = await h.evaluate("document.body.innerText + document.querySelectorAll('body *').length");
    let answers = false;
    for (const [fx, fy] of [[0.45, 0.5], [0.7, 0.6]]) {
      const x = Math.max(1, box.x + box.w * fx), y = Math.max(1, box.y + box.h * fy);
      await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x, y }] });
      await h.sleep(60);
      await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] });
      await h.sleep(700);
      if (await h.evaluate("document.body.innerText + document.querySelectorAll('body *').length") !== before) { answers = true; break; }
    }
    rows.push({ i, answers });
    if (await h.evaluate("location.href") !== h.auditAt) { rows[i].left = true; break; }
  }
  await h.send("Emulation.setTouchEmulationEnabled", { enabled: false });
  await h.evaluate("scrollTo(0, 0)").catch(() => {});
  return rows;
}

const list = (only ?? PAGES).filter((_, i) => i % Number(of) === Number(shard));
fs.mkdirSync(out, { recursive: true });
const code = await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*", "*/api/subscribe*", "*/api/play*"] });
  await h.send("Page.addScriptToEvaluateOnNewDocument", { source: `new PerformanceObserver((l) => { for (const e of l.getEntries()) window.__lcp = e.startTime; }).observe({ type: "largest-contentful-paint", buffered: true }); window.__cls = 0; new PerformanceObserver((l) => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({ type: "layout-shift", buffered: true });` });
  if (args.includes("--unlock")) await h.unlock(base);   // the internal view, by the form (one try, counted)
  for (const p of list) {
    for (const [name, width, height, mobile] of [["1280", 1280, 800, false], ["390", 390, 844, true]]) {
      const f = path.join(out, `${slug(p)}_${name}`);
      if (!again && fs.existsSync(`${f}.json`)) continue;
      const t0 = Date.now(), e0 = h.errors.length, q0 = h.requests.length;
      let row = { page: p, width: Number(name) };
      try {
        await h.send("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: 1, mobile });
        await h.go(base + p);
        await h.sleep(1500);
        const status = await fetch(base + p, { redirect: "manual" }).then((r) => ({ status: r.status, to: r.headers.get("location") }));
        const read = await h.evaluate(READ);
        row = { ...row, ...status, at: await h.evaluate("location.pathname + location.search"), ...read };
        const shot = await h.send("Page.captureScreenshot", { format: "jpeg", quality: 72 });
        fs.writeFileSync(`${f}_first.jpg`, Buffer.from(shot.data, "base64"));
        const full = await h.send("Page.captureScreenshot", { format: "jpeg", quality: 55, captureBeyondViewport: true, clip: { x: 0, y: 0, width, height: Math.min(read.height, 7000), scale: mobile ? 1 : 0.6 } });
        fs.writeFileSync(`${f}_full.jpg`, Buffer.from(full.data, "base64"));
        row.m390 = await h.evaluate(M390);   // after the pictures: it narrows the page for a moment, and charts follow
        fs.writeFileSync(`${f}.txt`, read.text); delete row.text;
        h.auditAt = await h.evaluate("location.href");
        if (name === "1280") row.hover = await hover(h); else row.tap = await tap(h);
      } catch (e) { row.error = String(e.message || e).slice(0, 300); }
      row.exceptions = h.errors.slice(e0).map((s) => String(s).slice(0, 200));
      row.requests = h.requests.length - q0;
      row.outside = [...new Set(h.requests.slice(q0).map((r) => { try { return new URL(r.url).host; } catch { return ""; } }).filter((x) => x && !x.startsWith("localhost") && !x.startsWith("127.")))];
      row.took = Date.now() - t0;
      fs.writeFileSync(`${f}.json`, JSON.stringify(row, null, 1));
      console.log(`${row.error ? "ERR" : "ok "} ${p} ${name} ${row.status ?? ""} charts ${row.charts ?? "?"} answer ${(row.hover ?? row.tap ?? []).filter((r) => r.answers).length} lic ${row.licenseNeeded ?? "?"} wide ${row.m390?.wideCount ?? "?"} ${row.took} ms ${row.error ?? ""}`);
    }
  }
  return 0;
}, { width: 1280, height: 800 });
process.exitCode = code ?? 2;
