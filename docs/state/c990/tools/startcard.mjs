// Energy Research Warehouse (ERW), chain 990: does the finding's chart on /start and / draw when a reader reaches it?
import { withBrowser } from "../../../../site/scripts/browser.mjs";
await withBrowser(async (h) => {
  for (const p of ["/start", "/research"]) for (const w of [1280, 390]) for (const reduce of [false, true]) {
    await h.send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-reduced-motion", value: reduce ? "reduce" : "no-preference" }] });
    await h.send("Emulation.setDeviceMetricsOverride", { width: w, height: 800, deviceScaleFactor: 1, mobile: w < 500 });
    await h.go(process.argv[2] + p); await h.sleep(1200);
    const T = "(()=>{const s=[...document.querySelectorAll('main svg')].filter(x=>x.getBoundingClientRect().height>150)[0];return s?s.textContent.replace(/\\s+/g,' ').slice(0,260):'no chart'})()";
    const a = await h.evaluate(T);
    await h.evaluate("[...document.querySelectorAll('main svg')].filter(x=>x.getBoundingClientRect().height>150)[0]?.scrollIntoView({block:'center'})");
    await h.sleep(6000);
    const b = await h.evaluate(T);
    console.log(p, w, reduce ? "reduced motion" : "motion", "| changed", a !== b, "| after:", b.slice(0, 200));
  }
}, { width: 1280, height: 800 });
