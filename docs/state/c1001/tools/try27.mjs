// Chain 1001, pass 27: the most of a flow that has turned, and a figure on the map that lets the pointer through, at 1440. Run from the repository root: node docs/state/c1001/tools/try27.mjs
import { createHash } from "node:crypto";
import { withBrowser, sleep, env } from "../../../../site/scripts/browser.mjs";
let bad = 0; const say = (w, ok, got) => { if (!ok) bad += 1; console.log(`${ok ? "ok  " : "FAIL"} ${w}: ${String(got).replace(/\s+/g, " ").slice(0, 300)}`); };
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  for (const [name, value] of [["erw_internal", createHash("sha256").update(`erw-internal-view:${env("INTERNAL_COSTS_TOKEN")}`).digest("hex")], ["erw_view", "internal"]]) await h.send("Network.setCookie", { name, value, url: "http://localhost:3985" });
  await h.send("Emulation.setDeviceMetricsOverride", { width: 1440, height: 1100, deviceScaleFactor: 1, mobile: false });
  await h.go("http://localhost:3985/design/front"); await h.wait("!!document.querySelector('.front')", 20000, "the page"); await sleep(1800);
  const box = (q) => h.evaluate(`(() => { const e = document.querySelector(${JSON.stringify(q)}); e.scrollIntoView({ block: 'center', behavior: 'instant' }); const b = e.getBoundingClientRect(); return [b.x, b.y, b.width, b.height]; })()`);
  const text = (q) => h.evaluate(`document.querySelector(${JSON.stringify(q)})?.innerText ?? ""`), mouse = (type, x, y, more = {}) => h.send("Input.dispatchMouseEvent", { type, x, y, ...more });
  const week = JSON.parse((await import("node:fs")).readFileSync("site/data/design1001/week.json", "utf8")), l = week.links.find((q) => q.a === "MIDA" && q.b === "MIDW"), k = l.mw.findIndex((v) => v < 0), most = Math.round(-Math.min(...l.mw)).toLocaleString("en-US");
  const mid = (q) => h.evaluate(`(() => { const e = document.querySelector(${JSON.stringify(q)}), p = e.getPointAtLength(e.getTotalLength() * 0.3).matrixTransform(e.getScreenCTM()); return [p.x, p.y]; })()`);
  { const [x, y, w, H] = await box(".f-track"), at = [x + (w * k) / (l.mw.length - 1), y + H / 2]; await mouse("mousePressed", ...at, { button: "left", clickCount: 1 }); await mouse("mouseReleased", ...at, { button: "left", clickCount: 1 }); await sleep(400); await box(".f-map"); const p = await mid('.m-hit[data-l="MIDA-MIDW"]'); await mouse("mouseMoved", ...p); await sleep(400); const got = await text(".f-tip"); say(`a turned flow gives its own most (${most})`, got.startsWith("Midwest to Mid-Atlantic") && got.includes(`${most} MW at`), got || "no note"); }
  { const all = await h.evaluate("[...document.querySelectorAll('.m-say')].map((e) => { const b = e.getBoundingClientRect(), q = document.elementFromPoint(b.x + b.width / 2, b.y + b.height / 2); return [e.textContent, q ? q.getAttribute('class') ?? q.tagName : 'none']; })"); say("no figure on the map stops the pointer", all.length > 0 && all.every(([, c]) => !/m-say/.test(c)), JSON.stringify(all)); }
});
process.exitCode = bad ? 1 : 0;
