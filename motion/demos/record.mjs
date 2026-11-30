// Energy Research Warehouse (ERW), session 11801 (chain 790): a ten-second demo is a recording of the real page.
//
//   node motion/demos/record.mjs <demo> <frames folder> [--base https://erw-flame.vercel.app]
//
// Opens the production page as Samuel sees it signed in (site/scripts/browser.mjs, the machine's own Chrome), and takes
// 300 pictures of it, one a thirtieth of a second of the script: the page's scroll and the pointer move by the script
// below, the pointer's moves and clicks are real input (Input.dispatchMouseEvent), and each picture is the page's own
// screen at that moment. A picture is taken only when the page has drawn, so the page is never caught half drawn and its
// waiting time is not shown: that is the one thing a recording leaves out, and the review page says it.
// Drawn on top: the pointer, and nothing else. No text of the page is changed, hidden or typed over.
//
// The viewport is 720 x 720 at 1.5 (1080 x 1080 px), so that the page's own words can be read on a phone. A demo with a
// camera (demo.cam, session 11808, Samuel's ruling of 30 November) is taken at its own viewport and a higher pixel ratio,
// whole, and each frame's square of the page is written in cams.json: compose.mjs cuts it out of the recording, so a zoom
// is a real zoom of the recording and nothing is drawn again.
// Writes <frames folder>/f0000.png ... and <frames folder>/seen.json: the words the page showed at each beat.
import fs from "node:fs";
import path from "node:path";
import { withBrowser, sleep } from "../../site/scripts/browser.mjs";
import { DEMOS } from "./demos.mjs";

const [name, outDir, ...more] = process.argv.slice(2);
const base = more.includes("--base") ? more[more.indexOf("--base") + 1] : "https://erw-flame.vercel.app";
const only = more.includes("--only") ? more[more.indexOf("--only") + 1].split(",").map(Number) : null; // frames to look at
const demo = DEMOS[name];
if (!demo) throw new Error(`no demo named ${name}: ${Object.keys(DEMOS).join(", ")}`);
fs.mkdirSync(outDir, { recursive: true });

const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
const FRAMES = demo.frames ?? 300;

const POINTER = `(() => { const d = document.createElement('div'); d.id = 'erw-demo-pointer';
  d.style.cssText = 'position:fixed;left:0;top:0;width:26px;height:34px;pointer-events:none;z-index:2147483647;transform:translate(-100px,-100px)';
  d.innerHTML = '<svg width="26" height="34" viewBox="0 0 26 34"><path d="M2 2 L2 26 L8.2 20.6 L12.4 30.6 L17 28.6 L12.8 18.8 L21 18 Z" fill="#2E2D29" stroke="#FFFFFF" stroke-width="2" stroke-linejoin="round"/></svg>';
  document.body.appendChild(d); })()`;

