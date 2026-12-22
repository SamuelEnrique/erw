// Energy Research Warehouse (ERW), chain 990: does the EV game's chart answer a finger, and do its controls move the answer?
//   node docs/state/c990/tools/ev_tap.mjs <base>
import { withBrowser } from "../../../../site/scripts/browser.mjs";
await withBrowser(async (h) => {
  await h.send("Emulation.setDeviceMetricsOverride", { width: 390, height: 664, deviceScaleFactor: 1, mobile: true });
  await h.send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 1 });
  await h.go(`${process.argv[2]}/play/ev`);
  await h.sleep(2500);
  const text = () => h.evaluate("(document.querySelector('main')||document.body).innerText.replace(/\\s+/g,' ')");
  const before = await text();
  console.log("controls", await h.evaluate("JSON.stringify([...document.querySelectorAll('main input, main select')].slice(0,14).map((e)=>[e.type,e.name||e.id||e.getAttribute('aria-label'),e.value]))"));
  const moved = await h.evaluate("(() => { const e=document.querySelector('main input[type=range]'); if(!e) return 'no slider'; const s=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set; s.call(e, e.max); e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true})); return e.value; })()");
  await h.sleep(600);
  const after = await text();
  console.log("slider to", moved, "text changed", before !== after);
  const box = await h.evaluate("(() => { const s=[...document.querySelectorAll('main svg')].map((e)=>[e,e.getBoundingClientRect()]).filter(([,r])=>r.width>200)[0]; if(!s) return null; s[0].scrollIntoView({block:'center'}); const r=s[0].getBoundingClientRect(); return {x:r.x+r.width*0.6,y:r.y+r.height*0.5,w:r.width,h:r.height,cls:s[0].getAttribute('class')}; })()");
  console.log("chart", JSON.stringify(box));
  const a = await text();
  await h.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [{ x: box.x, y: box.y }] });
  await h.sleep(500);
  const held = await text();
  await h.send("Input.dispatchTouchEvent", { type: "touchMove", touchPoints: [{ x: box.x - 60, y: box.y }] });
  await h.sleep(500);
  const drag = await text();
  await h.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] });
  console.log("press answers", a !== held, "drag answers", held !== drag);
}, { width: 390, height: 664 });
