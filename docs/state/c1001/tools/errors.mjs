// Chain 1001: the front page's console errors, at 1440. Exit 1 on any but React's own eval() note, which only the development server prints. Run from the repository root: node docs/state/c1001/tools/errors.mjs
import { createHash } from "node:crypto"; import { withBrowser, sleep, env } from "../../../../site/scripts/browser.mjs";
await withBrowser(async (h) => {
  for (const [name, value] of [["erw_internal", createHash("sha256").update(`erw-internal-view:${env("INTERNAL_COSTS_TOKEN")}`).digest("hex")], ["erw_view", "internal"]]) await h.send("Network.setCookie", { name, value, url: "http://localhost:3985" });
  await h.send("Emulation.setDeviceMetricsOverride", { width: 1440, height: 900, deviceScaleFactor: 1, mobile: false });
  await h.send("Page.addScriptToEvaluateOnNewDocument", { source: "window.__e=[];const o=console.error;console.error=(...a)=>{window.__e.push(a.map(x=>x&&x.stack?x.stack:String(x)).join(' ').slice(0,900));o(...a)};window.addEventListener('error',e=>window.__e.push('E '+e.message));window.addEventListener('unhandledrejection',e=>window.__e.push('R '+(e.reason&&e.reason.stack||e.reason)))" });
  await h.go("http://localhost:3985/design/front"); await h.wait("!!document.querySelector('.front')", 20000, "the page"); await sleep(3000);
  const e = (await h.evaluate("window.__e")).filter((x) => !x.startsWith("eval() is not supported")); console.log(e.length, "errors"); e.forEach((x) => console.log(x)); if (e.length) process.exitCode = 1;
});
