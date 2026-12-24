// Chain 1001 (session 43000): the front page as a reader sees it, in still pictures.
//
//   node docs/state/c1001/tools/see.mjs <out folder> [--w 1440,390] [--cut] [--reduce]
//
// One browser, one page. At each width: the first screen (<w>_top.png), then the page in screens (<w>_1.png ...), or with --cut one tall
// picture (<w>_page.png). Prints sideways scroll, page errors, text under 12 px and controls that are small or have no name.
import fs from "node:fs";
import path from "node:path";
import { createHash } from "node:crypto";
import { fileURLToPath, pathToFileURL } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const { withBrowser, sleep, env } = await import(pathToFileURL(path.resolve(here, "..", "..", "..", "..", "site", "scripts", "browser.mjs")).href);
const args = process.argv.slice(2), has = (k) => args.includes(k), val = (k, d) => (has(k) ? args[args.indexOf(k) + 1] : d);
const out = path.resolve(args[0]), URL0 = val("--url", "http://localhost:3985/design/front"); fs.mkdirSync(out, { recursive: true });
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  // the page is in review: the local server shows it to the internal view alone
  for (const [name, value] of [["erw_internal", createHash("sha256").update(`erw-internal-view:${env("INTERNAL_COSTS_TOKEN")}`).digest("hex")], ["erw_view", "internal"]]) await h.send("Network.setCookie", { name, value, url: "http://localhost:3985" });
  if (has("--reduce")) await h.send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: "reduce" }] });
  for (const w of val("--w", "1440,390").split(",").map(Number)) {
    const H = w < 600 ? 844 : 900;
    await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: H, deviceScaleFactor: w < 600 ? 2 : 1, mobile: w < 600 });
    if (w < 600) await h.send("Emulation.setTouchEmulationEnabled", { enabled: true });
    await h.go(URL0); await h.wait("!!document.querySelector('.front')", 20000, "the page (is it in review, or did it fail to compile?)");
    await h.evaluate("document.fonts.ready.then(() => { const s = document.createElement('style'); s.textContent = 'nextjs-portal{display:none!important}'; document.head.appendChild(s); return true; })"); await sleep(2200);
    const tall = await h.evaluate("document.documentElement.scrollHeight");
    const shot = async (name, y, height) => { const r = await h.send("Page.captureScreenshot", { format: "png", captureBeyondViewport: true, clip: { x: 0, y, width: w, height, scale: 1 } }); fs.writeFileSync(path.join(out, name), Buffer.from(r.data, "base64")); };
    await shot(`${w}_top.png`, 0, H);
    if (has("--cut")) await shot(`${w}_page.png`, 0, Math.min(tall, 9000)); else for (let y = 0, i = 1; y < tall - 4; y += w < 600 ? 1700 : 1100, i += 1) await shot(`${w}_${i}.png`, y, Math.min(tall - y, w < 600 ? 1700 : 1100));
    // --jpg <path without ending>: the whole page as one light picture, for the pass log
    if (has("--jpg")) { const j = await h.send("Page.captureScreenshot", { format: "jpeg", quality: 72, captureBeyondViewport: true, clip: { x: 0, y: 0, width: w, height: tall, scale: w < 600 ? 0.5 : 1 } }); fs.writeFileSync(`${val("--jpg")}_${w}.jpg`, Buffer.from(j.data, "base64")); }
    const r = await h.evaluate(`(() => { const root = document.querySelector('.front'), small = new Set(), out = []; const t = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
      while (t.nextNode()) { const e = t.currentNode.parentElement; if (t.currentNode.data.trim() && e.getClientRects().length && parseFloat(getComputedStyle(e).fontSize) < 12 && e.tagName !== 'A' && e.tagName !== 'SUP') small.add(e.textContent.slice(0, 24) + ' ' + getComputedStyle(e).fontSize); }
      for (const e of root.querySelectorAll('button, input, [tabindex="0"]')) { const b = e.getBoundingClientRect(); const n = e.getAttribute('aria-label') || e.labels?.[0]?.textContent || e.textContent; if (!n?.trim()) out.push('no name ' + e.outerHTML.slice(0, 60)); if (b.width && b.height < ${w < 600 ? 44 : 24} - 0.5) out.push('small ' + Math.round(b.width) + 'x' + Math.round(b.height) + ' ' + String(n).trim().slice(0, 30)); }
      const wide = [...root.querySelectorAll('*')].filter((e) => e.getBoundingClientRect().right > innerWidth + 1 && !e.closest('nav')).slice(0, 5).map((e) => e.tagName + '.' + (e.className?.baseVal ?? e.className));
      return { tall: document.documentElement.scrollHeight, side: document.documentElement.scrollWidth - innerWidth, wide, small: [...small].slice(0, 8), out, h1: document.querySelectorAll('h1').length }; })()`);
    console.log(w, JSON.stringify(r));
  }
  if (h.errors?.length) console.log("page errors:", [...new Set(h.errors)].slice(0, 5).join("\n"));
  return 0;
}, { width: 1440, height: 900 });
setTimeout(() => process.exit(0), 600);
