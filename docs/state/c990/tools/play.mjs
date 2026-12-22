// Energy Research Warehouse (ERW), chain 990: play the battery game once at each mode, at 390 px with a finger, and look.
//
//   node docs/state/c990/tools/play.mjs <base> <out-dir>
//
// Every call to /api/ is blocked, so nothing is written to the game's tables: the game then says that its server did not
// answer, which is what this script expects to see at the end of a day, and the reason it gives is printed.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const { withBrowser } = await import(pathToFileURL(path.resolve(here, "../../../../site/scripts/browser.mjs")).href);
const [base, out] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });

const shot = async (h, name) => { const r = await h.send("Page.captureScreenshot", { format: "jpeg", quality: 60 }); fs.writeFileSync(path.join(out, name), Buffer.from((r.result ?? r).data, "base64")); };
const words = (h) => h.evaluate("(document.querySelector('main')||document.body).innerText.replace(/\\s+/g,' ').slice(0,900)");
const click = (h, text) => h.evaluate(`(() => { const b=[...document.querySelectorAll('button')].find((e)=>e.innerText.trim().startsWith(${JSON.stringify(text)})&&!e.disabled); if(!b) return false; b.scrollIntoView({block:'center'}); b.click(); return true; })()`);

await Promise.all(["Easy", "Normal", "Hard"].map((mode) => withBrowser(async (h) => {
  const log = [];
  try {
    await h.send("Network.enable");
    await h.send("Network.setBlockedURLs", { urls: ["*/api/*"] });
    await h.send("Emulation.setDeviceMetricsOverride", { width: 390, height: Number(process.env.H ?? 844), deviceScaleFactor: 1, mobile: true });   // the window alone is never under 500 px wide
    await h.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 1 });
    await h.go(`${base}/play/battery`);
    await h.sleep(2500);
    log.push(`mode ${await click(h, mode)}`);
    await h.sleep(400);
    log.push(`start ${await click(h, "Start")}`);
    await h.sleep(1500);
    log.push(`start now ${await click(h, "Start now")}`);
    await h.sleep(1500);
    await shot(h, `play_${mode}_a.jpg`);
    const box = await h.evaluate("(() => { const b=[...document.querySelectorAll('button')].find((e)=>/charge/i.test(e.innerText.trim())); if(!b) return null; const r=b.getBoundingClientRect(); return {x:r.x+r.width/2,y:r.y+r.height/2,vis:r.top>=0&&r.bottom<=innerHeight,t:b.innerText}; })()");
    log.push(`charge button ${JSON.stringify(box)} at ${await h.evaluate("innerWidth+' x '+innerHeight+', price at y '+Math.round([...document.querySelectorAll('div,span')].find((e)=>/USD\\/MWh now$/.test(e.innerText?.trim()??''))?.getBoundingClientRect().top)")}`);
    if (box) {
      await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x: box.x, y: box.y }] });
      await h.sleep(2500);
      log.push(`held ${(await words(h)).slice(0, 260)}`);
      await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] });
    }
    await h.sleep(500);
    await shot(h, `play_${mode}_b.jpg`);
    for (let i = 0; i < 30; i += 1) { await h.sleep(4000); if (await h.evaluate("[...document.querySelectorAll('button')].some((e)=>/^Play again/.test(e.innerText.trim()))")) { log.push(`ended after ${(i + 1) * 4} s more`); break; } }
    await shot(h, `play_${mode}_c.jpg`);
    log.push(`end: ${await words(h)}`);
  } catch (e) { log.push(`ERR ${e.message}`); }
  console.log(`== ${mode}\n${log.join("\n")}`);
}, { width: 390, height: 844 })));
