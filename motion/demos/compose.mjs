// Energy Research Warehouse (ERW), session 11801 (chain 790): a demo's frames (record.mjs) made into its two options.
//
//   node motion/demos/compose.mjs <demo> <frames folder> <out folder> --modules <folder of motion's node_modules> [--options A,B]
//
//   A, the page alone     the recording full frame, 1080 x 1080; the tool's name on the first half second, the ERW mark and
//                         the address on the last second (a band along the bottom, over the page)
//   B, the approved look  the same frames set inside the frame of Samuel's posts, 1080 x 1350: the header, the title and the
//                         source line with the sizes, places, colors and faces of motion/src/Post.tsx (which is not changed)
//
// Each as an MP4 (H.264, 30 frames a second) and a looping GIF (720 px wide, 15 frames a second). The bands are drawn in the
// machine's own Chrome with the faces motion/package.json names; the encoder is the one Remotion brings. Nothing is drawn
// over the page but the bands.
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { withBrowser, sleep } from "../../site/scripts/browser.mjs";
import { DEMOS } from "./demos.mjs";

const [name, framesDir, outDir, ...more] = process.argv.slice(2);
const opt = (f, d) => (more.includes(f) ? more[more.indexOf(f) + 1] : d);
const modules = opt("--modules", path.resolve("motion/node_modules"));
const options = opt("--options", "A,B").split(",");
const demo = DEMOS[name];
const FF = fs.readdirSync(path.join(modules, "@remotion")).filter((d) => d.startsWith("compositor-")).map((d) => path.join(modules, "@remotion", d)).find((d) => fs.existsSync(path.join(d, "ffmpeg.exe")) || fs.existsSync(path.join(d, "ffmpeg")));
const ffmpeg = (args) => execFileSync(path.join(FF, fs.existsSync(path.join(FF, "ffmpeg.exe")) ? "ffmpeg.exe" : "ffmpeg"), ["-hide_banner", "-loglevel", "error", "-y", ...args], { stdio: "inherit" });
fs.mkdirSync(outDir, { recursive: true });

const face = (pkg, family, weight) => {
  const f = path.join(modules, "@fontsource", pkg, "files", `${pkg}-latin-${weight}-normal.woff2`);
  return `@font-face{font-family:"${family}";font-weight:${weight};src:url(data:font/woff2;base64,${fs.readFileSync(f).toString("base64")}) format("woff2")}`;
};
const CSS = `${face("source-serif-4", "Source Serif 4", 600)}${face("ibm-plex-sans", "IBM Plex Sans", 400)}${face("ibm-plex-mono", "IBM Plex Mono", 500)}
*{margin:0;box-sizing:border-box}html,body{background:transparent;color:#2E2D29;font-family:"IBM Plex Sans"}`;
// the header of motion/src/Post.tsx: ERW in cardinal serif, Research in ink sans lifted 2.5 px
const HEAD = `<span style="font-family:'Source Serif 4';font-weight:600;font-size:34px;color:#8C1515">ERW</span><span style="font-size:32.5px;position:relative;top:-2.5px;margin-left:10px">Research</span>`;
// the mark of motion/src/Frame.tsx (docs/brand.md)
const MARK = `<svg width="64" height="64" viewBox="0 0 24 24"><rect width="24" height="24" fill="#8C1515"/><rect x="4" y="3" width="3" height="18" fill="#fff"/><rect x="4" y="3" width="14" height="3" fill="#fff"/><rect x="4" y="10.5" width="11" height="3" fill="#fff"/><rect x="4" y="18" width="17" height="3" fill="#fff"/></svg>`;
const band = (inner) => `<div style="position:absolute;left:0;right:0;bottom:0;height:200px;background:#F7F3EA;border-top:2px solid #E3DED1;padding:0 48px;display:flex;flex-direction:column;justify-content:center">${inner}</div>`;
const PAGES = {
  name: [1080, 1080, band(`<div style="line-height:1">${HEAD}</div><div style="font-family:'Source Serif 4';font-weight:600;font-size:62px;line-height:1.1;margin-top:18px">${demo.title}</div>`)],
  end: [1080, 1080, band(`<div style="display:flex;align-items:center;gap:26px">${MARK}<div><div style="font-family:'Source Serif 4';font-weight:600;font-size:40px;line-height:1.15">${demo.title}</div><div style="font-size:28px;line-height:1.35;color:#2E2D29">${demo.address}</div></div></div>`)],
  frame: [1080, 1350, `<div style="position:absolute;inset:0;background:#F7F3EA"></div>
<div style="position:absolute;left:72px;top:64px;line-height:1;display:flex;align-items:baseline">${HEAD}</div>
<div style="position:absolute;left:72px;right:72px;top:126px;font-family:'Source Serif 4';font-weight:600;font-size:62px;line-height:1.1">${demo.title}</div>
<div style="position:absolute;left:72px;right:72px;top:1198px;height:2px;background:#E3DED1"></div>
<div style="position:absolute;left:72px;right:72px;top:1222px;font-size:21px;line-height:1.42;color:#6B675F">${demo.source}</div>`],
};
await withBrowser(async (b) => {
  for (const [k, [w, h, html]] of Object.entries(PAGES)) {
    await b.send("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: false });
    await b.send("Emulation.setDefaultBackgroundColorOverride", { color: { r: 0, g: 0, b: 0, a: 0 } });
    await b.go("about:blank");
    await b.evaluate(`document.documentElement.innerHTML = ${JSON.stringify(`<head><style>${CSS}</style></head><body>${html}</body>`)}; Promise.all(['600 62px "Source Serif 4"', '400 24px "IBM Plex Sans"', '500 24px "IBM Plex Mono"'].map((f) => document.fonts.load(f))).then((r) => r.every((x) => x.length > 0))`)
      .then((ok) => { if (!ok) throw new Error("a face did not load"); });
    await sleep(200);
    const s = await b.send("Page.captureScreenshot", { format: "png" });
    fs.writeFileSync(path.join(framesDir, `band_${k}.png`), Buffer.from(s.data, "base64"));
  }
}, { width: 1080, height: 1350 });

const x264 = ["-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart"];
const gif = (laid, to) => {
  const g = ["-framerate", "15", "-i", path.join(laid, "g%04d.png")], pal = path.join(laid, "palette.png");
  ffmpeg([...g, "-vf", "palettegen=max_colors=160:stats_mode=full", "-frames:v", "1", pal]);
  ffmpeg([...g, "-i", pal, "-filter_complex", "[0:v][1:v]paletteuse=dither=none:diff_mode=rectangle", "-loop", "0", to]);
};
const out = (o, ext) => path.join(outDir, `${name}_${o}.${ext}`);
for (const o of options) {
  const laid = path.join(framesDir, `laid_${o}`);
  execFileSync(opt("--python", "python"), ["motion/demos/composite.py", framesDir, laid, o], { stdio: "inherit" });
  ffmpeg(["-framerate", "30", "-i", path.join(laid, "f%04d.png"), ...x264, out(o, "mp4")]);
  gif(laid, out(o, "gif"));
  fs.rmSync(laid, { recursive: true, force: true });
}
for (const f of fs.readdirSync(outDir).filter((f) => f.startsWith(`${name}_`))) console.log(f, fs.statSync(path.join(outDir, f)).size);
