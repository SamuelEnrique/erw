// Chain 985 (session 33001): plays each MP4 back in the browser and lays eight of its frames on one sheet, so that a
// recording is looked at before it is handed over. node docs/state/c985/tools/sheet.mjs <out folder> <file.mp4> ...
import fs from "node:fs";
import http from "node:http";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const { withBrowser } = await import(pathToFileURL(path.resolve(here, "..", "..", "..", "..", "site", "scripts", "browser.mjs")).href);
const [out, ...files] = process.argv.slice(2);
const srv = http.createServer((q, r) => {
  const i = Number(q.url.slice(2));
  if (q.url.startsWith("/v")) { const b = fs.readFileSync(files[i]); r.writeHead(200, { "Content-Type": "video/mp4", "Content-Length": b.length }); r.end(b); return; }
  r.writeHead(200, { "Content-Type": "text/html" }); r.end("<!doctype html><body style='margin:0'>");
});
await new Promise((r) => srv.listen(0, "127.0.0.1", r));
await withBrowser(async (h) => {
  await h.go(`http://127.0.0.1:${srv.address().port}/`);
  for (let i = 0; i < files.length; i += 1) {
    const r = await h.evaluate(`(async () => {
      const v = document.createElement('video'); v.muted = true;
      v.src = URL.createObjectURL(await (await fetch('/v${i}')).blob());
      await new Promise((ok, no) => { v.onloadeddata = ok; v.onerror = () => no(new Error('will not play: ' + v.error.message)); });
      const w = 640, hh = Math.round(w * v.videoHeight / v.videoWidth), c = document.createElement('canvas'); c.width = 2 * w; c.height = 4 * hh; const g = c.getContext('2d');
      for (let k = 0; k < 8; k += 1) { await new Promise((ok) => { v.onseeked = ok; v.currentTime = Math.min(v.duration - 0.02, (v.duration * k) / 7); }); g.drawImage(v, (k % 2) * w, Math.floor(k / 2) * hh, w, hh); }
      return { s: v.duration, w: v.videoWidth, h: v.videoHeight, png: c.toDataURL('image/jpeg', 0.85) };
    })()`);
    const f = path.join(out, `${path.basename(files[i], ".mp4")}_sheet.jpg`);
    fs.writeFileSync(f, Buffer.from(r.png.split(",")[1], "base64"));
    console.log(`${path.basename(files[i])}: plays, ${r.s.toFixed(2)} s, ${r.w} by ${r.h}`);
  }
  return 0;
});
srv.close();
setTimeout(() => process.exit(process.exitCode ?? 0), 800);  // do not wait for the browser to finish closing