// The page's own moving parts (the arrows of the network, its Play button) run by the page's clock, and a picture takes
// longer than a thirtieth of a second, so their speed in the film would be wrong. CLOCK holds the page's clock still while a
// picture is taken and moves it by exactly one thirtieth of a second before the next: what moves, moves at the page's own speed.
const CLOCK = `(() => {
  const real = { raf: window.requestAnimationFrame.bind(window), caf: window.cancelAnimationFrame.bind(window), now: performance.now.bind(performance),
    date: Date.now.bind(Date), st: window.setTimeout.bind(window), ct: window.clearTimeout.bind(window), si: window.setInterval.bind(window), ci: window.clearInterval.bind(window) };
  let on = false, t = 0, d0 = 0, t0 = 0, id = 1e9, rafs = new Map(), timers = new Map();
  const held = (f, ms, again, a) => { id += 1; timers.set(id, { at: t + Math.max(0, ms || 0), ms: Math.max(1, ms || 0), f, again, a }); return id; };
  performance.now = () => (on ? t : real.now());
  Date.now = () => (on ? Math.round(d0 + (t - t0)) : real.date());
  window.requestAnimationFrame = (f) => { if (!on) return real.raf(f); id += 1; rafs.set(id, f); return id; };
  window.cancelAnimationFrame = (i) => { if (!rafs.delete(i)) real.caf(i); };
  window.setTimeout = (f, ms, ...a) => (on && ms > 20 ? held(f, ms, false, a) : real.st(f, ms, ...a));
  window.setInterval = (f, ms, ...a) => (on ? held(f, ms, true, a) : real.si(f, ms, ...a));
  window.clearTimeout = (i) => { if (!timers.delete(i)) real.ct(i); };
  window.clearInterval = (i) => { if (!timers.delete(i)) real.ci(i); };
  window.__erwClock = { real, start() { t = t0 = real.now(); d0 = real.date(); on = true; },
    tick(ms) { t += ms;
      for (const [i, x] of [...timers]) { if (x.at <= t && timers.has(i)) { if (x.again) x.at += x.ms; else timers.delete(i); x.f(...x.a); } }
      const q = rafs; rafs = new Map(); for (const f of q.values()) f(t);
      for (const a of document.getAnimations()) { if (a.__erw === undefined) { a.__erw = Number(a.currentTime) || 0; a.pause(); } a.__erw += ms; a.currentTime = a.__erw; } } };
})()`;

// The page asks the server for its new figures when an assumption changes, and answers in about a second. The recorder takes
// about a second for three pictures, so without care the answer would be on the screen a tenth of a second of the film after
// the click. HOLD keeps the page's own question back from the frame demo.hold names (from) to the frame it names (release),
// about the second it takes; the answer is the server's, nothing of it is changed.
const HOLD = `(() => { const rf = window.fetch; window.__erwHold = null; window.fetch = (...a) => { const u = String(a[0] && a[0].url || a[0]);
  return window.__erwHold && u.includes('_rsc=') ? window.__erwHold.then(() => rf(...a)) : rf(...a); }; })()`;

