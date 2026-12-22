// Energy Research Warehouse (ERW), chain 990: the pages a set of landings touches, read again: text, first screen, full picture, and
// how far each stands over the screen's width.   node docs/state/c990/tools/recheck.mjs <base> <out> <file of addresses> <shard> <of>
import fs from "node:fs";
import path from "node:path";
import { withBrowser } from "../../../../site/scripts/browser.mjs";
const [base, out, list, shard, of] = process.argv.slice(2);
const slug = (p) => (p === "/" ? "home" : p.replace(/^\//, "").replace(/[^A-Za-z0-9]+/g, "_").replace(/_+$/, ""));
const pages = fs.readFileSync(list, "utf-8").split(/\s+/).filter(Boolean).filter((_, i) => i % of === Number(shard));
fs.mkdirSync(out, { recursive: true });
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*", "*/api/subscribe*", "*/api/play*"] });
  for (const p of pages) for (const w of [1280, 390]) {
    await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: w === 390 ? 844 : 800, deviceScaleFactor: 1, mobile: w === 390 });
    await h.go(base + p); await h.sleep(1300);
    const f = path.join(out, `${slug(p)}_${w}`);
    const first = await h.send("Page.captureScreenshot", { format: "jpeg", quality: 70 });
    fs.writeFileSync(`${f}_first.jpg`, Buffer.from(first.data, "base64"));
    const m = JSON.parse(await h.evaluate("JSON.stringify({h: document.documentElement.scrollHeight, over: document.documentElement.scrollWidth - innerWidth, t: (document.querySelector('main') || document.body).innerText})"));
    fs.writeFileSync(`${f}.txt`, m.t);
    const full = await h.send("Page.captureScreenshot", { format: "jpeg", quality: 60, captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height: Math.min(m.h, 7000), scale: w === 390 ? 1 : 0.6 } });
    fs.writeFileSync(`${f}_full.jpg`, Buffer.from(full.data, "base64"));
    console.log([p, w, m.h, `over ${m.over}`, `${(m.t.match(/license needed/g) || []).length} license needed`].join("\t"));
  }
}, { width: 1280, height: 800 });
