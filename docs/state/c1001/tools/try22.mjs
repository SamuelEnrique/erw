// Chain 1001, pass 22: two answers to a finger at 390, tried. Run from the repository root: node docs/state/c1001/tools/try22.mjs
import { createHash } from "node:crypto";
import { withBrowser, sleep, env } from "../../../../site/scripts/browser.mjs";
let bad = 0; const say = (w, ok, got) => { if (!ok) bad += 1; console.log(`${ok ? "ok  " : "FAIL"} ${w}: ${String(got).replace(/\s+/g, " ").slice(0, 300)}`); };
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  for (const [name, value] of [["erw_internal", createHash("sha256").update(`erw-internal-view:${env("INTERNAL_COSTS_TOKEN")}`).digest("hex")], ["erw_view", "internal"]]) await h.send("Network.setCookie", { name, value, url: "http://localhost:3985" });
  await h.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 1 }); await h.send("Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 1, mobile: true });
  await h.go("http://localhost:3985/design/front"); await h.wait("!!document.querySelector('.front')", 20000, "the page"); await sleep(1800);
  const box = (q) => h.evaluate(`(() => { const e = document.querySelector(${JSON.stringify(q)}); e.scrollIntoView({ block: 'center', behavior: 'instant' }); const b = e.getBoundingClientRect(); return [b.x, b.y, b.width, b.height]; })()`);
  const text = (q) => h.evaluate(`document.querySelector(${JSON.stringify(q)})?.innerText ?? ""`), t = (type, pts) => h.send("Input.dispatchTouchEvent", { type, touchPoints: pts.map(([x, y]) => ({ x, y })) });
  { const [x, y, w, H] = await box('.f-name[data-r="TEX"]'), p = [x + w / 2, y + H / 2], tap = async () => { await t("touchStart", [p]); await t("touchEnd", []); await sleep(900); }; await tap(); const a = await text(".f-tip"); await tap(); const b = await text(".f-tip"), at = await h.evaluate("location.pathname"); say("a second tap closes the note and stays on the page", /Texas/.test(a) && !/Texas/.test(b) && at === "/design/front", `${a} | ${b || "no note"} | ${at}`); }
  { const [x, y, w, H] = await box(".f-strip .f-cells"), y0 = y + H * 0.2, x0 = x + w * 0.3; await t("touchStart", [[x0, y0]]); const said = []; for (const [dx, dy] of [[12, 0], [24, 2], [26, 40], [27, 70]]) { await t("touchMove", [[x0 + dx, y0 + dy]]); await sleep(120); said.push(await text(".f-read")); } await t("touchEnd", []); say("a drag along the strip may go down it", new Set(said).size === 4, said.join(" | ")); }
});
process.exitCode = bad ? 1 : 0;
