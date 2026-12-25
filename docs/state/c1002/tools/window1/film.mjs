// Chain 1002: stills of a local page at 1440 with a pointer and 390 as a phone. Local server only.
//   node runs/c1002/film.mjs --page /thesis/x --hash "a,b" --w 1440,390 --out <dir> [--slice 1400] [--scale 1] [--max 12000] [--jpeg 80]
// Writes <hash>_<w>.jpg (whole) or <hash>_<w>_<k>.jpg (slices), and prints, for each: height, sideways scroll, h1 count,
// text under 12 px, console errors, cut text.
import fs from "node:fs";
import path from "node:path";
import { createHash } from "node:crypto";
import { withBrowser, sleep } from "../../site/scripts/browser.mjs";
const flag = (k, d) => { const i = process.argv.indexOf(k); return i < 0 ? d : process.argv[i + 1]; };
const BASE = flag("--base", "http://localhost:3902"), page = flag("--page", "/thesis/us-lng-export-terminals");
const hashes = flag("--hash", "").split(","), widths = flag("--w", "1440,390").split(",").map(Number);
const out = flag("--out", "runs/c1002/film"), slice = Number(flag("--slice", 0)), scale = Number(flag("--scale", 1)), max = Number(flag("--max", 16000)), q = Number(flag("--jpeg", 78));
const click = flag("--click", null), name = flag("--name", "");
fs.mkdirSync(out, { recursive: true });
const token = createHash("sha256").update("erw-internal-view:c1002-local-only").digest("hex");
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  await h.send("Network.setCookie", { name: "erw_internal", value: token, url: BASE, httpOnly: true });
  await h.send("Network.setCookie", { name: "erw_view", value: "internal", url: BASE });
  for (const w of widths) {
    const phone = w < 600;
    await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: phone ? 844 : 900, deviceScaleFactor: scale, mobile: phone });
    await h.send("Emulation.setTouchEmulationEnabled", { enabled: phone });
    for (const x of hashes) {
      if (x === hashes[0]) {
        await h.go("about:blank");
        await h.go(`${BASE}${page}${x ? "#" + x : ""}`);
        for (let i = 0; i < 100 && (await h.evaluate("document.readyState")) !== "complete"; i += 1) await sleep(60);
        await h.evaluate("document.fonts.ready.then(() => { const s = document.createElement('style'); s.textContent = 'nextjs-portal{display:none!important}'; document.head.appendChild(s); return 1; })");
        await sleep(2200);
      } else { await h.evaluate(`location.hash = ${JSON.stringify(x)}; scrollTo(0, 0); 1`); await sleep(260); }
      if (click) { await h.evaluate(`document.querySelector(${JSON.stringify(click)})?.click()`); await sleep(500); }
      const r = await h.evaluate(`(() => { const small = new Set(), W = document.documentElement.clientWidth, over = [];
        const t = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
        while (t.nextNode()) { const e = t.currentNode.parentElement; if (!t.currentNode.data.trim() || !e.getClientRects().length || ['SCRIPT','STYLE'].includes(e.tagName)) continue; const c = getComputedStyle(e); if (parseFloat(c.fontSize) < 12) small.add(c.fontSize + ' ' + e.textContent.trim().slice(0, 24)); }
        for (const e of document.querySelectorAll('main *')) { const b = e.getBoundingClientRect(); if (b.width && b.right > W + 1 && !e.closest('.overflow-x-auto, [data-scrolls]')) over.push(e.tagName + '.' + String(e.className?.baseVal ?? e.className).slice(0, 40)); }
        return { height: document.documentElement.scrollHeight, side: document.documentElement.scrollWidth > W, h1: document.querySelectorAll('h1').length, small: [...small].slice(0, 6), over: over.slice(0, 5), title: document.title, cw: [...document.querySelectorAll("[data-svg-chart]")].slice(0,4).map((e) => [e.dataset.chartWidth, Math.round(e.getBoundingClientRect().width)]).join("|") }; })()`);
      const key = `${name || x || path.basename(page)}_${w}`, H = Math.min(r.height, max);
      if (process.argv.includes("--tall")) { await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: H, deviceScaleFactor: scale, mobile: phone }); await sleep(900); }
      const shot = async (y, hh, f) => fs.writeFileSync(path.join(out, f), Buffer.from((await h.send("Page.captureScreenshot", { format: "jpeg", quality: q, captureBeyondViewport: !process.argv.includes("--tall"), clip: { x: 0, y, width: w, height: hh, scale: 1 } })).data, "base64"));
      if (slice) for (let y = 0, k = 1; y < H; y += slice, k += 1) await shot(y, Math.min(slice, H - y), `${key}_${k}.jpg`);
      else await shot(0, H, `${key}.jpg`);
      console.log(key, JSON.stringify(r));
    }
  }
  return 0;
}, { width: 1440, height: 900 });
setTimeout(() => process.exit(0), 300);
