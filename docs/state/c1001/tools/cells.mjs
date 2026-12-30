// Chain 1001 (session 43000, pass 42): no text of a price cell or an index entry runs past its own cell, at any width, still or under the pointer.
// Found by eye at 1280 in pass 42: "22.4% in the 7-day mean" ran over the rule into the next price, and no other check looks inside a cell.
//   node docs/state/c1001/tools/cells.mjs      exit 1 when a text runs over
import { createHash } from "node:crypto";
import { fileURLToPath, pathToFileURL } from "node:url";
import path from "node:path";
const here = path.dirname(fileURLToPath(import.meta.url));
const { withBrowser, sleep, env } = await import(pathToFileURL(path.resolve(here, "..", "..", "..", "..", "site", "scripts", "browser.mjs")).href);
let bad = 0;
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  for (const [name, value] of [["erw_internal", createHash("sha256").update(`erw-internal-view:${env("INTERNAL_COSTS_TOKEN")}`).digest("hex")], ["erw_view", "internal"]]) await h.send("Network.setCookie", { name, value, url: "http://localhost:3985" });
  await h.go("http://localhost:3985/design/front"); await h.wait("!!document.querySelector('.front')", 20000, "the page"); await sleep(2000);
  const over = `(() => { const out = []; for (const c of document.querySelectorAll('.f-board li, .f-index li')) { const right = c.getBoundingClientRect().right - (c.closest('.f-board') ? parseFloat(getComputedStyle(c).paddingRight) - 3 : 0), t = document.createTreeWalker(c, NodeFilter.SHOW_TEXT);
    while (t.nextNode()) { const s = t.currentNode, r = document.createRange(); r.selectNodeContents(s); for (const b of r.getClientRects()) if (b.width > 1 && b.right > right + 0.5) { out.push(s.data.trim().slice(0, 30) + ' +' + Math.round(b.right - right)); break; } } } return out; })()`;
  for (const w of [1440, 1400, 1399, 1280, 1240, 1200, 1181, 1100, 1024, 900, 820, 761, 760, 700, 641, 640, 430, 390, 360]) {
    await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: 900, deviceScaleFactor: 1, mobile: false }); await sleep(350);
    const say = async (what) => { const r = await h.evaluate(over); if (r.length) { bad += 1; console.log(`FAIL ${w} ${what}: ${r.slice(0, 4).join("; ")}`); } };
    await say("still");
    for (const [what, sel] of [["on a cell", ".f-board li:nth-child(3) .b-value"], ["on its line", ".f-board li:nth-child(3) .f-spark"]]) {
      const p = await h.evaluate(`(() => { const e = document.querySelector('${sel}'); e.scrollIntoView({ block: 'center', behavior: 'instant' }); const b = e.getBoundingClientRect(); return [b.x + b.width / 3, b.y + b.height / 2]; })()`);
      await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x: p[0], y: p[1] }); await sleep(150); await say(what);
    }
    await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x: 3, y: 3 });
  }
  console.log(bad ? `${bad} runs over` : "ok: nothing runs past its cell at 19 widths");
  return 0;
}, { width: 1440, height: 900 });
setTimeout(() => process.exit(bad ? 1 : 0), 600);
