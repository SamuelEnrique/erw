// Energy Research Warehouse (ERW), chain 990: where the battery game's two buttons stand on a phone when a finger starts it.
// play.mjs centred "Start now" before pressing it, which moved the page; here the reader scrolls only as far as the button needs.
//   node docs/state/c990/tools/play_tap.mjs <base>
import { withBrowser } from "../../../../site/scripts/browser.mjs";
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/play*"] });
  await h.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 1 });
  const find = (re) => h.evaluate(`(() => { const b=[...document.querySelectorAll('main button, main label, main [role=radio]')].filter((e)=>${re}.test(e.innerText||'')&&e.getBoundingClientRect().height>0)[0]; if(!b) return null; b.scrollIntoView({block:'nearest'}); const r=b.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2,t:b.innerText.slice(0,40),top:Math.round(r.top),bottom:Math.round(r.bottom)}; })()`);
  const where = () => h.evaluate("JSON.stringify([...document.querySelectorAll('main button')].filter((e)=>/charge/i.test(e.innerText)&&e.getBoundingClientRect().height>0).map((e)=>{const r=e.getBoundingClientRect();return [e.innerText.slice(0,28),Math.round(r.top),Math.round(r.bottom)]}))+' scroll '+Math.round(scrollY)");
  const tap = async (p) => { await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x: p.x, y: p.y }] }); await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] }); };
  for (const H of [664, 844]) for (const mode of ["Easy", "Normal", "Hard"]) {
    await h.send("Emulation.setDeviceMetricsOverride", { width: 390, height: H, deviceScaleFactor: 1, mobile: true });
    await h.go(`${process.argv[2]}/play/battery`); await h.sleep(1500);
    const m = await find(`/^${mode}/i`); if (m) { await tap(m); await h.sleep(500); }
    const b0 = await find("/^start$/i"); if (b0) { await tap(b0); await h.sleep(700); }
    const s = await find("/start now/i"); if (!s) { console.log(H, mode, "no start button"); continue; }
    await tap(s); await h.sleep(900);
    const a = await where(); await h.sleep(5000);
    console.log(H, mode, m ? "mode pressed" : "mode not found", "| 1 s:", a, "| 6 s:", await where());
  }
}, { width: 390, height: 844 });
