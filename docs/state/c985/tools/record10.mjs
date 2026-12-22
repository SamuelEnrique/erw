// Energy Research Warehouse (ERW), chain 985 (session 33001): a ten-second recording of a design page, with nothing to install.
//
//   node docs/state/c985/tools/record10.mjs <name=url[@warm ms]> ... --out <folder> [--w 1280] [--h 800] [--seconds 10]
//
// 300 pictures of the real page, one a thirtieth of a second of the page's own clock (the clock of motion/demos/record.mjs:
// held while a picture is taken, moved by exactly 1/30 s before the next), so what moves, moves at its true speed. The
// pictures are then encoded as H.264 by the browser itself (WebCodecs) and written as an MP4 by the short writer below.
import fs from "node:fs";
import http from "node:http";
import path from "node:path";
import os from "node:os";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(here, "..", "..", "..", "..");
const { withBrowser, sleep } = await import(pathToFileURL(path.join(ROOT, "site", "scripts", "browser.mjs")).href);
const CLOCK = /const CLOCK = `([\s\S]*?)`;/.exec(fs.readFileSync(path.join(ROOT, "motion", "demos", "record.mjs"), "utf-8"))[1];
const args = process.argv.slice(2);
const flag = (k, d) => { const i = args.indexOf(k); if (i < 0) return d; const v = args[i + 1]; args.splice(i, 2); return v; };
const out = flag("--out", "."), W = Number(flag("--w", 1280)), H = Number(flag("--h", 800)), FPS = 30, N = Number(flag("--seconds", 10)) * FPS;
fs.mkdirSync(out, { recursive: true });

// ---- the encoder page: fetches the pictures one at a time, answers with the coded frames
const PAGE = `<!doctype html><title>encoder</title><script>
window.encode = async (n, w, h, fps) => {
  const parts = [], sizes = [], keys = []; let avcc = null, bad = null;
  const enc = new VideoEncoder({ error: (e) => { bad = String(e); }, output: (c, m) => { if (m && m.decoderConfig && m.decoderConfig.description) avcc = new Uint8Array(m.decoderConfig.description).slice(); const b = new Uint8Array(c.byteLength); c.copyTo(b); parts.push(b); sizes.push(b.length); keys.push(c.type === 'key'); } });
  enc.configure({ codec: 'avc1.640028', width: w, height: h, bitrate: 5_000_000, framerate: fps, avc: { format: 'avc' }, latencyMode: 'quality' });
  for (let i = 0; i < n; i += 1) {
    const bmp = await createImageBitmap(await (await fetch('/f/' + i)).blob());
    const f = new VideoFrame(bmp, { timestamp: Math.round(i * 1e6 / fps), duration: Math.round(1e6 / fps) });
    enc.encode(f, { keyFrame: i % 60 === 0 }); f.close(); bmp.close();
    while (enc.encodeQueueSize > 4) await new Promise((r) => setTimeout(r, 5));
    if (bad) throw new Error(bad);
  }
  await enc.flush(); enc.close();
  await fetch('/meta', { method: 'POST', body: JSON.stringify({ sizes, keys, avcc: [...avcc] }) });
  await fetch('/data', { method: 'POST', body: new Blob(parts) });
  return parts.length;
};</script>`;

