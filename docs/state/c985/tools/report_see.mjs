// Chain 985 (session 33065): the report view read in a browser, at 1280 px with a pointer and at 390 px with a finger.
//   node docs/state/c985/tools/report_see.mjs [--out <folder for the pictures>] [--only <tab,tab>] [--w 1280,390]
// Without the internal view's cookie the page must not be found. With it: every tab's text must equal the report's own, letter
// for letter (spaces, table bars and the brackets of a mark apart); every mark must have its line in Sources; no sideways
// scroll, one h1, no text under 12 px, no name-less control; every drawing must answer a pointer or a finger with values that
// are cells of the report; a mark must open its line and Back must return to the same place.
import fs from "node:fs";
import path from "node:path";
import { createHash } from "node:crypto";
import { fileURLToPath, pathToFileURL } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(here, "..", "..", "..", "..");
const { withBrowser, env, sleep } = await import(pathToFileURL(path.join(ROOT, "site", "scripts", "browser.mjs")).href);
const flag = (k, d) => { const i = process.argv.indexOf(k); return i < 0 ? d : process.argv[i + 1]; };
const ax = flag("--ax", null);   // the path of @accesslint/core's dist/index.iife.js, to audit every tab with it
const out = flag("--out", null), only = flag("--only", null)?.split(","), widths = flag("--w", "1280,390").split(",").map(Number);
const BASE = "http://localhost:3985", PAGE = "/thesis/us-lng-export-terminals";
const TABS = { overview: [1, 2], economics: [3], market: [4, 5], companies: [6], capital: [7], policy: [8, 9], open: [10, 11], sources: [12] };
const kept = JSON.parse(fs.readFileSync(path.join(ROOT, "site", "data", "thesis", "us-lng-export-terminals.json"), "utf-8"));
const secs = Object.fromEntries(kept.md.split(/^## /m).slice(1).map((p) => [Number(p.split(".")[0]), p]));
const bare = (s) => s.replace(/\s+/g, "");
const want = (n) => bare(secs[n].split("\n").filter((l) => !/^\|[-|]+\|$/.test(l)).map((l) => l.replace(/^(\d+)\. /, "$1").replace(/^- ([ST]\d+)\. /, "$1").replace(/^- /, "")).join("\n")
  .replace(/\[((?:a|[ST](?:\d+|\.\.))(?:, (?:a|[ST]\d+))*)\]/g, "$1").replace(/[|`]|\*\*/g, ""));
let bad = 0; const say = (ok, w) => { if (!ok) bad += 1; console.log(`${ok ? "ok  " : "FAIL"} ${w}`); };
if (out) fs.mkdirSync(out, { recursive: true });

const code = await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  const shut = await fetch(BASE + PAGE); say(shut.status === 404 || !(await shut.text()).includes("Sabine Pass"), `no cookie: ${shut.status}, and no word of the report`);
  const token = createHash("sha256").update(`erw-internal-view:${env("INTERNAL_COSTS_TOKEN")}`).digest("hex");
  await h.send("Network.setCookie", { name: "erw_internal", value: token, url: BASE, httpOnly: true });
  await h.send("Network.setCookie", { name: "erw_view", value: "internal", url: BASE });
  for (const w of widths) {
    const phone = w < 600;
    await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: phone ? 844 : 800, deviceScaleFactor: 1, mobile: phone });
    await h.send("Emulation.setTouchEmulationEnabled", { enabled: phone });
    await h.go(BASE + PAGE); await sleep(1200);
    for (let i = 0; i < 200 && !(await h.evaluate("(document.querySelector('header')?.innerText ?? '').includes('Economics')")); i += 1) await sleep(50);
    await h.evaluate("(document.fonts.ready.then(() => { const s = document.createElement('style'); s.textContent = 'nextjs-portal{display:none!important}'; document.head.appendChild(s); return 1; }))");
    if (ax) await h.evaluate(`(window.__ax = ${JSON.stringify(fs.readFileSync(ax, "utf-8"))}, 1)`);
    const tap = async (x, y) => { if (phone) { await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x, y }] }); await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] }); } else { await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y }); } };
    const press = async (sel) => { const p = await h.evaluate(`(() => { const e = document.querySelector(${JSON.stringify(sel)}); e.scrollIntoView({ block: 'center', inline: 'center' }); const b = e.getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2]; })()`); await sleep(150);
      if (phone) await tap(...p); else for (const type of ["mouseMoved", "mousePressed", "mouseReleased"]) await h.send("Input.dispatchMouseEvent", { type, x: p[0], y: p[1], button: type === "mouseMoved" ? "none" : "left", clickCount: 1 }); await sleep(500); };
    for (const [key, of] of Object.entries(TABS)) {
      if (only && !only.includes(key)) continue;
      await press(`#tab-${key}`);
      if (!phone) await h.send("Input.dispatchMouseEvent", { type: "mouseMoved", x: 2, y: 2 });
      const r = await h.evaluate(`(() => { const p = document.getElementById('panel-${key}'); if (p.hidden) return { shown: false };
        const c = p.cloneNode(true); for (const e of c.querySelectorAll('[data-report-chart], caption, .fixed')) e.remove();
        const secs = {}; for (const n of ${JSON.stringify(of)}) secs[n] = c.querySelector('#section-' + n)?.textContent ?? '';
        const lists = [...c.querySelectorAll('section[aria-label]')].map((s) => s.textContent).join('');
        const small = new Set(), noname = []; const t = document.createTreeWalker(document.querySelector('[data-design]'), NodeFilter.SHOW_TEXT);
        while (t.nextNode()) { const e = t.currentNode.parentElement; if (t.currentNode.data.trim() && e.getClientRects().length && parseFloat(getComputedStyle(e).fontSize) < 12) small.add(e.textContent.slice(0, 30)); }
        for (const e of p.querySelectorAll('a, button, [tabindex="0"]')) if (!(e.getAttribute('aria-label') || e.textContent).trim()) noname.push(e.outerHTML.slice(0, 80));
        const orphans = [...p.querySelectorAll('a[data-src]')].filter((a) => !document.getElementById(a.dataset.src)).map((a) => a.dataset.src);
        const wide = [...p.querySelectorAll('table')].filter((x) => x.scrollWidth > (x.parentElement.clientWidth + 1) && !x.parentElement.classList.contains('overflow-x-auto')).length;
        const cells = [...p.querySelectorAll('th, td')].filter((x) => x.scrollWidth > x.clientWidth + 1 && getComputedStyle(x).display !== 'inline').map((x) => x.textContent.slice(0, 40)).slice(0, 4);
        // a value under another column's name is a wrong number: every cell of a table drawn as a table stands under its own head
        const astray = [...p.querySelectorAll('table')].flatMap((x) => { const H = [...x.querySelectorAll('thead th')].map((q) => Math.round(q.getBoundingClientRect().left)); if (getComputedStyle(x.querySelector('tbody tr')).display !== 'table-row') return []; return [...x.querySelectorAll('tbody tr')].filter((r) => r.children.length !== H.length || [...r.children].some((q, i) => Math.abs(q.getBoundingClientRect().left - H[i]) > 1)).map((r) => 'astray: ' + r.textContent.slice(0, 40)); });
        cells.push(...astray.slice(0, 3));
        return { shown: true, secs, lists, small: [...small], noname, orphans, wide, cells, marks: p.querySelectorAll('a[data-src]').length, h1: document.querySelectorAll('h1').length, side: document.documentElement.scrollWidth > ${w}, height: document.documentElement.scrollHeight }; })()`);
      say(r.shown, `${w} ${key}: open`); if (!r.shown) continue;
      for (const n of of) { const got = bare(r.secs[n] + (n === 12 ? r.lists : "")), w0 = want(n); let i = 0; while (i < w0.length && w0[i] === got[i]) i += 1; say(got === w0, `${w} ${key}: section ${n} word for word (${w0.length} letters)${got === w0 ? "" : ` differs at ${i}: want "${w0.slice(i - 20, i + 40)}" got "${got.slice(i - 20, i + 40)}"`}`); }
      say(!r.orphans.length && !r.small.length && !r.noname.length && !r.side && !r.wide && !r.cells.length && r.h1 === 1, `${w} ${key}: ${r.marks} marks, all with a line; ${[...r.orphans, ...r.small.map((s) => "small: " + s), ...r.noname, ...(r.side ? ["sideways scroll"] : []), ...(r.wide ? [r.wide + " wide tables"] : []), ...r.cells.map((c) => "cell overflows: " + c)].join(" | ") || "nothing to mend"}`);
      if (ax) { const v = await h.evaluate(`(() => { ${"window.AccessLint || (0, eval)(window.__ax + ';window.AccessLint = AccessLint')"}; const r = window.AccessLint.runAudit(document); return (r.violations ?? r).map((q) => q.ruleId + ': ' + q.selector + ' ' + q.message).slice(0, 8); })()`); say(!v.length, `${w} ${key}: AccessLint ${v.length ? v.join(" | ") : "finds nothing"}`); }
      if (out) { await h.evaluate("scrollTo(0, 0)"); await sleep(250); const d = (await h.send("Page.captureScreenshot", { format: "png", clip: { x: 0, y: 0, width: w, height: Math.min(r.height, 16000), scale: 1 }, captureBeyondViewport: true })).data; fs.writeFileSync(path.join(out, `${key}_${w}.png`), Buffer.from(d, "base64")); }
      if (key === "market") for (const id of await h.evaluate("[...document.querySelectorAll('[data-report-chart]')].map((f) => f.dataset.reportChart)")) {
        const at = await h.evaluate(`(() => { const e = document.querySelector('[data-report-chart="${id}"] [tabindex] > svg'); e.scrollIntoView({ block: 'center' }); const b = e.getBoundingClientRect(); return [b.x + b.width * 0.55, b.y + b.height / 2]; })()`);
        await sleep(200); await tap(...at); await sleep(700);
        const v = await h.evaluate(`(() => { const f = document.querySelector('[data-report-chart="${id}"]'), c = f.querySelector('[data-chart-card]'); if (!c) return null; const cells = new Set([...document.querySelectorAll('#panel-market td, #panel-market th')].map((x) => { const y = x.cloneNode(true); for (const m of y.querySelectorAll('[data-marks]')) m.remove(); return y.textContent.trim(); })); const says = [...c.querySelectorAll('.font-mono')].map((x) => x.textContent.trim()); return { head: c.querySelector('p').textContent, n: says.length, strange: says.filter((s) => !cells.has(s)) }; })()`);
        say(v && v.n > 0 && !v.strange.length, `${w} drawing ${id}: ${v ? `${v.head}, ${v.n} values, ${v.strange.length ? "not cells: " + v.strange.join(", ") : "each a cell of the table"}` : "no card"}`);
        if (out && id === "s2m") { const d = (await h.send("Page.captureScreenshot", { format: "png" })).data; fs.writeFileSync(path.join(out, `hover_${w}.png`), Buffer.from(d, "base64")); }
      }
    }
    if (only) continue;
    await press("#tab-capital"); await h.evaluate("scrollTo(0, 900)"); await sleep(300);
    const from = await h.evaluate("scrollY"), mark = await h.evaluate("(() => { const a = [...document.querySelectorAll('#panel-capital a[data-src]')].find((x) => { const b = x.getBoundingClientRect(); return b.top > 200 && b.bottom < innerHeight - 100 && b.left > 0; }); a.id = 'probe'; const b = a.getBoundingClientRect(); return [a.dataset.src, b.x + b.width / 2, b.y + b.height / 2]; })()");
    if (phone) await tap(mark[1], mark[2]); else for (const type of ["mouseMoved", "mousePressed", "mouseReleased"]) await h.send("Input.dispatchMouseEvent", { type, x: mark[1], y: mark[2], button: type === "mouseMoved" ? "none" : "left", clickCount: 1 });
    await sleep(700);
    const there = await h.evaluate("(() => { const e = document.querySelector('[data-lit]'); const b = e?.getBoundingClientRect(); return { id: e?.id, seen: !!b && b.top > 40 && b.bottom < innerHeight, tab: document.querySelector('[data-report-tab]').dataset.reportTab, hash: location.hash }; })()");
    say(there.id === mark[0] && there.seen && there.tab === "sources", `${w} the mark ${mark[0]} opens its line: ${JSON.stringify(there)}`);
    if (out) fs.writeFileSync(path.join(out, `source_${w}.png`), Buffer.from((await h.send("Page.captureScreenshot", { format: "png" })).data, "base64"));
    await h.evaluate("history.back()"); await sleep(700);
    const back = await h.evaluate("({ y: scrollY, tab: document.querySelector('[data-report-tab]').dataset.reportTab })"); say(back.tab === "capital" && Math.abs(back.y - from) < 3, `${w} Back returns to the place left (${from}): ${JSON.stringify(back)}`);
  }
  return 0;
}, { width: 1280, height: 800 });
console.log(bad ? `${bad} to mend` : "all good");
process.exitCode = bad || code ? 1 : 0;
setTimeout(() => process.exit(process.exitCode), 800);
