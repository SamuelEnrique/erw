// Energy Research Warehouse (ERW), chain 850: render a post film (src/PostFilm.tsx) from a spec, in the shapes asked for,
// each at scale 2 (a 2160 px wide master), with a still of its last frame beside it. Nothing is posted anywhere.
// Usage: node render_film.mjs <spec.json> <out folder> [x] [ig]
//   x   2160 x 2160 (LinkedIn and X: square)
//   ig  2160 x 3840 (Instagram Reels), the layout kept clear of the app's controls (safeTop, safeBottom, larger type)
// After rendering, each film goes through scripts/check_post_film.py; a film that fails is not offered.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { bundle } from "@remotion/bundler";
import { renderMedia, renderStill, selectComposition } from "@remotion/renderer";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const spec0 = JSON.parse(fs.readFileSync(path.resolve(args[0]), "utf-8"));
const out = path.resolve(args[1]);
const shapes = args.slice(2).length ? args.slice(2) : ["x", "ig"];
const SHAPES = {
  x: { height: 1080 },
  ig: { height: 1920, safeTop: 110, safeBottom: 250, scale: 1.12 },
};
fs.mkdirSync(out, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.join(HERE, "src", "postfilm-index.ts") });
for (const s of shapes) {
  if (!SHAPES[s]) throw new Error(`unknown shape ${s}`);
  const spec = { ...spec0, width: 1080, ...SHAPES[s], ...(spec0.shapes?.[s] ?? {}) };
  delete spec.shapes;
  const inputProps = { spec };
  const composition = await selectComposition({ serveUrl, id: "PostFilm", inputProps });
  const name = `${spec.id}_${s}`;
  await renderMedia({ composition, serveUrl, codec: "h264", muted: true, outputLocation: path.join(out, `${name}.mp4`), inputProps, scale: 2, crf: 14, x264Preset: "medium", concurrency: 2 });
  await renderStill({ composition, serveUrl, output: path.join(out, `${name}_thumb.png`), inputProps, frame: composition.durationInFrames - 1, scale: 2 });
  console.log(`${name}.mp4 ${spec.width * 2} x ${spec.height * 2} written`);
}
