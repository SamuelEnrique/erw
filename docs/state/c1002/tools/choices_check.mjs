// Energy Research Warehouse (ERW), chain 1002 (session 44045): the tool pages in the look on a phone: the answer first, the choices behind one bar.
//   node docs/state/c1002/tools/choices_check.mjs     (a local site on port 3902, unlocked with the chain's local token)
// For each page with a panel: it is out of the way, the bar opens it over the page with the focus in it, a field can be reached, Escape
// shuts it and gives the focus back, and at 1440 the panel stands and the bar does not. Exit 0 all pass, 1 a fault.
import { createHash } from "node:crypto"; import { withBrowser } from "../../../../site/scripts/browser.mjs";
const BASE = "http://localhost:3902", wait = (ms) => new Promise((r) => setTimeout(r, ms)); let bad = 0; const say = (ok, s) => { if (!ok) bad = 1; console.log((ok ? "ok   " : "FAIL ") + s); };
await withBrowser(async (h) => {
  await h.send("Network.setCookie", { name: "erw_internal", value: createHash("sha256").update("erw-internal-view:c1002-local-only").digest("hex"), url: BASE, httpOnly: true }); await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  const size = (w) => h.send("Emulation.setDeviceMetricsOverride", { width: w, height: w < 500 ? 844 : 900, deviceScaleFactor: 1, mobile: w < 500 });
  for (const p of ["curtailment", "queue", "generators", "batteries", "datacenters", "map", "companies"]) {
    await size(390); await h.go(`${BASE}/design/look/${p}`); await wait(2500);
    const see = () => h.evaluate(`(() => { const p = document.querySelector('[data-choices]'), b = document.querySelector('.choices-bar'); return { panel: p ? getComputedStyle(p).display : null, at: p?.dataset.choices, bar: b ? getComputedStyle(b).display : null, says: b?.textContent, inside: Boolean(p && p.contains(document.activeElement)), onbar: document.activeElement === b, fields: p ? [...p.querySelectorAll('input,select,a,button')].filter((q) => q.getClientRects().length).length : 0, side: document.documentElement.scrollWidth > innerWidth }; })()`);
    const a = await see(); say(a.panel === "none" && a.bar === "flex" && !a.side, `${p} 390: the panel is out of the way (${JSON.stringify(a)})`); if (!a.at) continue;
    await h.evaluate("document.querySelector('.choices-bar').click()"); await wait(300); const b = await see(); say(b.panel !== "none" && b.inside && b.fields > 0, `${p} 390: the bar opens it, ${b.fields} fields and links, "${b.says}"`);
    await h.send("Input.dispatchKeyEvent", { type: "keyDown", key: "Escape", code: "Escape", windowsVirtualKeyCode: 27 }); await wait(200); const c = await see(); say(c.panel === "none" && c.onbar, `${p} 390: Escape shuts it and the bar has the focus`);
    await size(1440); await wait(400); const d = await see(); say(d.panel !== "none" && d.bar === "none", `${p} 1440: the panel stands and there is no bar`);
  }
});
console.log(bad ? "a fault" : "all pass"); process.exitCode = bad;
