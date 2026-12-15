// Energy Research Warehouse (ERW), chain 920 (15 December 2026): the still of a post film's last frame, in the post
// shapes asked for, at scale 2. Nothing is posted anywhere.
// Usage: node render_stills.mjs <out folder> <spec.json> [spec.json ...]
//   sq   2160 x 2160 (square)
//   p45  2160 x 2700 (4:5)
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const [outArg, ...specs] = process.argv.slice(2);
const out = path.resolve(outArg);
const SHAPES = { sq: { height: 1080 }, p45: { height: 1350 } };
fs.mkdirSync(out, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.join(HERE, "src", "postfilm-index.ts") });
for (const file of specs) {
  const spec0 = JSON.parse(fs.readFileSync(path.resolve(file), "utf-8"));
  for (const [s, shape] of Object.entries(SHAPES)) {
    const spec = { ...spec0, width: 1080, ...shape, ...(spec0.shapes?.[s] ?? {}) };
    delete spec.shapes;
    const inputProps = { spec };
    const composition = await selectComposition({ serveUrl, id: "PostFilm", inputProps });
    const name = `${spec.id}_${s}.png`;
    await renderStill({ composition, serveUrl, output: path.join(out, name), inputProps, frame: composition.durationInFrames - 1, scale: 2 });
    console.log(`${name} ${spec.width * 2} x ${spec.height * 2}`);
  }
}
