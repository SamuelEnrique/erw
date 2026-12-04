// Chain 810 (session 12601): render an SVG to PNGs with sharp (librsvg), no browser.
//   node docs/brand/mark-2026-12-04/render.mjs <svg> <out dir> <height>[,<height>...] [--zoom]
// Each PNG is <name>_<height>.png at exactly that height (the width follows the viewBox). With --zoom, a second file
// <name>_<height>_x<k>.png enlarges the small render pixel for pixel (nearest neighbour), so each pixel can be seen.
import { createRequire } from "node:module";
import fs from "node:fs";
import path from "node:path";

const require = createRequire("C:/Users/lossa/Documents/erw/site/package.json");
const sharp = require("sharp");

const [svgPath, outDir, sizes, ...rest] = process.argv.slice(2);
const zoom = rest.includes("--zoom");
const bg = rest.find((a) => a.startsWith("--bg="))?.slice(5);
fs.mkdirSync(outDir, { recursive: true });
const svg = fs.readFileSync(svgPath);
const name = path.basename(svgPath, ".svg");
const view = /viewBox="([\d.\s-]+)"/.exec(svg.toString())[1].trim().split(/\s+/).map(Number);
for (const h of sizes.split(",").map(Number)) {
  const w = Math.round((h * view[2]) / view[3]);
  let img = sharp(svg, { density: Math.max(72, Math.ceil((72 * h) / view[3]) * 4) }).resize(w, h, { fit: "fill" });
  if (bg) img = img.flatten({ background: bg });
  const file = path.join(outDir, `${name}_${h}.png`);
  await img.png().toFile(file);
  console.log(file, w, "x", h);
  if (zoom && h <= 64) {
    const k = Math.round(320 / h);
    const small = await sharp(file).raw().toBuffer({ resolveWithObject: true });
    const big = path.join(outDir, `${name}_${h}_x${k}.png`);
    await sharp(small.data, { raw: small.info }).resize(w * k, h * k, { kernel: "nearest" }).png().toFile(big);
    console.log(big);
  }
}
