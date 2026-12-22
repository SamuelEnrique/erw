// Chain 985 (session 33002): two promises of a design direction, checked in the page. 1. With "reduce motion" asked for, two
// pictures 1.5 s apart are the same. 2. Every control has a name and is at least 24 px (44 px on a phone's screen); links
// and numbers inside a line of text are left out, and so are the marks of a chart (data-bar), which are counted and named. Then: one h1, no text under 12 px, no sideways scroll.
//   node docs/state/c985/tools/still.mjs <path> ...
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const { withBrowser, sleep } = await import(pathToFileURL(path.resolve(here, "..", "..", "..", "..", "site", "scripts", "browser.mjs")).href);
let bad = 0;
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  for (const p of process.argv.slice(2)) for (const w of [1280, 390]) {
    await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: 800, deviceScaleFactor: 1, mobile: w < 600 });
    await h.send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: "reduce" }] });
    await h.go(`http://localhost:3985${p}`); await sleep(900);
    // the site's header first draws a short menu, then the full one: on a slow machine that is later than 0.9 s, and is no motion of the design
    for (let i = 0; i < 160 && !(await h.evaluate("(document.querySelector('header')?.innerText ?? '').includes('Economics')")); i += 1) await sleep(50);
    await h.evaluate("document.fonts.ready.then(() => true)"); await sleep(300);
    // the development server's own badge blinks in the corner: it is no part of the page
    await h.evaluate("(() => { const s = document.createElement('style'); s.textContent = 'nextjs-portal{display:none!important}'; document.head.appendChild(s); return 1; })()");
    const shot = async () => (await h.send("Page.captureScreenshot", { format: "png", clip: { x: 0, y: 0, width: w, height: 1600, scale: 1 }, captureBeyondViewport: true })).data;
    const a = await shot(); await sleep(1500); const still = a === (await shot());
    const r = await h.evaluate(`(() => { const root = document.querySelector('[data-design]'), out = []; let marks = 0; const min = ${w < 600 ? 44 : 24};
      for (const e of root.querySelectorAll('button, input, select, [tabindex="0"], a')) {
        const b = e.getBoundingClientRect(); if (!b.width) continue;
        const name = (e.getAttribute('aria-label') || (e.labels && e.labels[0] && e.labels[0].textContent) || e.textContent || '').trim();
        if (!name) out.push('no name: ' + e.outerHTML.slice(0, 90));
        const inline = getComputedStyle(e).display === 'inline' || e.tagName === 'A' || e.closest('p');
        if (e.dataset.bar) { marks += 1; if (root.dataset.design === 'home-b' && e.closest('table') && b.height < min - 0.5) out.push('small row ' + name); continue; }
        if (!inline && (b.height < min - 0.5 || b.width < 24)) out.push('small ' + Math.round(b.width) + 'x' + Math.round(b.height) + ': ' + name.slice(0, 40));
      }
      const small = new Set(); const t = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
      while (t.nextNode()) { const e = t.currentNode.parentElement; if (t.currentNode.data.trim() && e.getClientRects().length && parseFloat(getComputedStyle(e).fontSize) < 12) small.add(e.textContent.slice(0, 30)); }
      return { marks, out: [...new Set(out)], h1: document.querySelectorAll('h1').length, small: [...small].slice(0, 5), side: document.documentElement.scrollWidth > innerWidth }; })()`);
    const f = [...(still ? [] : ["moves with reduce motion asked for"]), ...r.out, ...(r.h1 === 1 ? [] : [`${r.h1} h1`]), ...r.small.map((s) => `under 12 px: ${s}`), ...(r.side ? ["sideways scroll"] : [])];
    bad += f.length;
    console.log(`${p} ${w}: ${f.length ? f.join(" | ") : "still, named, sized"}${r.marks ? ` (${r.marks} chart marks)` : ""}`);
  }
  return 0;
}, { width: 1280, height: 800 });
process.exitCode = bad ? 1 : 0;
setTimeout(() => process.exit(process.exitCode ?? 0), 800);  // do not wait for the browser to finish closing
