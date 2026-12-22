// Energy Research Warehouse (ERW), chain 990: the drawn width of every chart in a live page, not in a picture of the whole page.
//   node docs/state/c990/tools/widths.mjs <base> <page,page,...>
import { withBrowser } from "../../../../site/scripts/browser.mjs";
await withBrowser(async (h) => {
  for (const p of process.argv[3].split(",")) for (const w of [1280, 390]) {
    await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: 844, deviceScaleFactor: 1, mobile: w < 500 });
    await h.go(process.argv[2] + p); await h.sleep(1800);
    console.log(p, w, await h.evaluate("[...document.querySelectorAll('main svg')].map((s)=>{const r=s.getBoundingClientRect(),q=(s.closest('section,figure,div[class*=overflow]')||s.parentElement).getBoundingClientRect();return r.width<120?null:Math.round(r.width)+'x'+Math.round(r.height)+' in '+Math.round(q.width)}).filter(Boolean).join(' | ')"));
  }
}, { width: 1280, height: 844 });
