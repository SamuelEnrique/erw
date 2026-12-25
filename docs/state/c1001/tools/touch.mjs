// Chain 1001 (session 43000): the front page's answers, tried as a reader tries them: a mouse and the keyboard at 1440, a finger at 390.
//
//   node docs/state/c1001/tools/touch.mjs <out folder>
//
// Each trial says what it did and what the page answered; a trial with no answer is a fault and the exit code is 1.
import fs from "node:fs";
import path from "node:path";
import { createHash } from "node:crypto";
import { fileURLToPath, pathToFileURL } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const { withBrowser, sleep, env } = await import(pathToFileURL(path.resolve(here, "..", "..", "..", "..", "site", "scripts", "browser.mjs")).href);
const out = path.resolve(process.argv[2]), URL0 = "http://localhost:3985/design/front"; fs.mkdirSync(out, { recursive: true });
let bad = 0;
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  for (const [name, value] of [["erw_internal", createHash("sha256").update(`erw-internal-view:${env("INTERNAL_COSTS_TOKEN")}`).digest("hex")], ["erw_view", "internal"]]) await h.send("Network.setCookie", { name, value, url: "http://localhost:3985" });
  await h.send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: "reduce" }] });   // the hour stands, so an answer can be compared
  const say = (what, ok, got) => { if (!ok) bad += 1; console.log(`${ok ? "ok  " : "FAIL"} ${what}: ${String(got).replace(/\s+/g, " ").slice(0, 170)}`); };
  const text = (q) => h.evaluate(`document.querySelector(${JSON.stringify(q)})?.innerText ?? ""`);
  const mid = (q) => h.evaluate(`(() => { const e = document.querySelector(${JSON.stringify(q)}); e.scrollIntoView({ block: 'center', behavior: 'instant' }); const b = e.getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2]; })()`);
  const shot = async (n) => fs.writeFileSync(path.join(out, n), Buffer.from((await h.send("Page.captureScreenshot", { format: "png" })).data, "base64"));
  const mouse = async (x, y) => { await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x: x - 3, y: y - 3 }); await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y }); await sleep(180); };
  const key = async (k) => { await h.send("Input.dispatchKeyEvent", { type: "keyDown", key: k, code: k }); await h.send("Input.dispatchKeyEvent", { type: "keyUp", key: k, code: k }); await sleep(120); };
  const load = async (w, H) => { await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: H, deviceScaleFactor: 1, mobile: w < 600 }); await h.go(URL0); await h.wait("!!document.querySelector('.front')", 20000, "the page"); await sleep(1500); };

  await load(1440, 900);
  { const [x, y] = await mid('a[aria-label^="California"]'); await mouse(x, y); const t = await text(".f-tip"); say("hover California", /GW in use/.test(t) && /net/.test(t), t); await shot("hover_region.png");
    say("its page", (await h.evaluate(`document.querySelector('a[aria-label^="California"]').getAttribute('href')`)) === "/grid?region=CAL", await h.evaluate(`document.querySelector('a[aria-label^="California"]').href`)); }
  { const p = await h.evaluate(`(() => { const e = document.querySelector('[data-l="CAL-SW"]'), q = e.getPointAtLength(e.getTotalLength() / 2), m = e.getScreenCTM(); return [q.x * m.a + m.e, q.y * m.d + m.f]; })()`); await mouse(p[0], p[1]); const t = await text(".f-tip"); say("hover the line", / to /.test(t) && /MW on average/.test(t), t); await shot("hover_line.png"); }
  { await mouse(5, 5); const p = await h.evaluate("(() => { const m = document.querySelector('[data-g=\"NW\"]').getScreenCTM(); return [260 * m.a + m.e, 70 * m.d + m.f]; })()"); await mouse(p[0], p[1]); const t = await text(".f-tip"); say("hover a region's empty ground", /Northwest/.test(t), t); await shot("hover_ground.png"); }
  { await mouse(5, 5); const a = await text(".f-now"); await h.evaluate("document.querySelector('.f-play').focus()"); await key("ArrowRight"); const b = await text(".f-now"); say("arrow key on the panel", a !== b, `${a} then ${b}`); await h.evaluate("document.querySelector('.f-avg').click()"); await sleep(150); const c = await text(".f-now"); say("back to the average", c === a, c); }
  { const [x, y] = await mid('[data-pair]'); await mouse(x, y); const t = await text(".f-tip"); say("hover a ranked exchange", /MW on average/.test(t), t); await mouse(5, 5); }
  { const held = await h.evaluate("[...document.querySelectorAll('.front a[href]')].map((e) => e.getAttribute('href')).filter((u) => /miso|pjm|nyiso|isone/i.test(u)).join(' ')"); say("no link to a held grid", held === "", held || "none"); }
  { const [x, y] = await mid(".f-board li:nth-child(3) .b-value"); await mouse(x, y); const t = await text(".f-board li:nth-child(3)"); say("hover a price", /last 60 days/.test(t), t); await shot("hover_price.png");
    const [p, q] = await mid(".f-board li:nth-child(3) .f-spark"); await mouse(p, q); const u = await text(".f-board li:nth-child(3)"); say("hover its line", /7-day (mean )?[\d.,]+, \d+/.test(u) && !/last 60 days/.test(u), u); await shot("hover_day.png"); }
  { const [x, y] = await mid(".f-strip:nth-of-type(2) .f-cells"); const a = await text(".f-read"); await mouse(x + 40, y); const b = await text(".f-read"); say("hover the year", a !== b, b); await shot("hover_year.png"); }
  { const [x, y] = await mid(".f-stack"); await mouse(x, y); const t = await text(".f-day table caption"); say("hover the day", /to/.test(t), t); }

  await h.send("Emulation.setTouchEmulationEnabled", { enabled: true }); await load(390, 844);
  const tap = async (x, y) => { await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x, y }] }); await sleep(60); await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] }); await sleep(700); };
  { const [x, y] = await mid('a[aria-label^="Northwest"]'); await tap(x, y);
    const r = await h.evaluate("(() => { const e = document.querySelector('.f-tip'); return e ? [e.scrollHeight - e.clientHeight, e.textContent] : [99, 'none']; })()");
    say("tap Northwest, the whole note shows", r[0] <= 1 && r[1].includes("From "), r[1]); await shot("tap_northwest.png"); }
  { const [x, y] = await mid('a[aria-label^="Texas"]'); await tap(x, y); const t = await text(".f-tip"); say("tap Texas", /GW in use/.test(t), t); say("the page stayed", (await h.evaluate("location.pathname")) === "/design/front", await h.evaluate("location.pathname")); await shot("tap_region.png"); }
  { const p = await h.evaluate("(() => { const e = document.querySelector('[data-l=\"CAL-SW\"]'), q = e.getPointAtLength(e.getTotalLength() / 2), m = e.getScreenCTM(); return [q.x * m.a + m.e, q.y * m.d + m.f]; })()"); await tap(p[0], p[1]); const t = await text(".f-tip"); say("tap the line", /MW (this hour|on average)/.test(t), t);
    const a = await text(".f-now"); await h.evaluate("document.querySelector('.f-play').click()"); await sleep(1500); say("play after a line was tapped", a !== (await text(".f-now")), `${a} then ${await text(".f-now")}`); }
  { const [x, y] = await mid(".f-board li:nth-child(6)"); await tap(x, y); const t = await text(".f-board li:nth-child(6)"); say("tap a price", /last 60 days/.test(t), t); await shot("tap_price.png"); }
  { const [x, y] = await mid(".f-strip:nth-of-type(2) .f-cells"); const a = await text(".f-read"); await tap(x, y); const b = await text(".f-read"); say("tap the year", a !== b, b); }
  for (const [how, dx, dy] of [["down the page", 0, -30], ["along the chart", 25, 0]]) { const [x, y] = await mid(".f-stack"); const said = () => h.evaluate("document.querySelector('.f-day caption').textContent");
    await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x, y }] }); for (let i = 1; i <= 4; i += 1) { await sleep(40); await h.send("Input.dispatchTouchEvent", { type: "touchMove", touchPoints: [{ x: x + i * dx, y: y + i * dy }] }); }
    await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] }); await sleep(500); const c = await said(); say("a finger " + how, dy ? c === "The whole day" : c !== "The whole day", c); }
  { const a = await h.evaluate("(() => { const b = document.querySelector('.f-avg'); if (b) b.click(); return true; })()"); await sleep(300); const [x, y] = await mid(".f-play"); await tap(x, y); await sleep(900); await tap(x, y); await sleep(500); const c = await text(".f-now"); say("a second tap in the same place pauses, and keeps the hour", !/average/.test(c) && /Play/.test(await text(".f-play")), c); }
  { const [x, y] = await mid('.f-name[data-r="NW"]'); await tap(x, y); await sleep(500); const to = await h.evaluate("(() => { const a = document.querySelector('.f-tip .t-tap'); if (!a) return 'none'; const b = a.getBoundingClientRect(), q = document.elementFromPoint(b.left + b.width / 2, b.top + b.height / 2); return q === a ? a.getAttribute('href') : 'covered by ' + (q ? q.className : 'nothing'); })()"); say("the note's own link can be tapped", /^\/grid/.test(to), to); await tap(5, 5); await sleep(300); }
  { const back = await h.evaluate("(() => { const b = document.querySelector('.f-avg'); if (b) b.click(); return !!b; })()"); await sleep(400); const [x, y] = await mid(".f-track");
    await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x, y }] }); for (let i = 1; i <= 4; i += 1) { await sleep(40); await h.send("Input.dispatchTouchEvent", { type: "touchMove", touchPoints: [{ x, y: y - 30 * i }] }); }
    await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] }); await sleep(500); const c = await text(".f-now"); say("a finger down the page, over the week", /average/.test(c), `${c} (back pressed: ${back})`); }
  { const [x, y] = await mid(".f-track"); const a = await text(".f-now"); await tap(x + 60, y); say("tap the week", a !== (await text(".f-now")), await text(".f-now")); }
  if (h.errors?.length) { bad += 1; console.log("page errors:", [...new Set(h.errors)].slice(0, 4).join("\n")); }
  return 0;
}, { width: 1440, height: 900 });
process.exitCode = bad ? 1 : 0; setTimeout(() => process.exit(process.exitCode), 600);
