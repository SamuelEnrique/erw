// Energy Research Warehouse (ERW), chain 810 (session 12610): SVG pictures to PNG files with the site's own sharp, no
// browser and no build. Called by stills2.py beside this file.
//   node raster2.mjs <in.svg> <out.png> <density> [<in.svg> <out.png> <density> ...]
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(path.join(here, "..", "..", "..", "..", "site", "package.json"));
const sharp = require("sharp");
const a = process.argv.slice(2);
if (a.length === 0 || a.length % 3 !== 0) { console.log("give groups of three: in.svg out.png density"); process.exit(2); }
for (let i = 0; i < a.length; i += 3) {
  const info = await sharp(fs.readFileSync(a[i]), { density: Number(a[i + 2]) }).png().toFile(a[i + 1]);
  console.log(`${path.basename(a[i + 1])}: ${info.width} x ${info.height}`);
}
