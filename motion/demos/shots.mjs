// Energy Research Warehouse (ERW), session 11802 (chain 790, part D): the poster's pictures of the three tools.
//
//   node motion/demos/shots.mjs <out folder> [--base https://erw-flame.vercel.app] [--only battery]
//
// Each page as it opens and after its most telling choice, 1280 px wide at twice the screen's resolution (a PNG of
// 2560 x 1920), as Samuel sees it signed in; only ERCOT, CAISO and EIA's public figures are chosen. Beside the pictures,
// shots.json: the words on the screen, so a caption is written from what the picture shows.
import fs from "node:fs";
import path from "node:path";
import { withBrowser, sleep } from "../../site/scripts/browser.mjs";

const [outDir, ...more] = process.argv.slice(2);
const base = more.includes("--base") ? more[more.indexOf("--base") + 1] : "https://erw-flame.vercel.app";
const only = more.includes("--only") ? more[more.indexOf("--only") + 1].split(",") : null;
const day = new Date().toLocaleDateString("en-CA", { timeZone: "America/Los_Angeles" });
const W = 1280, H = 960;
fs.mkdirSync(outDir, { recursive: true });
const find = (tag, t) => `[...document.querySelectorAll('${tag}')].find((e) => e.textContent.trim().startsWith(${JSON.stringify(t)}))`;
const svg = (t) => `[...document.querySelectorAll('svg')].find((e) => (e.getAttribute('aria-label') || '').startsWith(${JSON.stringify(t)}))`;
const top = (el, px) => `window.scrollTo({ top: ${el}.getBoundingClientRect().top + scrollY - ${px}, behavior: 'instant' })`;
const HOUR = "document.querySelector('input[aria-label=\"Hour shown\"]')";

const SHOTS = [
  { tool: "battery", name: "opens", url: "/cost-of-power/battery", ready: `!!(${svg("Revenue by year")})`, steps: [] },
  { tool: "battery", name: "scenario-b-tax-credit", url: "/cost-of-power/battery?bi=30", ready: `!!(${find("h2", "What matters most")})`, steps: [{ js: top(find("h2", "Is it worth building"), 30) }] },
  { tool: "network", name: "opens", url: "/network", ready: "!!document.querySelector('canvas, .erw-flow-dash')", settle: 9000, steps: [{ js: top(find("button", "Map"), 120) }] },
  { tool: "network", name: "california-evening", url: "/grid?grid=us48&view=network&shape=map", ready: "!!document.querySelector('.erw-flow-dash')", settle: 5000, steps: [
    { js: `${find("button", "California's evening")}.click()`, wait: 4000 },
    { js: `(() => { const e = ${HOUR}; const b = ${find("button", "Pause")}; if (b) b.click(); const want = Number(e.min) + 18; Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(e, String(want)); e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })); })()`, wait: 2500 },
    { js: top(find("button", "Map"), 30) }] },
  { tool: "network", name: "map-live", url: "/grid?grid=us48&view=network&shape=map", ready: "!!document.querySelector('.erw-flow-dash')", settle: 5000, steps: [{ js: top(find("button", "Map"), 30) }] },
  { tool: "datacenter", name: "opens", url: "/cost-of-power", ready: `!!(${find("h2", "What will it pay")})`, steps: [] },
  { tool: "datacenter", name: "large-load-rules", url: "/cost-of-power?view=allgrids&grid=ercot,caiso&rgrid=ercot", ready: `!!(${find("h2", "Large-load rules")})`, steps: [{ js: top(find("h2", "Large-load rules"), 30) }] },
];

const notes = [];
for (const s of SHOTS) {
  if (only && !only.includes(s.tool)) continue;
  await withBrowser(async (b) => {
    await b.unlock(base);
    await b.send("Emulation.setDeviceMetricsOverride", { width: W, height: H, deviceScaleFactor: 2, mobile: false });
    await b.send("Emulation.setScrollbarsHidden", { hidden: true });
    await b.go(base + s.url);
    await b.wait(s.ready, 60000, s.ready);
    await b.evaluate("document.fonts.ready.then(() => true)");
    await sleep(s.settle ?? 3500);
    for (const st of s.steps) { await b.evaluate(st.js); await sleep(st.wait ?? 1200); }
    const words = await b.evaluate(`(() => { const out = []; const w = document.createTreeWalker(document.querySelector('main') || document.body, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) { const e = n.parentElement; if (!e) continue; const r = e.getBoundingClientRect(); if (r.width && r.bottom > 0 && r.top < innerHeight && n.textContent.trim() && getComputedStyle(e).visibility !== 'hidden') out.push(n.textContent.trim()); } return out.join(' | '); })()`);
    const shot = await b.send("Page.captureScreenshot", { format: "png" });
    const file = `${s.tool}_${s.name}_${day}.png`;
    fs.writeFileSync(path.join(outDir, file), Buffer.from(shot.data, "base64"));
    notes.push({ file, url: base + s.url, at: new Date().toISOString(), words });
    console.log(file, shot.data.length);
  }, { width: W, height: H });
}
fs.writeFileSync(path.join(outDir, "shots.json"), JSON.stringify(notes, null, 1));
