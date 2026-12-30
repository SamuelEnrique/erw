// Chain 1001 (session 43707): a page as main has it today, in still pictures, to set beside a design in a review.
//
//   node docs/state/c1001/tools/main_view.mjs <out path without ending> <address> [--w 1440,390]
//
// Reads the deployed site (main is what is deployed) as the internal view, because every page is in review. The view's two cookies are set
// as see.mjs sets them, so the door at /internal/unlock is not knocked at. Writes <out>_<w>.jpg (the whole page) and <out>_<w>_top.jpg (the
// first screen). Exit 1 if the page shown is the in-review page or does not load. Reads only: nothing is sent but page requests.
import fs from "node:fs";
import path from "node:path";
import { createHash } from "node:crypto";
import { fileURLToPath, pathToFileURL } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const { withBrowser, sleep, env } = await import(pathToFileURL(path.resolve(here, "..", "..", "..", "..", "site", "scripts", "browser.mjs")).href);
const args = process.argv.slice(2), has = (k) => args.includes(k), val = (k, d) => (has(k) ? args[args.indexOf(k) + 1] : d);
const out = path.resolve(args[0]), URL0 = args[1], origin = new URL(URL0).origin; fs.mkdirSync(path.dirname(out), { recursive: true });
let bad = 0;
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  for (const [name, value] of [["erw_internal", createHash("sha256").update(`erw-internal-view:${env("INTERNAL_COSTS_TOKEN")}`).digest("hex")], ["erw_view", "internal"]]) await h.send("Network.setCookie", { name, value, url: origin });
  for (const w of val("--w", "1440,390").split(",").map(Number)) {
    const H = w < 600 ? 844 : 900;
    await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: H, deviceScaleFactor: w < 600 ? 2 : 1, mobile: w < 600 });
    if (w < 600) await h.send("Emulation.setTouchEmulationEnabled", { enabled: true });
    await h.go(URL0); await h.wait("document.readyState === 'complete' && !!document.querySelector('h1')", 40000, "the page");
    await h.evaluate("document.fonts.ready.then(() => true)"); await sleep(2500);
    // walk down the page once, so that what is drawn only when seen is drawn, then back to its head
    const tall0 = await h.evaluate("document.documentElement.scrollHeight");
    for (let y = 0; y < tall0; y += 700) { await h.evaluate(`scrollTo(0, ${y})`); await sleep(120); }
    await h.evaluate("scrollTo(0, 0)"); await sleep(1500);
    const tall = await h.evaluate("document.documentElement.scrollHeight"), h1 = await h.evaluate("document.querySelector('h1')?.textContent ?? ''"), where = await h.evaluate("location.pathname");
    const review = await h.evaluate("/in review|being reviewed|under review/i.test(document.querySelector('main')?.innerText.slice(0, 600) ?? '') && document.documentElement.scrollHeight < 1600");
    console.log(w, JSON.stringify({ where, h1: h1.slice(0, 80), tall, review }));
    if (review) { bad = 1; continue; }
    const shot = async (name, height, scale) => { const r = await h.send("Page.captureScreenshot", { format: "jpeg", quality: 72, captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height, scale } }); fs.writeFileSync(name, Buffer.from(r.data, "base64")); };
    await shot(`${out}_${w}_top.jpg`, H, w < 600 ? 0.5 : 1); await shot(`${out}_${w}.jpg`, Math.min(tall, 30000), w < 600 ? 0.5 : 1);
  }
  return 0;
}, { width: 1440, height: 900 });
setTimeout(() => process.exit(bad), 600);
