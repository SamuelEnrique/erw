// Chain 1001 (session 43500): the checks of a section page (grid or board), in one browser with one page open at a time.
//
//   node docs/state/c1001/tools/check.mjs <grid|board> <out folder>
//
// At 1440, 1280, 820 and 390: no line of words prints over another, nothing scrolls sideways, no console error but React's own eval() note.
// Then the page's answers, tried as a reader tries them: a mouse and keys at 1440, a finger at 390. Exit 1 on any fault.
import fs from "node:fs"; import path from "node:path"; import { createHash } from "node:crypto"; import { withBrowser, sleep, env } from "../../../../site/scripts/browser.mjs";
const page = process.argv[2], out = path.resolve(process.argv[3]), URL0 = `http://localhost:3985/design/${page}`; fs.mkdirSync(out, { recursive: true });
if (!["grid", "board"].includes(page)) { console.log("grid or board"); process.exit(2); }
const FIND = (W) => `(() => { const out = [], q = []; const w = document.createTreeWalker(document.querySelector(".front"), NodeFilter.SHOW_TEXT);
  while (w.nextNode()) { const n = w.currentNode, e = n.parentElement; if (!n.textContent.trim() || e.closest(".f-map, .f-track, .f-tip, .w-pic, .r-pic, .d-pic, .x-pic, svg, .f-skip, [hidden], details:not([open]) > :not(summary)")) continue; const s = getComputedStyle(e); if (s.visibility === "hidden" || s.opacity === "0") continue;
    let far = false; for (let p = e; p && !far; p = p.parentElement) { const c = getComputedStyle(p); far = (p.offsetWidth <= 2 && c.overflow !== "visible" && c.display !== "inline") || c.clipPath.startsWith("inset(50"); } if (far) continue;
    const r = document.createRange(); r.selectNodeContents(n); for (const b of r.getClientRects()) if (b.width > 2 && b.height > 2) q.push({ l: b.left, r: b.right, t: b.top + scrollY + b.height * 0.25, b: b.bottom + scrollY - b.height * 0.25, w: n.textContent.trim().slice(0, 40) }); }
  q.sort((a, b) => a.t - b.t); for (let i = 0; i < q.length; i++) for (let j = i + 1; j < q.length && q[j].t < q[i].b; j++) { const x = Math.min(q[i].r, q[j].r) - Math.max(q[i].l, q[j].l), y = Math.min(q[i].b, q[j].b) - q[j].t; if (x > 2 && y > 2) out.push(q[i].w + " | " + q[j].w); }
  return { lines: q.length, out: [...new Set(out)], side: document.documentElement.scrollWidth - ${W}, off: q.filter((x) => x.r > ${W} + 1).map((x) => x.w).slice(0, 5) }; })()`;
