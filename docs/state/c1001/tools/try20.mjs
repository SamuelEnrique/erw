// Chain 1001, pass 20: four behaviors tried, a finger at 390, a mouse and the keys at 1280. Run from the repository root: node docs/state/c1001/tools/try20.mjs
import { createHash } from "node:crypto";
import { withBrowser, sleep, env } from "../../../../site/scripts/browser.mjs";
let bad = 0; const say = (w, ok, got) => { if (!ok) bad += 1; console.log(`${ok ? "ok  " : "FAIL"} ${w}: ${String(got).replace(/\s+/g, " ").slice(0, 420)}`); };
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  for (const [name, value] of [["erw_internal", createHash("sha256").update(`erw-internal-view:${env("INTERNAL_COSTS_TOKEN")}`).digest("hex")], ["erw_view", "internal"]]) await h.send("Network.setCookie", { name, value, url: "http://localhost:3985" });
  const load = async (w, H, m) => { await h.send("Emulation.setTouchEmulationEnabled", { enabled: m, maxTouchPoints: 1 }); await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: H, deviceScaleFactor: 1, mobile: m }); await h.go("http://localhost:3985/design/front"); await h.wait("!!document.querySelector('.front')", 20000, "the page"); await sleep(1800); };
  const mid = (q) => h.evaluate(`(() => { const e = document.querySelector(${JSON.stringify(q)}); e.scrollIntoView({ block: 'center', behavior: 'instant' }); const b = e.getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2]; })()`);
  const text = (q) => h.evaluate(`document.querySelector(${JSON.stringify(q)})?.innerText ?? ""`);
  const t = (type, pts) => h.send("Input.dispatchTouchEvent", { type, touchPoints: pts.map(([x, y]) => ({ x, y })) });
  const key = async (k) => { await h.send("Input.dispatchKeyEvent", { type: "keyDown", key: k, code: k }); await h.send("Input.dispatchKeyEvent", { type: "keyUp", key: k, code: k }); await sleep(150); };
  await load(390, 844, true);
  { const [x, y] = await mid('.f-name[data-r="TEX"]'); await t("touchStart", [[x, y]]); await t("touchEnd", []); await sleep(500); const a = await text(".f-tip");
    const b = await h.evaluate("(() => { const e = document.querySelector('.f-demand .f-track'); e.scrollIntoView({ block: 'center', behavior: 'instant' }); const b = e.getBoundingClientRect(); return [b.left, b.top + b.height / 2, b.width]; })()");
    await t("touchStart", [[b[0] + b[2] * 0.3, b[1]]]); for (const f of [0.35, 0.45, 0.55, 0.65]) { await t("touchMove", [[b[0] + b[2] * f, b[1]]]); await sleep(60); } await t("touchEnd", []); await sleep(500); const c = await text(".f-tip");
    say("a chosen region stays through a drag of the week", /Texas/.test(a) && /Texas/.test(c) && a !== c, `${a} | ${c}`);
    const q = await h.evaluate("(() => { const e = document.querySelector('.f-play'); e.scrollIntoView({ block: 'center', behavior: 'instant' }); const b = e.getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2]; })()"); await t("touchStart", [q]); await t("touchEnd", []); await sleep(1500); const d = await text(".f-tip"); say("and through Play", /Texas/.test(d) && d !== c, d); }
  await load(1280, 900, false);
  { const hgt = () => h.evaluate("(() => [...document.querySelectorAll('.f-board li')].slice(0, 3).map((e) => e.getBoundingClientRect().height).join())()"); const a = await hgt(); const out = [];
    for (const i of [1, 2, 3]) { const [x, y] = await mid(`.f-board li:nth-child(${i})`); await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x: x - 2, y }); await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y }); await sleep(250); out.push(await hgt()); } say("an open power cell keeps its height at 1280", out.every((o) => o === a), `${a} | ${out.join(" | ")}`); }
  { await h.evaluate("(() => { const c = document.querySelectorAll('.f-cells')[1]; c.scrollIntoView({ block: 'center', behavior: 'instant' }); c.focus(); return true; })()"); await key("ArrowRight"); const a = await text(".f-read"); await key("PageDown"); const b = await text(".f-read"); await key("Home"); const c = await text(".f-read"); await key("End"); const d = await text(".f-read"); say("the keys on the northern Plains' strip", /1,176/.test(a) && /16\sOctober/.test(b) && /1\sDecember 2025/.test(c) && /30\sNovember 2026/.test(d), [a, b, c, d].join(" | ")); }
});
process.exitCode = bad ? 1 : 0;
