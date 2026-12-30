// Energy Research Warehouse (ERW), chain 985 (session 33015): does a film end where its page ends? The film's last frame is laid against the page after
// the same ten seconds of the same held clock, asked for outright.   node docs/state/c985/tools/last_frame.mjs <folder> <name> ...
// Prints the share of pixels that differ; a film whose last step is missing stands out (whole words and bars move). Exit 1 over 0.15 percent, or when the film's frame cannot be read
// (short of memory, Chrome can say a seek is over before the frame is there: a black frame is asked for again, up to twelve times).
import fs from "node:fs"; import http from "node:http"; import path from "node:path"; import { fileURLToPath, pathToFileURL } from "node:url";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..", "..", ".."), { withBrowser, sleep } = await import(pathToFileURL(path.join(ROOT, "site", "scripts", "browser.mjs")).href);
const CLOCK = /const CLOCK = `([\s\S]*?)`;/.exec(fs.readFileSync(path.join(ROOT, "motion", "demos", "record.mjs"), "utf-8"))[1], [dir, ...names] = process.argv.slice(2);
let shot = null, bad = 0;
const srv = http.createServer((q, r) => { const film = /^\/v\/([\w-]+)$/.exec(q.url); if (film) { const b = fs.readFileSync(path.join(dir, `${film[1]}.mp4`)); r.writeHead(200, { "Content-Type": "video/mp4", "Content-Length": b.length }); r.end(b); } else if (q.url.startsWith("/s")) { r.writeHead(200, { "Content-Type": "image/png" }); r.end(shot); } else { r.writeHead(200, { "Content-Type": "text/html" }); r.end("<!doctype html>"); } });
await new Promise((r) => srv.listen(0, "127.0.0.1", r));
await withBrowser(async (h) => {
  await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
  await h.send("Emulation.setDeviceMetricsOverride", { width: 1280, height: 800, deviceScaleFactor: 1, mobile: false });
  await h.send("Page.addScriptToEvaluateOnNewDocument", { source: CLOCK });
  for (const name of names) {
    await h.go(`http://localhost:3985/design/${name}`);
    await h.evaluate("document.fonts.ready.then(() => { const s = document.createElement('style'); s.textContent = 'nextjs-portal{display:none!important} ::-webkit-scrollbar{display:none}'; document.head.appendChild(s); return true; })");
    await sleep(300); await h.evaluate("window.__erwClock.start()");
    await h.evaluate("(async () => { const c = window.__erwClock; for (let i = 0; i < 300; i += 1) { c.tick(1000 / 30); await new Promise((r) => c.real.raf(() => c.real.st(r, 0))); } return 1; })()");
    await sleep(150); shot = Buffer.from((await h.send("Page.captureScreenshot", { format: "png" })).data, "base64");
    await h.go(`http://127.0.0.1:${srv.address().port}/`);
    const pct = await h.evaluate(`(async () => { const v = document.createElement('video'); v.muted = true; v.src = URL.createObjectURL(await (await fetch('/v/${name}')).blob()); await new Promise((ok, no) => { v.onloadeddata = ok; v.onerror = () => no(new Error('will not play')); }); await new Promise((ok) => { v.onseeked = ok; v.currentTime = v.duration - 0.02; });
      let seen = null; const read = (x) => { const c = document.createElement('canvas'); c.width = 1280; c.height = 800; const g = c.getContext('2d'); g.drawImage(x, 0, 0, 1280, 800); return g.getImageData(0, 0, 1280, 800).data; }, dark = (d) => { let s = 0; for (let i = 0; i < d.length; i += 4000) s += d[i]; return s / (d.length / 4000) < 40; }; seen = read(v); for (let k = 0; k < 12 && dark(seen); k += 1) { await new Promise((ok) => setTimeout(ok, 250)); await new Promise((ok) => { v.onseeked = ok; v.currentTime = v.duration - 0.02 - 0.001 * (k + 1); }); seen = read(v); } if (dark(seen)) return -1;
      const a = seen, b = read(await createImageBitmap(await (await fetch('/s?' + Math.random())).blob()));
      let n = 0; for (let i = 0; i < a.length; i += 4) if (Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) > 180) n += 1; return 100 * n / (a.length / 4); })()`);
    if (pct > 0.15 && process.env.KEEP) fs.writeFileSync(path.join(process.env.KEEP, `${name}_page.png`), shot);
    if (pct > 0.15 || pct < 0) bad += 1; console.log(pct < 0 ? `UNREAD ${name}: the film's last frame came out black twelve times` : `${pct > 0.15 ? "LOOK" : "ok  "} ${name}: ${pct.toFixed(3)} percent of pixels differ`);
  }
});
srv.close(); process.exitCode = bad ? 1 : 0;
setTimeout(() => process.exit(process.exitCode ?? 0), 800);  // do not wait for the browser to finish closing