// ---- a small MP4: one H.264 track, constant frame rate, everything in one chunk
const u32 = (...v) => { const b = Buffer.alloc(4 * v.length); v.forEach((x, i) => b.writeUInt32BE(x >>> 0, 4 * i)); return b; };
const u16 = (...v) => { const b = Buffer.alloc(2 * v.length); v.forEach((x, i) => b.writeUInt16BE(x, 2 * i)); return b; };
const box = (t, ...c) => { const body = Buffer.concat(c.map((x) => (typeof x === "string" ? Buffer.from(x, "latin1") : Buffer.from(x)))); return Buffer.concat([u32(body.length + 8), Buffer.from(t, "latin1"), body]); };
const MATRIX = u32(0x10000, 0, 0, 0, 0x10000, 0, 0, 0, 0x40000000);
function mp4(data, { sizes, keys, avcc }) {
  const n = sizes.length, scale = FPS * 512, dur = n * 512, ftyp = box("ftyp", "isom", u32(512), "isomiso2avc1mp41");
  const moov = (offset) => box("moov",
    box("mvhd", u32(0, 0, 0, scale, dur, 0x10000), u16(0x100, 0), u32(0, 0), MATRIX, u32(0, 0, 0, 0, 0, 0, 2)),
    box("trak", box("tkhd", u32(3, 0, 0, 1, 0, dur, 0, 0), u16(0, 0, 0, 0), MATRIX, u32(W * 65536, H * 65536)),
      box("mdia", box("mdhd", u32(0, 0, 0, scale, dur), u16(0x55c4, 0)), box("hdlr", u32(0, 0), "vide", u32(0, 0, 0), "video\0"),
        box("minf", box("vmhd", u32(1), u16(0, 0, 0, 0)), box("dinf", box("dref", u32(0, 1), box("url ", u32(1)))),
          box("stbl",
            box("stsd", u32(0, 1), box("avc1", u32(0), u16(0, 1, 0, 0), u32(0, 0, 0), u16(W, H), u32(0x480000, 0x480000, 0), u16(1), Buffer.alloc(32), u16(24, 0xffff), box("avcC", avcc))),
            box("stts", u32(0, 1, n, 512)), box("stss", u32(0, keys.filter(Boolean).length, ...keys.flatMap((k, i) => (k ? [i + 1] : [])))),
            box("stsc", u32(0, 1, 1, n, 1)), box("stsz", u32(0, 0, n, ...sizes)), box("stco", u32(0, 1, offset)))))));
  const at = ftyp.length + moov(0).length + 8;
  return Buffer.concat([ftyp, moov(at), u32(data.length + 8), Buffer.from("mdat"), data]);
}

for (const a of args) {
  const [name, rest] = a.split(/=(.*)/s), [url, warm] = rest.split("@"), t0 = Date.now();
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "erw-rec-"));
  let meta = null, data = null;
  const srv = http.createServer((q, r) => {
    if (q.method === "POST") { const c = []; q.on("data", (d) => c.push(d)); q.on("end", () => { const b = Buffer.concat(c); if (q.url === "/meta") meta = JSON.parse(b.toString()); else data = b; r.end("ok"); }); return; }
    const m = /^\/f\/(\d+)$/.exec(q.url);
    if (m) { r.writeHead(200, { "Content-Type": "image/jpeg" }); r.end(fs.readFileSync(path.join(dir, `${m[1]}.jpg`))); return; }
    r.writeHead(200, { "Content-Type": "text/html" }); r.end(PAGE);
  });
  await new Promise((r) => srv.listen(0, "127.0.0.1", r));
  await withBrowser(async (h) => {
    await h.send("Network.setBlockedURLs", { urls: ["*/api/usage*", "*/api/ask*", "*/api/thesis*"] });
    await h.send("Emulation.setDeviceMetricsOverride", { width: W, height: H, deviceScaleFactor: 1, mobile: W < 600 });
    await h.send("Page.addScriptToEvaluateOnNewDocument", { source: CLOCK });
    await h.go(url.startsWith("http") || url.startsWith("file:") ? url : `http://localhost:3985${url}`);
    await h.evaluate("document.fonts.ready.then(() => { const s = document.createElement('style'); s.textContent = 'nextjs-portal{display:none!important} ::-webkit-scrollbar{display:none}'; document.head.appendChild(s); return true; })");
    await sleep(Number(warm ?? 500));
    await h.evaluate("window.__erwClock.start()");
    for (let i = 0; i < N; i += 1) {
      await h.evaluate(`(window.__erwClock.tick(${1000 / FPS}), new Promise((r) => window.__erwClock.real.raf(() => r(1))))`);
      const p = await h.send("Page.captureScreenshot", { format: "jpeg", quality: 92, optimizeForSpeed: true });
      fs.writeFileSync(path.join(dir, `${i}.jpg`), Buffer.from(p.data, "base64"));
    }
    const shot = Date.now();
    await h.go(`http://127.0.0.1:${srv.address().port}/`);
    const n = await h.evaluate(`window.encode(${N}, ${W}, ${H}, ${FPS})`);
    fs.writeFileSync(path.join(out, `${name}.mp4`), mp4(data, meta));
    // played back once by the browser, so that a file nobody can open is never handed over
    console.log(`${name}.mp4: ${n} frames, ${(fs.statSync(path.join(out, `${name}.mp4`)).size / 1e6).toFixed(2)} MB; pictures ${((shot - t0) / 1000).toFixed(0)} s, coded ${((Date.now() - shot) / 1000).toFixed(0)} s`);
    return 0;
  }, { width: W, height: H });
  srv.close();
  fs.rmSync(dir, { recursive: true, force: true });
}
