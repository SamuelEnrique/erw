// Energy Research Warehouse (ERW), chain 985 (session 33015): plays the two battery directions at 390 px with touch events, as a finger does.
//   node docs/state/c985/tools/play_test.mjs     exit 0 when every line holds
import path from "node:path"; import { fileURLToPath, pathToFileURL } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url)), { withBrowser, sleep } = await import(pathToFileURL(path.resolve(here, "..", "..", "..", "..", "site", "scripts", "browser.mjs")).href);
let bad = 0; const say = (ok, s) => { if (!ok) bad += 1; console.log(ok ? "ok  " : "FAIL", s); };
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*"] });
  await h.send("Emulation.setDeviceMetricsOverride", { width: 390, height: 664, deviceScaleFactor: 1, mobile: true }); await h.send("Emulation.setTouchEmulationEnabled", { enabled: true });
  const where = (label) => h.evaluate(`(() => { const b = [...document.querySelectorAll('[data-design] button')].find((e) => e.textContent.trim() === ${JSON.stringify(label)}); if (!b) return null; const r = b.getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2, top: r.top, bottom: r.bottom }; })()`);
  const at = async (p) => { await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x: p.x, y: p.y }] }); await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] }); await sleep(120); };
  const tap = async (label) => { let p = await where(label); if (!p) { say(false, `no button "${label}"`); return null; } if (p.top < 0 || p.bottom > 664) { await h.evaluate(`window.scrollBy(0, ${p.y - 400})`); await sleep(150); p = await where(label); } await at(p); return p; };
  const head = () => h.evaluate("document.querySelector('[data-design] .font-serif.leading-snug').textContent");
  await h.go("http://localhost:3985/design/play-a"); await sleep(1500); say(/perfect battery has made/.test(await head()), "A: the perfect battery starts by itself: " + (await head()));
  await tap("Play this day"); await sleep(300); const b = await where("Buy"), s = await where("Sell"), chart = await h.evaluate("(() => { const r = document.querySelector('[data-design] [role=img]').getBoundingClientRect(); return { top: r.top, bottom: r.bottom }; })()");
  say(s.bottom <= 664 && b.top >= 0 && chart.top >= 0, `A: chart and buttons in one screen of 664 px while the clock runs: chart from ${Math.round(chart.top)}, buttons to ${Math.round(s.bottom)}`);
  await tap("Buy"); await sleep(2500); const full = await h.evaluate("document.querySelector('[data-design] [role=img][aria-label*=\"percent full\"]').getAttribute('aria-label')"); say(Number(/(\d+) percent/.exec(full)[1]) > 50, "A: buying fills it: " + full);
  const money = async () => { const m = /made (-?)\$(\d+\.\d\d)/.exec(await head()); return m ? Number(m[1] + m[2]) : NaN; }, before = await money();
  await tap("Sell"); await sleep(2500); const after = await money(); say(after > before, `A: selling raises the score: ${before} to ${after}`);
  await h.go("http://localhost:3985/design/play-b"); await sleep(1500); await tap("Clear it and try"); say(/make \$0\.00/.test(await head()), "B: cleared: " + (await head()));
  // the best plan of the day, tapped in: wait to buy is one tap, wait to sell is two
  const { default: fs } = await import("node:fs"), day = JSON.parse(fs.readFileSync(path.resolve(here, "..", "..", "..", "..", "site", "data", "design985", "play.json"), "utf8")).days.find((d) => d.slug === "caiso-duck");
  for (const [k, a] of day.eight.plan.entries()) for (let n = 0; n < (a === 1 ? 1 : a === -1 ? 2 : 0); n += 1) await at(await h.evaluate(`(() => { const r = [...document.querySelectorAll('[data-design] button[aria-label]')][${k}].getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2 }; })()`));
  say(/That is the best there is/.test(await head()), "B: the best plan is known when it is found: " + (await head()));
  await tap("Show the best"); await sleep(600); say(/being filled in/.test(await head()), "B: it shows the best again: " + (await head()));
});
process.exitCode = bad ? 1 : 0;