let bad = 0;
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  for (const [name, value] of [["erw_internal", createHash("sha256").update(`erw-internal-view:${env("INTERNAL_COSTS_TOKEN")}`).digest("hex")], ["erw_view", "internal"]]) await h.send("Network.setCookie", { name, value, url: "http://localhost:3985" });
  await h.send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: "reduce" }] });
  await h.send("Page.addScriptToEvaluateOnNewDocument", { source: "window.__e=[];const o=console.error;console.error=(...a)=>{window.__e.push(a.map(x=>x&&x.stack?x.stack:String(x)).join(' ').slice(0,700));o(...a)};window.addEventListener('error',e=>window.__e.push('E '+e.message));window.addEventListener('unhandledrejection',e=>window.__e.push('R '+(e.reason&&e.reason.stack||e.reason)))" });
  const say = (what, ok, got) => { if (!ok) bad += 1; console.log(`${ok ? "ok  " : "FAIL"} ${what}: ${String(got).replace(/\s+/g, " ").slice(0, 200)}`); };
  const text = (q) => h.evaluate(`document.querySelector(${JSON.stringify(q)})?.innerText ?? ""`);
  const load = async (w, H, tail = "") => { await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: H, deviceScaleFactor: 1, mobile: w < 600 }); await h.go(URL0 + tail); await h.wait("!!document.querySelector('.front')", 20000, "the page"); await sleep(900); };
  const mid = (q) => h.evaluate(`(() => { const e = document.querySelector(${JSON.stringify(q)}); if (!e) return null; e.scrollIntoView({ block: 'center', behavior: 'instant' }); const b = e.getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2]; })()`);
  const mouse = async (x, y) => { await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x: x - 3, y: y - 3 }); await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y }); await sleep(180); };
  const click = async (q) => { const [x, y] = await mid(q); await mouse(x, y); for (const type of ["mousePressed", "mouseReleased"]) await h.send("Input.dispatchMouseEvent", { type, x, y, button: "left", clickCount: 1 }); await sleep(450); };
  const key = async (k) => { await h.send("Input.dispatchKeyEvent", { type: "keyDown", key: k, code: k }); await h.send("Input.dispatchKeyEvent", { type: "keyUp", key: k, code: k }); await sleep(120); };
  const tap = async (q, dx = 0) => { const [x, y] = await mid(q); await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x: x + dx, y }] }); await sleep(60); await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] }); await sleep(600); };
  // session 43708: the dev server's own badge ("1 Issue": its note that eval is not supported, which the console check above sets aside) is no part of the page and is kept out of the pictures
  const shot = async (n) => { await h.evaluate("document.querySelectorAll('nextjs-portal').forEach((e) => { e.style.display = 'none'; })"); return shot0(n); };
  const shot0 = async (n) => fs.writeFileSync(path.join(out, n), Buffer.from((await h.send("Page.captureScreenshot", { format: "png" })).data, "base64"));
  for (const w of [1440, 1280, 820, 390]) { await load(w, 900); const r = await h.evaluate(FIND(w)); say(`${w}: words over words, of ${r.lines} lines`, r.out.length === 0 && r.lines > 150, r.out.slice(0, 6).join(" ; ") || "none"); say(`${w}: sideways`, r.side <= 0 && r.off.length === 0, `${r.side} ${r.off.join(" ; ")}`);
    const e = (await h.evaluate("window.__e")).filter((x) => !x.startsWith("eval() is not supported")); say(`${w}: console errors`, e.length === 0, e[0] ?? "none"); }
  await load(1440, 900);
  { const held = await h.evaluate("[...document.querySelectorAll('.front a[href]')].map((e) => e.getAttribute('href')).filter((u) => /miso|pjm|nyiso|isone/i.test(u)).join(' ')"); say("no link to a held grid", held === "", held || "none"); }
  { const t = await h.evaluate("(document.querySelector('.front').innerText.match(/.{0,30}(NaN|undefined|Infinity|\\\\bnull\\\\b).{0,20}/g) ?? []).join(' ; ')"); say("no NaN, undefined or null in words", t === "", t || "none"); }
  { const n = await h.evaluate("[...document.querySelectorAll('.front sup a')].filter((a) => !document.querySelector(a.getAttribute('href'))).length"); say("every note's number has its note", n === 0, n); }
  if (page === "grid") {
    const clock = async () => (await text(".g-when")).replace(", gigawatts", ""), head = () => text("#g-r");
    { const t = await h.evaluate("[...document.querySelectorAll('.g-table tbody tr')].map((r) => [...r.cells].slice(2, 4).map((c) => parseFloat(c.innerText)))"); const s = t.slice(1).reduce((a, r) => [a[0] + r[0], a[1] + r[1]], [0, 0]); say("the thirteen add up to the Lower 48 within 3%", t.length === 14 && [0, 1].every((k) => Math.abs(s[k] / t[0][k] - 1) < 0.03), `${s.map((v) => v.toFixed(1))} against ${t[0]}`); }
    { const a = await head(); await click(".g-table tbody tr:nth-child(4) button"); const b = await head(); say("choose Texas in the table", a !== b && /Texas/.test(b), b); say("the address names it", /region=tex/.test(await h.evaluate("location.search")), await h.evaluate("location.search")); }
    { const a = await clock(); const [x, y] = await mid(".g-weeks li:nth-child(5) .w-pic"); await mouse(x, y); await new Promise((ok) => setTimeout(ok, 900)); const b = await clock(), w = await text(".g-weeks .g-clock b"), l = await text(".r-by caption"); say("the mouse along a small week sets the hour everywhere", a !== b && b === w && / local$/.test(l), `${a} then ${b}; ${w}; ${l}`); await shot("hour.png"); }
    { await h.evaluate("document.querySelector('.r-pic').focus()"); const a = await clock(); await key("ArrowRight"); const b = await clock(); await key("Escape"); const c = await clock(); say("arrow key, then Escape", a !== b && /average/.test(c), `${a}, ${b}, ${c}`); }
    { await click('.f-hit[aria-label^="California"]'); say("choose California on the map", /California/.test(await head()), await head()); await shot("california.png"); }
    for (const id of ["us", "cal", "nw", "sw", "tex", "cent", "midw", "ten", "se", "fla", "car", "mida", "ny", "ne"]) { if (id === "us") await load(1440, 900, "?region=ny"); if (id === "us") say("the address opens a region", /New York/.test(await head()), await head()); await h.evaluate(`document.querySelectorAll(".g-one nav button")[${JSON.stringify(["us", "cal", "nw", "sw", "tex", "cent", "midw", "ten", "se", "fla", "car", "mida", "ny", "ne"])}.indexOf("${id}")].click()`); await sleep(200); const t = await head(), d = await text(".g-one header p"); const v = await h.evaluate("(() => { const c = [...document.querySelectorAll('.g-one td, .g-one b, .g-one svg path')].map((e) => e.innerHTML + (e.getAttribute('d') ?? '')); return c.filter((x) => /NaN|undefined|Infinity|null/.test(x)).length; })()"); if (id === "us") { await h.evaluate("document.querySelector('#region').scrollIntoView({ block: 'start', behavior: 'instant' })"); await sleep(250); await shot("us.png"); } say(`open on ${id}`, t.length > 20 && d.length > 60 && v === 0, `${t} / ${d.slice(0, 90)}${v ? ` (${v} bad figures)` : ""}`);
      // session 43509: storage cannot give more than it took, in the country's table or in California's; and the shares of a region's table add up
      if (id === "us" || id === "cal") { const b = await h.evaluate("(() => { const r = [...document.querySelectorAll('.r-by tbody tr')].map((x) => [x.cells[0].innerText, parseFloat(x.cells[1].innerText.replace('\\u2212', '-')), parseFloat(x.cells[2].innerText) || 0]); const g = r.find((x) => /^(Batteries|Storage)/.test(x[0])), t = r.find((x) => /Taken to charge/.test(x[0])); return g && t ? [g[1], -t[1], r.reduce((a, x) => a + x[2], 0)] : null; })()"); say(`${id}: storage gives no more than it takes, and the shares add up`, !!b && b[0] <= b[1] + 0.05 && b[0] > 0.7 * b[1] && b[2] === 100, JSON.stringify(b)); if (id === "cal") await shot("california.png"); } }
    await h.send("Emulation.setTouchEmulationEnabled", { enabled: true }); await load(390, 844); await sleep(900);
    { const b = await h.evaluate("[...document.querySelectorAll('.g-natbar i')].map((e) => Math.round(e.getBoundingClientRect().width))"), t = ((await text(".g-nat ul")).match(/\d+(?=%)/g) ?? []).map(Number), all = b.reduce((x, y) => x + y, 0); say("the phone's fuel bar is in proportion", b.length === t.length && b.length > 5 && b.every((w, i) => Math.abs((100 * w) / all - t[i]) < 2), `${b.join(",")} px for ${t.join(",")}%`); }
    { await tap(".g-one nav li:nth-child(2) button"); await sleep(300); await h.evaluate("document.querySelector('#region').scrollIntoView({ block: 'start', behavior: 'instant' })"); await sleep(300); await shot("phone_california.png"); }
    { await tap(".g-one nav li:nth-child(5) button"); say("tap Texas", /Texas/.test(await head()), await head()); }
    { const a = await clock(); await tap(".r-pic svg", 40); say("tap the region's week", a !== (await clock()), await clock()); await shot("phone_week.png"); }
    { await tap('.f-hit[aria-label^="Northwest"]'); const t = await text(".f-tip"); say("tap the map", /Northwest/.test(t), t); }
  } else {
    const trials = path.join(path.dirname(process.argv[1]), "board_trials.mjs"); await (await import(`file:///${path.resolve(trials).replaceAll("\\", "/")}`)).default({ h, say, text, load, mid, mouse, click, key, tap, shot, sleep });
  }
  return 0;
}, { width: 1440, height: 900 });
process.exitCode = bad ? 1 : 0; console.log(`${bad} faults`); setTimeout(() => process.exit(process.exitCode), 500);
