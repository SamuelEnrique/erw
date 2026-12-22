// Energy Research Warehouse (ERW), chain 990: is the network drawn once a phone's reader scrolls to it? The drawing loads
// only when its box is within 200 px of the screen, so a whole-page picture taken from the top shows an empty box.
//   node docs/state/c990/tools/net_scroll.mjs <base> <out.jpg>
import fs from "node:fs";
import { withBrowser } from "../../../../site/scripts/browser.mjs";
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*"] });
  await h.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 1 });
  await h.send("Emulation.setDeviceMetricsOverride", { width: 390, height: 844, deviceScaleFactor: 1, mobile: true });
  await h.go(`${process.argv[2]}/grid?view=network`); await h.sleep(1500);
  const canvases = () => h.evaluate("JSON.stringify([...document.querySelectorAll('main canvas')].map((c)=>{const r=c.getBoundingClientRect();return [Math.round(r.top),Math.round(r.width),Math.round(r.height)]}))");
  console.log("at the top:", await canvases());
  for (let i = 0; i < 3; i++) {
    await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x: 195, y: 700 }] });
    for (let y = 680; y >= 340; y -= 20) { await h.send("Input.dispatchTouchEvent", { type: "touchMove", touchPoints: [{ x: 195, y }] }); await h.sleep(16); }
    await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] }); await h.sleep(500);
  }
  for (const s of [1, 3]) { await h.sleep(s * 1000); console.log(`after the scroll, ${s} s more:`, await canvases(), "scrolled", await h.evaluate("Math.round(scrollY)")); }
  const p = await h.send("Page.captureScreenshot", { format: "jpeg", quality: 75 });
  fs.writeFileSync(process.argv[3], Buffer.from((p.result ?? p).data, "base64"));
}, { width: 390, height: 844 });
