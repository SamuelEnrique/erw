// Chain 1002 (session 44004): the composed report read in a browser, 1440 px with a pointer or 390 px with a finger.
//   node docs/state/c1002/tools/paper_check.mjs --w 1440 [--base http://localhost:3902]      (run one process a width, side by side)
// Without the internal view's cookie the page must not be found. With it, on every page: one headline in view, no sideways
// scroll, no text under 12 px, no control without a name, every mark has its line in Sources, no mark left as raw brackets, no
// straight quotation mark in a headline, no two labels of a drawing over each other or past the page's margin, and every bar
// true: pixels over value agree between the rows of a drawing within 2 percent. Then the behaviour: a mark's card, a run
// of marks opened, a mark that opens its line, Back to the same place, the arrow keys, the menu of a phone, a page turned from
// its foot with the focus on the new headline, and the full text equal to the report's own, letter for letter.
import fs from "node:fs";
import path from "node:path";
import { createHash } from "node:crypto";
import { fileURLToPath, pathToFileURL } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(here, "..", "..", "..", "..");
const { withBrowser, sleep } = await import(pathToFileURL(path.join(ROOT, "site", "scripts", "browser.mjs")).href);
const flag = (k, d) => { const i = process.argv.indexOf(k); return i < 0 ? d : process.argv[i + 1]; };
const BASE = flag("--base", "http://localhost:3902"), w = Number(flag("--w", 1440)), phone = w < 600, PAGE = flag("--page", "/thesis/paper/us-lng-export-terminals");
const TOKEN = process.env.INTERNAL_COSTS_TOKEN ?? "c1002-local-only";
const geo = /geothermal/.test(PAGE), aip = /on-site-power/.test(PAGE), TABS = aip ? 20 : geo ? 22 : 9;
const kept = JSON.parse(fs.readFileSync(path.join(ROOT, "site", "data", "thesis", `${path.basename(PAGE)}.json`), "utf-8"));
const bare = (s) => s.replace(/\s+/g, "");
// the AI power thesis's headings are "## 1. Title" and "## Annex A. Title": its page numbers them in order (lib/thesis/aipmd.ts)
if (aip) { let n = 0; kept.md = kept.md.replace(/^## (?!References)/gm, () => `## Page ${(n += 1)}. `).replace(/^## References/m, "## Page 99. References"); }
const secs = Object.fromEntries(kept.md.split(/^## /m).slice(1).map((p) => [Number(p.replace(/^Page /, "").split(".")[0]), p]));
const want = (n) => bare(secs[n].split("\n").slice(1).filter((l) => !/^\|[-|]+\|$/.test(l)).map((l) => l.replace(/^!\[(.+)\]\([^)]+\)$/, "Figure: $1").replace(/^(\d+)\. /, "$1").replace(/^- /, "").replace(/^#{3,4} /, "")).join("\n").replace(/\[((?:a|[STR](?:\d+|\.\.))(?:, (?:a|[STR]\d+))*)\]/g, "$1").replace(/[|`]|\*\*/g, ""));
let bad = 0; const say = (ok, what) => { if (!ok) bad += 1; console.log(`${ok ? "ok  " : "FAIL"} ${w} ${what}`); };

await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  const shut = await fetch(BASE + PAGE); say(shut.status === 404 || !(await shut.text()).match(/Sabine Pass|Fervo|Socrates/), `no cookie: ${shut.status}, and no word of the report`);
  await h.send("Network.setCookie", { name: "erw_internal", value: createHash("sha256").update(`erw-internal-view:${TOKEN}`).digest("hex"), url: BASE, httpOnly: true });
  await h.send("Network.setCookie", { name: "erw_view", value: "internal", url: BASE });
  await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: phone ? 844 : 900, deviceScaleFactor: 1, mobile: phone });
  await h.send("Emulation.setTouchEmulationEnabled", { enabled: phone });
  await h.go(BASE + PAGE);
  for (let i = 0; i < 200 && !(await h.evaluate("Boolean(document.querySelector('[role=tab]'))")); i += 1) await sleep(50);
  await h.evaluate("document.fonts.ready.then(() => { const s = document.createElement('style'); s.textContent = 'nextjs-portal{display:none!important}'; document.head.appendChild(s); return 1; })"); await sleep(700);
  const press = async (sel) => {
    const p = await h.evaluate(`(() => { const e = [...document.querySelectorAll(${JSON.stringify(sel)})].find((x) => x.getClientRects().length); if (!e) return null; e.scrollIntoView({ block: 'center' }); const b = e.getClientRects()[0]; return [b.x + b.width / 2, b.y + b.height / 2]; })()`);
    if (!p) return false; await sleep(120);
    const [x, y] = p;
    if (phone) { await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x, y }] }); await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] }); }
    else for (const type of ["mouseMoved", "mousePressed", "mouseReleased"]) await h.send("Input.dispatchMouseEvent", { type, x, y, button: type === "mouseMoved" ? "none" : "left", clickCount: 1 });
    await sleep(420); return true;
  };
  const key = async (k, code) => { for (const type of ["rawKeyDown", "keyUp"]) await h.send("Input.dispatchKeyEvent", { type, key: k, code: k, windowsVirtualKeyCode: code }); await sleep(250); };
  const tabs = await h.evaluate("[...document.querySelectorAll('[role=tab]')].map((t) => t.id.slice(4))");
  say(tabs.length === TABS, `${tabs.length} pages: ${tabs.join(", ")}`);
  for (const t of tabs) {
    await h.evaluate(`location.hash = '${t}'; scrollTo(0, 0); 1`); await sleep(t === tabs[0] ? 2500 : 260);
    const r = await h.evaluate(`(() => { const p = document.getElementById('panel-${t}'), W = document.documentElement.clientWidth, N = document.querySelector('.np'), cs = getComputedStyle(N), nb = N.getBoundingClientRect(), lo = nb.left + parseFloat(cs.paddingLeft), hi = nb.right - parseFloat(cs.paddingRight), vis = (e) => e.getClientRects().length > 0;
      const small = new Set(), raw = [], q = document.createTreeWalker(document.querySelector('.np'), NodeFilter.SHOW_TEXT);
      while (q.nextNode()) { const e = q.currentNode.parentElement, s = q.currentNode.data; if (!s.trim() || !vis(e)) continue; if (parseFloat(getComputedStyle(e).fontSize) < 12) small.add(s.slice(0, 24)); if ('${t}' !== 'sources' && /\\[(a|[STR]\\d+)[\\],]/.test(s)) raw.push(s.slice(0, 60)); }
      const noname = [...p.querySelectorAll('a, button, [tabindex="0"]')].filter((e) => !(e.getAttribute('aria-label') || e.textContent).trim()).map((e) => e.outerHTML.slice(0, 60));
      const orphan = [...p.querySelectorAll('[data-src]')].flatMap((e) => e.dataset.src.split(' ')).filter((i) => i !== 'a' && !document.getElementById(i));
      const straight = [...p.querySelectorAll('h1, h2, h3')].filter((e) => vis(e) && '${t}' !== 'full' && /['"]/.test(e.textContent)).map((e) => e.textContent.slice(0, 50));
      const clash = [], past = [];
      for (const v of p.querySelectorAll('svg')) { if (!vis(v)) continue; const T = [...v.querySelectorAll('text')].filter((e) => !/rotate/.test(e.getAttribute('transform') ?? '')).map((e) => ({ s: e.textContent, b: e.getBoundingClientRect() })).filter((x) => x.s.trim());
        T.forEach((a, i) => { if (a.b.right > hi + 2 || a.b.left < lo - 2) past.push(a.s.slice(0, 40)); for (const c of T.slice(i + 1)) { const dx = Math.min(a.b.right, c.b.right) - Math.max(a.b.left, c.b.left), dy = Math.min(a.b.bottom, c.b.bottom) - Math.max(a.b.top, c.b.top); if (dx > 1 && dy > 5) clash.push(a.s.slice(0, 26) + ' / ' + c.s.slice(0, 26)); } }); }
      const untrue = [];
      for (const s of p.querySelectorAll('[data-scale]')) { if (!vis(s)) continue; const B = [...s.querySelectorAll('[data-bar]')].filter(vis).map((e) => ({ v: Number(e.dataset.bar), px: e.getBoundingClientRect().width })); const big = B.reduce((a, b) => (b.v > a.v ? b : a), B[0]); if (!big) { if (!s.querySelector('.rng-pt')) untrue.push(s.dataset.scale + ': no bar'); continue; } const k = big.px / big.v; for (const b of B) if (Math.abs(b.px - b.v * k) > Math.max(1.6, 0.02 * b.v * k)) untrue.push(s.dataset.scale + ': ' + b.v + ' is ' + b.px.toFixed(1) + ' px, should be ' + (b.v * k).toFixed(1)); }
      return { shown: !p.hidden, heads: [...document.querySelectorAll('h1')].filter(vis).length, side: document.documentElement.scrollWidth > W, small: [...small], raw, noname, orphan, straight, clash, past, untrue, scales: p.querySelectorAll('[data-scale]').length, marks: p.querySelectorAll('[data-marks]').length, title: document.title }; })()`);
    const faults = Object.entries(r).filter(([, v]) => Array.isArray(v) && v.length).map(([k, v]) => `${k}: ${v.slice(0, 5).join(" ; ")}`);
    say(r.shown && r.heads === 1 && !r.side && !faults.length, `${t}: ${r.marks} marks, ${r.scales} scaled drawings, "${r.title.split(":")[0]}"${r.side ? ", SIDEWAYS" : ""}${r.heads === 1 ? "" : `, ${r.heads} headlines`}${faults.length ? ` | ${faults.join(" | ")}` : ""}`);
  }
  const full = await h.evaluate("Object.fromEntries([...document.querySelectorAll('#panel-full section[id^=section-]')].map((s) => { const c = s.cloneNode(true); for (const e of c.querySelectorAll('h2, caption, .sr, .sr-only')) e.remove(); return [s.id.slice(8), c.textContent]; }))");
  const off = Object.keys(secs).map(Number).filter((n) => n && (aip ? n !== 99 : geo || n !== 12) && bare(full[n] ?? "") !== want(n));
  say(!off.length, `the full text is the report's, letter for letter${off.length ? `: not sections ${off.join(", ")}` : ""}`);
  if (off.length) { const n = off[0], a = bare(full[n] ?? ""), b = want(n); let i = 0; while (a[i] === b[i] && i < b.length) i += 1; console.log("     page:", a.slice(Math.max(0, i - 30), i + 60), "\n     report:", b.slice(Math.max(0, i - 30), i + 60)); }

  // a mark opens its line, and Back returns to the sentence
  await h.evaluate("location.hash = 'trends'; 1"); await sleep(300);
  await press("#panel-trends a[data-src]"); const line = await h.evaluate("({ hash: location.hash.slice(1), lit: document.querySelector('[data-lit]')?.id, page: document.querySelector('[data-report-tab]').dataset.reportTab, back: document.querySelector('.goback')?.textContent, y: document.querySelector('[data-lit]')?.getBoundingClientRect().top })");
  say(line.page === "sources" && line.lit === line.hash && line.y > 40 && line.y < 700, `a mark opens its line: ${JSON.stringify(line)}`);
  await press(".goback"); const back = await h.evaluate(`(() => { const e = document.querySelector('#panel-trends a[data-src]'), b = e.getBoundingClientRect(); return { page: document.querySelector('[data-report-tab]').dataset.reportTab, y: b.top }; })()`);
  say(back.page === "trends" && back.y > 0 && back.y < 900, `Back returns to the sentence: ${JSON.stringify(back)}`);
  // a run of marks opens a card whose lines are links
  await h.evaluate(`location.hash = '${aip ? "wait" : "capital"}'; 1`); await sleep(300);
  await press(`#panel-${aip ? "wait" : "capital"} button[data-src]`); const card = await h.evaluate("(() => { const c = document.querySelector('.card-src'); if (!c) return null; const b = c.getBoundingClientRect(); return { n: c.querySelectorAll('a').length, inside: b.left >= 0 && b.right <= innerWidth && b.top >= 0 && b.bottom <= innerHeight, at: [Math.round(b.top), Math.round(b.bottom), innerHeight] }; })()");
  say(card && card.n > 2 && card.inside, `a run of marks opens a card: ${JSON.stringify(card)}`);
  await key("Escape", 27); say(!(await h.evaluate("Boolean(document.querySelector('.card-src'))")), "Escape closes it");
  await press(`#panel-${aip ? "wait" : "capital"} button[data-src]`); await press(".card-src a"); say((await h.evaluate("document.querySelector('[data-report-tab]').dataset.reportTab")) === "sources", "a line of the card opens it in Sources");
  // a page turned from its foot
  await h.evaluate("location.hash = 'niche'; 1"); await sleep(300);
  await press("#panel-niche .turn .next"); const turned = await h.evaluate("({ page: document.querySelector('[data-report-tab]').dataset.reportTab, focus: document.activeElement?.tagName, top: scrollY })");
  say(turned.page === tabs[1] && turned.focus === "H1" && turned.top < 260, `the page's foot turns the page: ${JSON.stringify(turned)}`);
  if (phone) {
    await press(".pages-open"); const n = await h.evaluate("[...document.querySelectorAll('[role=tab]')].filter((e) => e.getClientRects().length).length"); say(n === TABS, `the menu shows ${n} pages`);
    await press(geo || aip ? "#tab-startups" : "#tab-companies"); say(await h.evaluate(`document.querySelector('[data-report-tab]').dataset.reportTab === '${geo || aip ? "startups" : "companies"}' && ![...document.querySelectorAll('[role=tab]')].some((e) => e.getClientRects().length)`), "a page of the menu opens, and the menu shuts");
    if (!geo && !aip) { await h.evaluate("location.hash = 'unit'; 1"); await sleep(300);
    const b = await h.evaluate("[...document.querySelectorAll('#panel-unit .sale')].filter((e) => e.getClientRects().length).length"); await press("#panel-unit .more"); const a = await h.evaluate("[...document.querySelectorAll('#panel-unit .sale')].filter((e) => e.getClientRects().length).length"); say(b === 5 && a > 12, `the buyers open from ${b} to ${a}`); }
  } else {
    await h.evaluate("document.querySelector('[role=tab][aria-selected=true]').focus(); 1"); const was = await h.evaluate("location.hash"); await key("ArrowRight", 39); const now = await h.evaluate("({ hash: location.hash, focus: document.activeElement?.id })"); say(now.hash !== was && now.focus === `tab-${now.hash.slice(1)}`, `the arrow keys turn the pages: ${JSON.stringify(now)}`);
    if (aip) {
      const at = () => h.evaluate("document.querySelector('#panel-return .answer b')?.textContent"); await h.evaluate("location.hash = 'return'; 1"); await sleep(300); const was = await at();
      await h.evaluate("document.querySelector('#panel-return .slide input').focus(); 1"); await key("ArrowLeft", 37); const now = await at(); say(was === "12.5%" && now !== was, `the terms move the return: ${was} to ${now}`);
      await press("#panel-return .reset button"); say((await at()) === was, "and it goes back"); return 0;
    }
    if (geo) { await h.evaluate("location.hash = 'map'; 1"); await sleep(300); await press("#panel-map .nm a"); const c = await h.evaluate("({ page: document.querySelector('[data-report-tab]').dataset.reportTab, top: document.getElementById(location.hash.slice(1))?.getBoundingClientRect().top })"); say(c.page === "startups" && c.top > -5 && c.top < 400, `a name on the map opens its profile: ${JSON.stringify(c)}`); return 0; }
    await h.evaluate("location.hash = 'trends'; 1"); await sleep(300); await h.evaluate("document.querySelector('#panel-trends [role=group]').focus(); 1"); await key("ArrowRight", 39); await key("ArrowRight", 39);
    const read = await h.evaluate("document.querySelector('#panel-trends [role=status]')?.innerText.replace(/\\s+/g, ' ')"); say(/^Feb 11\.12|Feb.*11\.19/.test(read ?? ""), `the arrow keys read a month: ${read}`);
  }
  return 0;
}, { width: w, height: phone ? 844 : 900 });
console.log(bad ? `${w}: ${bad} failed` : `${w}: all pass`);
process.exitCode = bad ? 1 : 0;
setTimeout(() => process.exit(), 300);
