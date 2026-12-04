// Chain 810 (session 12600): several stills on one sheet, to look at them together.
//   node runs/c810/montage.mjs <out.png> <columns> <cell width> <png> [<png> ...]      (run from site/, where sharp is)
import { createRequire } from "node:module";
import path from "node:path";
const require = createRequire(path.join(process.cwd(), "package.json"));
const sharp = require("sharp");
const [out, colsText, widthText, ...files] = process.argv.slice(2);
const cols = Number(colsText), cw = Number(widthText);
const cells = [];
for (const f of files) {
  const buf = await sharp(f).resize({ width: cw }).png().toBuffer();
  const meta = await sharp(buf).metadata();
  cells.push({ buf, h: meta.height });
}
const rows = Math.ceil(cells.length / cols);
const rowH = Array.from({ length: rows }, (_, r) => Math.max(...cells.slice(r * cols, r * cols + cols).map((c) => c.h)));
const gap = 12;
const H = rowH.reduce((a, b) => a + b + gap, gap), W = cols * (cw + gap) + gap;
let y = gap;
const comp = [];
for (let r = 0; r < rows; r++) {
  for (let c = 0; c < cols; c++) {
    const cell = cells[r * cols + c];
    if (cell) comp.push({ input: cell.buf, left: gap + c * (cw + gap), top: y });
  }
  y += rowH[r] + gap;
}
await sharp({ create: { width: W, height: H, channels: 3, background: "#ffffff" } }).composite(comp).png().toFile(out);
console.log(out, W, H);