await withBrowser(async (b) => {
  // --session FILE: the internal view is opened once and its cookies kept in FILE (outside the repository), as a reader's browser
  // keeps them, so that one take after another does not open the door again (it counts openings, lib/guard.ts)
  const kept = more.includes("--session") ? more[more.indexOf("--session") + 1] : null;
  if (kept && fs.existsSync(kept)) await b.send("Network.setCookies", { cookies: JSON.parse(fs.readFileSync(kept, "utf-8")) });
  else {
    await b.unlock(base);
    if (kept) fs.writeFileSync(kept, JSON.stringify((await b.send("Network.getAllCookies")).cookies.filter((c) => c.name.startsWith("erw_")).map(({ name, value, domain, path: at, expires, httpOnly, secure, sameSite }) => ({ name, value, domain, path: at, expires, httpOnly, secure, sameSite }))));
  }
  if (demo.clock) await b.send("Page.addScriptToEvaluateOnNewDocument", { source: CLOCK });
  const [VW, VH, DSF] = demo.viewport ?? [720, 720, 1.5];
  await b.send("Emulation.setDeviceMetricsOverride", { width: VW, height: VH, deviceScaleFactor: DSF, mobile: false });
  await b.send("Emulation.setScrollbarsHidden", { hidden: true });
  const t0 = Date.now();
  await b.go(base + demo.url);
  const loaded = Date.now() - t0;
  if (demo.ready) await b.wait(demo.ready, 60000, "the page's own content");
  await sleep(demo.settle ?? 3000);
  await b.evaluate("document.fonts.ready.then(() => true)");
  for (const js of demo.before ?? []) { await b.evaluate(js); await sleep(1500); }
  await b.evaluate(POINTER);
  if (demo.hold) await b.evaluate(HOLD);
  if (demo.clock) await b.evaluate("new Promise((r) => requestAnimationFrame(() => { window.__erwClock.start(); r(true); }))");

  // where a key frame points: { at: [x, y] } in the viewport, or { el: "js expression of an element", dx, dy } (a
  // fraction of the element's box), read again at every frame, so a moving page keeps its target under the pointer
  const place = async (p) => {
    if (p.at) return p.at;
    const r = await b.evaluate(`(() => { const e = ${p.el}; if (!e) return null; const r = e.getBoundingClientRect(); return [r.left + r.width * ${p.dx ?? 0.5}, r.top + r.height * ${p.dy ?? 0.5}]; })()`);
    if (!r) throw new Error(`no element for ${p.el}`);
    return r;
  };
  const yOf = async (s) => (typeof s === "number" ? s : await b.evaluate(`(() => { const e = ${s.el}; return e.getBoundingClientRect().top + scrollY - ${s.top ?? 20}; })()`));
  const between = (list, f) => {
    let i = 0;
    while (i + 1 < list.length && list[i + 1].f <= f) i += 1;
    const a = list[i], c = list[Math.min(i + 1, list.length - 1)];
    const t = c.f === a.f ? 1 : Math.min(1, Math.max(0, (f - a.f) / (c.f - a.f)));
    return [a, c, ease(t)];
  };
  // the camera: key frames of a square of the page, { f, w, x, y } in document pixels, x and y a number or { el, off } (the
  // element's left or top edge less off)
  const edge = async (v, side) => (typeof v === "number" ? v : await b.evaluate(`(() => { const e = ${v.el}; if (!e) return null; const r = e.getBoundingClientRect(); return ${side === "x" ? "r.left + scrollX" : "r.top + scrollY"} - ${v.off ?? 0}; })()`));
  const square = async (k) => { const x = await edge(k.x, "x"), y = await edge(k.y, "y"); if (x === null || y === null) throw new Error(`the camera at frame ${k.f} has no element`); return [x, y, k.w]; };
  const cams = [];
  const seen = [];
  let last = null, down = null;
  for (let f = 0; f < FRAMES; f += 1) {
    for (const j of demo.run ?? []) if (j.f === f) {
      if (j.go) { await b.go(base + j.go); if (j.ready) await b.wait(j.ready, 60000, j.go); await b.evaluate("document.fonts.ready.then(() => true)"); await b.evaluate(POINTER); }
      if (j.js) await b.evaluate(j.js);
      if (j.then) await b.wait(j.then, 60000, j.then);
      await sleep(j.settle ?? 300);
      if (j.go && demo.hold) await b.evaluate(HOLD);
      if (j.go && demo.clock) await b.evaluate("new Promise((r) => requestAnimationFrame(() => { window.__erwClock.start(); r(true); }))");
    }
    if (demo.cam) {
      const [ca, cb, ct] = between(demo.cam, f);
      const s0 = await square(ca), s1 = await square(cb);
      const w = s0[2] * Math.pow(s1[2] / s0[2], ct), q = s1[2] === s0[2] ? ct : (w - s0[2]) / (s1[2] - s0[2]);
      const x = s0[0] + (s1[0] - s0[0]) * q, y = s0[1] + (s1[1] - s0[1]) * q;
      const at = await b.evaluate(`(window.scrollTo({ top: ${Math.max(0, Math.floor(y))}, behavior: 'instant' }), scrollY)`);
      cams.push([x, y - at, w]);
    } else {
      const [sa, sb, st] = between(demo.scroll, f);
      const y0 = await yOf(sa.y), y1 = await yOf(sb.y);
      await b.evaluate(`window.scrollTo({ top: ${Math.round((y0 + (y1 - y0) * st) * 2) / 2}, behavior: 'instant' })`);
    }
    const [pa, pb, pt] = between(demo.pointer, f);
    const p0 = await place(pa), p1 = await place(pb);
    const x = p0[0] + (p1[0] - p0[0]) * pt, y = p0[1] + (p1[1] - p0[1]) * pt;
    const held = (demo.drags ?? []).some((d) => f > d.from && f <= d.to);
    await b.send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y, button: held ? "left" : "none", buttons: held ? 1 : 0 });
    for (const d of demo.drags ?? []) {
      if (f === d.from) await b.send("Input.dispatchMouseEvent", { type: "mousePressed", x, y, button: "left", clickCount: 1 });
      if (f === d.to) await b.send("Input.dispatchMouseEvent", { type: "mouseReleased", x, y, button: "left", clickCount: 1 });
    }
    await b.evaluate(`document.getElementById('erw-demo-pointer') || (${POINTER}); document.getElementById('erw-demo-pointer').style.transform = 'translate(${(x - 2).toFixed(2)}px, ${(y - 2).toFixed(2)}px)'`);
    last = [x, y];
    for (const k of demo.skip ?? []) if (k.f === f) for (let ms = 0; ms < k.ms; ms += 1000 / 30) await b.evaluate("(window.__erwClock.tick(1000 / 30), new Promise((r) => window.__erwClock.real.raf(() => r(true))))");
    for (const h of demo.hold ?? []) {
      if (f === h.from) await b.evaluate("(window.__erwHold = new Promise((r) => { window.__erwRelease = r; }), true)");
      if (f === h.release) { await b.evaluate("(window.__erwRelease && window.__erwRelease(), window.__erwHold = null, true)"); await b.wait(h.wait, 30000, h.wait); await sleep(h.settle ?? 1500); }
    }
    for (const t of demo.types ?? []) if (t.f === f) await b.send("Input.insertText", { text: t.text });
    for (const c of demo.clicks ?? []) if (c.f === f) {
      for (let k = 1; k <= (c.times ?? 1); k += 1) {
        await b.send("Input.dispatchMouseEvent", { type: "mousePressed", x, y, button: "left", clickCount: k });
        await b.send("Input.dispatchMouseEvent", { type: "mouseReleased", x, y, button: "left", clickCount: k });
      }
      const c0 = Date.now();
      if (c.wait) await b.wait(c.wait, 30000, c.wait);
      await sleep(c.settle ?? 600);
      down = { f, ms: Date.now() - c0 - (c.settle ?? 600) };
    }
    // a table that is wider than its frame, moved sideways inside it (the page's own scrolling)
    for (const a of demo.anim ?? []) if (f >= a.from && f <= a.to) await b.evaluate(`(${a.js})(${ease((f - a.from) / Math.max(1, a.to - a.from))})`);
    if (demo.clock) await b.evaluate("(window.__erwClock.tick(1000 / 30), new Promise((r) => window.__erwClock.real.raf(() => window.__erwClock.real.raf(() => r(true)))))");
    else await b.evaluate("new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => r(true))))");
    if (demo.frameWait) await sleep(demo.frameWait);
    for (const s of demo.seen ?? []) if (s.f === f) seen.push({ f, what: s.what, words: await b.evaluate(s.js) });
    if (!only || only.includes(f)) {
      const shot = await b.send("Page.captureScreenshot", { format: "png" });
      fs.writeFileSync(path.join(outDir, `f${String(f).padStart(4, "0")}.png`), Buffer.from(shot.data, "base64"));
    }
  }
  // no held figure: every number the page shows of a grid that is held must read "license needed" (the check is the page's
  // own words, read whole, kept beside the frames for a person to read)
  if (demo.cam) fs.writeFileSync(path.join(outDir, "cams.json"), JSON.stringify({ dsf: DSF, cams }));
  const text = await b.evaluate("document.body.innerText");
  fs.writeFileSync(path.join(outDir, "page.txt"), text);
  fs.writeFileSync(path.join(outDir, "seen.json"), JSON.stringify({ demo: name, url: base + demo.url, at: new Date().toISOString(), loaded_ms: loaded, frames: FRAMES, errors: b.errors, last_click: down, seen }, null, 1));
  console.log(`${name}: ${FRAMES} frames of ${base + demo.url}, loaded in ${loaded} ms, page errors ${b.errors.length}`);
}, { width: (demo.viewport ?? [720])[0], height: (demo.viewport ?? [720, 720])[1] });
