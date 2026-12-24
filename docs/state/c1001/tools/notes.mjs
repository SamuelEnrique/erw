// Chain 1001 (session 43000): the map's note, tried at every region and every line at 1440, 1280 and 820: which names or figures it covers.
//
//   node docs/state/c1001/tools/notes.mjs <out folder>
//
// Prints each note that covers more than 40 square pixels of a name, and what the development tool's badge says. Exit 1 if any note does.
import fs from "node:fs";
import path from "node:path";
import { createHash } from "node:crypto";
import { fileURLToPath, pathToFileURL } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const { withBrowser, sleep, env } = await import(pathToFileURL(path.resolve(here, "..", "..", "..", "..", "site", "scripts", "browser.mjs")).href);
const out = path.resolve(process.argv[2]), URL0 = "http://localhost:3985/design/front"; fs.mkdirSync(out, { recursive: true });
let bad = 0, tried = 0;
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
  const over = `(() => { const t = document.querySelector('.f-tip'); if (!t) return 'none'; const b = t.getBoundingClientRect(), p = t.parentElement.getBoundingClientRect(), hit = [...document.querySelectorAll('.f-name, .m-say, .m-land')].map((e) => { const r = e.getBoundingClientRect(); return [e.textContent, Math.round(Math.max(0, Math.min(b.right, r.right) - Math.max(b.left, r.left)) * Math.max(0, Math.min(b.bottom, r.bottom) - Math.max(b.top, r.top)))]; }).filter((q) => q[1] > 40); return JSON.stringify([t.querySelector('b').textContent, hit, b.left < p.left - 2 || b.right > p.right + 2 ? 'past the side' : '']); })()`;
  for (const w of [1440, 1280, 820]) {
    await load(w, 900);
    const spots = await h.evaluate(`(() => { document.querySelector('.f-marks').scrollIntoView({ block: 'center', behavior: 'instant' }); return [...document.querySelectorAll('.f-hit')].map((e) => { const b = e.getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2]; }).concat([...document.querySelectorAll('[data-l]')].map((e) => { const q = e.getPointAtLength(e.getTotalLength() / 2), m = e.getScreenCTM(); return [q.x * m.a + m.e, q.y * m.d + m.f]; })); })()`);
    for (const [x, y] of spots) { await mouse(2, 2); await mouse(x, y); const got = await h.evaluate(over); tried += 1; if (got === "none") { console.log(w, "no note at", Math.round(x), Math.round(y)); continue; } const [head, hit, side] = JSON.parse(got); if (hit.length || side) { bad += 1; console.log(w, head, JSON.stringify(hit), side); } }
  }
  console.log("the badge:", await h.evaluate(`(() => { const p = document.querySelector('nextjs-portal'); const b = p?.shadowRoot?.querySelector('[data-issues-open], [data-issues] button'); b?.click(); return ''; })()`));
  await sleep(700);
  console.log(String(await h.evaluate(`(document.querySelector('nextjs-portal')?.shadowRoot?.querySelector('[role=dialog], [data-nextjs-dialog]')?.innerText ?? 'no dialog').slice(0, 900)`)));
  console.log(`tried ${tried}, covering ${bad}`);
}, { });
process.exitCode = bad ? 1 : 0;
