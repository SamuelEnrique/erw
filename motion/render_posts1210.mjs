// Energy Research Warehouse (ERW), chain 835 (10 December 2026): stills and videos of the posts of 10 December in three
// shapes, at scale 2. Nothing is posted anywhere.
// Shapes: linkedin = 1080 x 1350, x = 1080 x 1080, ig = 1080 x 1920 laid out for Instagram Reels (the layout fills the
// tall frame; the header starts 130 px lower and the rule sits 200 px higher, clear of the app's buttons and caption).
// Usage:
//   node render_posts1210.mjs stills <out_dir> <frames: 0,30,150,last> <shapes: linkedin,x,ig> <spec.json> [...]
//   node render_posts1210.mjs video  <out_root> <shapes> <spec.json> [...]
//     writes <out_root>/<post>/<post>_<option>_<shape>.mp4 and <post>_<option>_<shape>_thumb.png (the last frame)
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const [mode, outArg, ...rest] = process.argv.slice(2);
const out = path.resolve(outArg);
let framesArg = null;
if (mode === "stills") framesArg = rest.shift();
const shapes = rest.shift().split(",");
const files = rest;
const SHAPE = {
  linkedin: { height: 1350 },
  x: { height: 1080 },
  ig: { height: 1920, safeTop: 130, safeBottom: 200 },
};
const conc = +(process.env.RENDER_CONCURRENCY || 3);
const serveUrl = await bundle({ entryPoint: path.join(HERE, "src", "posts1210-index.ts") });
for (const file of files) {
  const base = JSON.parse(fs.readFileSync(path.resolve(file), "utf-8"));
  for (const sh of shapes) {
    const spec = { ...base, ...SHAPE[sh], ...(base.shapes?.[sh] ?? {}) };
    delete spec.shapes;
    const inputProps = { spec };
    const composition = await selectComposition({ serveUrl, id: "Posts1210", inputProps });
    const last = composition.durationInFrames - 1;
    if (mode === "stills") {
      fs.mkdirSync(out, { recursive: true });
      const frames = framesArg.split(",").map((x) => (x === "last" ? last : +x));
      for (const fr of frames) {
        const o = path.join(out, `${base.id}_${sh}_f${String(fr).padStart(3, "0")}.png`);
        await renderStill({ composition, serveUrl, output: o, inputProps, frame: fr, scale: sh === "ig" ? 1 : 1 });
        console.log(o);
      }
    } else {
      const dir = path.join(out, base.post);
      fs.mkdirSync(dir, { recursive: true });
      const name = `${base.post}_${base.option}_${sh}`;
      await renderMedia({ composition, serveUrl, codec: "h264", muted: true, outputLocation: path.join(dir, `${name}.mp4`), inputProps, scale: 2, crf: 16, x264Preset: "medium", concurrency: conc });
      await renderStill({ composition, serveUrl, output: path.join(dir, `${name}_thumb.png`), inputProps, frame: last, scale: 2 });
      console.log(path.join(dir, name));
    }
  }
}
