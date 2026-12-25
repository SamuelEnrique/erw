// Chain 1001: no line of words on the front page prints over another, at 1440, 1280, 820 and 390. Exit 1 on any pair, both named. The map, the week's line and the charts' own labels are left out: see.mjs and the eye read those.
// Run from the repository root: node docs/state/c1001/tools/overlap.mjs
import { createHash } from "node:crypto"; import { withBrowser, sleep, env } from "../../../../site/scripts/browser.mjs";
const FIND = `(() => { const out = [], q = []; const w = document.createTreeWalker(document.querySelector(".front"), NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const n = w.currentNode, e = n.parentElement; if (!n.textContent.trim() || e.closest(".f-map, .f-track, .f-tip, .f-stack, svg, .f-skip, .f-cold, [hidden], details:not([open]) p")) continue; const s = getComputedStyle(e); if (s.visibility === "hidden" || s.opacity === "0") continue;
    let far = false; for (let p = e; p && !far; p = p.parentElement) { const c = getComputedStyle(p); far = (p.offsetWidth <= 2 && c.overflow !== "visible" && c.display !== "inline") || c.clipPath.startsWith("inset(50"); } if (far) continue;   // words for a screen reader alone
    const r = document.createRange(); r.selectNodeContents(n); for (const b of r.getClientRects()) if (b.width > 2 && b.height > 2) q.push({ l: b.left, r: b.right, t: b.top + scrollY + b.height * 0.25, b: b.bottom + scrollY - b.height * 0.25, w: n.textContent.trim().slice(0, 40) }); }
  q.sort((a, b) => a.t - b.t); for (let i = 0; i < q.length; i++) for (let j = i + 1; j < q.length && q[j].t < q[i].b; j++) { const x = Math.min(q[i].r, q[j].r) - Math.max(q[i].l, q[j].l), y = Math.min(q[i].b, q[j].b) - q[j].t; if (x > 2 && y > 2) out.push(q[i].w + " | " + q[j].w); }
  return { lines: q.length, out: [...new Set(out)] }; })()`;
await withBrowser(async (h) => {
  for (const [name, value] of [["erw_internal", createHash("sha256").update(`erw-internal-view:${env("INTERNAL_COSTS_TOKEN")}`).digest("hex")], ["erw_view", "internal"]]) await h.send("Network.setCookie", { name, value, url: "http://localhost:3985" });
  for (const width of [1440, 1280, 820, 390]) {
    await h.send("Emulation.setDeviceMetricsOverride", { width, height: 900, deviceScaleFactor: 1, mobile: width < 500 });
    await h.go("http://localhost:3985/design/front"); await h.wait("!!document.querySelector('.front')", 20000, "the page"); await sleep(2500);
    const { lines, out } = await h.evaluate(FIND); console.log(`${width}: ${lines} lines of words, ${out.length} printed over`); out.slice(0, 8).forEach((x) => console.log(`  ${x}`)); if (out.length || lines < 200) process.exitCode = 1;
  }
});
