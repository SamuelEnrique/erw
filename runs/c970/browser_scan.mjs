// Chain 970: faults only a browser shows, page by page: script errors, console errors, failed requests, blocks still waiting, empty charts, tables
// without a row, words of a fault drawn after the load. node runs/c970/browser_scan.mjs <base> <out.json> <pages.txt, comma-separated> [width]. Reads only.
import fs from "node:fs"; import path from "node:path"; import { pathToFileURL } from "node:url";
const [base, out, list, width] = process.argv.slice(2); const W = Number(width || 1280);
const { withBrowser } = await import(pathToFileURL(path.resolve("site/scripts/browser.mjs")).href);
const pages = fs.readFileSync(list, "utf8").trim().split("\n").filter(Boolean); const res = [];
const HOOK = `performance.setResourceTimingBufferSize(4000);window.__c=[];const f=window.fetch;window.fetch=async(...x)=>{const u=String(x[0]&&x[0].url||x[0]).slice(0,160);try{const r=await f(...x);if(r.status>=400)window.__c.push("HTTP "+r.status+" "+u);return r}catch(e){if(e.name!=="AbortError")window.__c.push("no answer "+u+" "+e.message);throw e}};const o=console.error;console.error=(...a)=>{try{window.__c.push(a.map((x)=>x&&x.message?x.message:String(x)).join(" ").slice(0,300))}catch{}o(...a)};addEventListener("unhandledrejection",(e)=>window.__c.push("unhandled: "+String(e.reason).slice(0,300)));`;
const LOOK = String.raw`(() => {
  const seen = (e) => { if (e.checkVisibility && !e.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true })) return false; const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1; };
  const at = (e) => { const s = e.closest("section,article,figure") || e.parentElement; const h = s && s.querySelector("h1,h2,h3,figcaption"); return ((h ? h.textContent : "") + " | " + (e.id ? "#" + e.id : e.className?.baseVal ?? e.className ?? "")).trim().slice(0, 120); };
  const empty = [];
  for (const s of document.querySelectorAll("svg")) if (seen(s) && s.getBoundingClientRect().width > 120 && !s.querySelector("path,rect,line,circle,polyline,polygon,text,use,image,ellipse")) empty.push("svg " + at(s));
  for (const c of document.querySelectorAll("canvas")) if (seen(c) && c.width > 120) { try { const x = c.getContext("2d"); if (x) { const d = x.getImageData(0, 0, c.width, c.height).data; let k = 0; const first = d[0] + "," + d[1] + "," + d[2] + "," + d[3]; for (let i = 0; i < d.length; i += 404) if (d[i] + "," + d[i + 1] + "," + d[i + 2] + "," + d[i + 3] !== first) k++; if (k < 3) empty.push("canvas " + at(c)); } } catch { /* tainted or webgl */ } }
  for (const e of document.querySelectorAll("[_echarts_instance_],[data-chart]")) if (seen(e) && !e.matches("canvas,svg") && !e.querySelector("canvas,svg,table")) empty.push("chart frame " + at(e));
  const bare = [...document.querySelectorAll("table")].filter((t) => seen(t) && t.querySelector("thead") && !t.querySelector("tbody tr")).map(at);
  const text = document.body.innerText; const words = [];
  for (const re of [/^\s*(loading|reading|waiting|please wait)[^\n]{0,80}$/gim, /could not (be )?(read|load|reach)[^\n]{0,120}/gi, /\bNaN\b|\bundefined\b|\[object Object\]|Invalid Date|\bInfinity\b/g, /application error[^\n]{0,80}/gi, /something went wrong[^\n]{0,80}/gi, /failed to [^\n]{0,80}/gi, /HTTP [45]\d\d/g])
    for (const m of text.matchAll(re)) words.push(text.slice(Math.max(0, m.index - 60), m.index + m[0].length + 40).replace(/\s+/g, " ").trim());
  const bad = performance.getEntriesByType("resource").filter((r) => r.responseStatus >= 400).map((r) => r.responseStatus + " " + r.name.slice(0, 160));
  const img = [...document.images].filter((i) => i.complete && i.naturalWidth === 0 && seen(i)).map((i) => i.src.slice(0, 120));
  return { empty, bare, words: [...new Set(words)], bad: [...new Set(bad)], img, console: [...new Set(window.__c || [])], chars: text.length };
})()`;
await withBrowser(async ({ go, evaluate, unlock, send, errors, sleep }) => {
  await unlock(base); await send("Page.addScriptToEvaluateOnNewDocument", { source: HOOK });
  await send("Emulation.setDeviceMetricsOverride", { width: W, height: 900, deviceScaleFactor: 1, mobile: W < 700 });
  for (const p of pages) { const n = errors.length; try {
    await go(base + p); await sleep(900);
    await evaluate(`(async () => { for (let y = 0; y < Math.min(document.body.scrollHeight, 14000); y += 800) { scrollTo(0, y); await new Promise((r) => setTimeout(r, 60)); } scrollTo(0, 0); })()`); await sleep(700);
    let m = await evaluate(LOOK); if (m.empty.length || m.words.length) { await sleep(3500); m = await evaluate(LOOK); }
    m.thrown = [...new Set(errors.slice(n).map((e) => e.slice(0, 260)))]; res.push({ page: p, ...m });
  } catch (e) { res.push({ page: p, error: String(e.message || e).slice(0, 200) }); } }
  return 0;
}, { width: W, height: 900 });
fs.writeFileSync(out, JSON.stringify(res, null, 1));
