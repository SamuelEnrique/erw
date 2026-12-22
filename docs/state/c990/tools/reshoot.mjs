// Energy Research Warehouse (ERW), chain 990: every page's full picture again, with nothing measured before it, and the width of
// each chart in it. The first pictures were taken just after check-390's measure, which narrows the page: their charts were drawn
// narrow.   node docs/state/c990/tools/reshoot.mjs <base> <out> <shard> <of>
import fs from "node:fs";
import path from "node:path";
import { withBrowser } from "../../../../site/scripts/browser.mjs";
const [base, out, shard, of] = process.argv.slice(2);
const slug = (p) => (p === "/" ? "home" : p.replace(/^\//, "").replace(/%3A/g, ":").replace(/[^A-Za-z0-9]+/g, "_").replace(/_+$/, ""));
const pages = fs.readFileSync("docs/state/c990/measure.csv", "utf-8").split("\n").slice(1).filter(Boolean).map((l) => l.split(",")[0]).filter((_, i) => i % of === Number(shard));
fs.mkdirSync(out, { recursive: true });
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*", "*/api/subscribe*", "*/api/play*"] });
  for (const p of pages) for (const w of [1280, 390]) {
    if (fs.existsSync(path.join(out, `${slug(p)}_${w}_full.jpg`))) continue;   // a stopped run goes on where it was
    await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: w === 390 ? 844 : 800, deviceScaleFactor: 1, mobile: w === 390 });
    await h.go(base + p); await h.sleep(1200);
    const r = JSON.parse(await h.evaluate("JSON.stringify({h: document.documentElement.scrollHeight, c: [...document.querySelectorAll('main svg')].map((s) => s.getBoundingClientRect()).filter((r) => r.width >= 120 && r.height >= 60).map((r) => Math.round(r.width))})"));
    const s = await h.send("Page.captureScreenshot", { format: "jpeg", quality: 60, captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height: Math.min(r.h, 7000), scale: w === 390 ? 1 : 0.6 } });
    const after = JSON.parse(await h.evaluate("JSON.stringify([...document.querySelectorAll('main svg')].map((s) => s.getBoundingClientRect()).filter((r) => r.width >= 120 && r.height >= 60).map((r) => Math.round(r.width)))"));
    fs.writeFileSync(path.join(out, `${slug(p)}_${w}_full.jpg`), Buffer.from(s.data, "base64"));
    console.log([p, w, r.h, r.c.join(" "), after.join(" ") === r.c.join(" ") ? "same" : "changed " + after.join(" ")].join("\t"));
  }
}, { width: 1280, height: 800 });
