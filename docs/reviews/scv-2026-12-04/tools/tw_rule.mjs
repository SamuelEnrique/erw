// Chain 820: print the compiled CSS of the given classes (scanning components/look). Run from site/:
//   node ../docs/reviews/scv-2026-12-04/tools/tw_rule.mjs "min-w-[12ch]!" "sm:min-w-[24ch]!"
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const site = process.cwd();
const req = createRequire(path.join(site, "package.json"));
const { compile } = req("@tailwindcss/node");
const css = fs.readFileSync(path.join(site, "app", "globals.css"), "utf8");
const compiler = await compile(css, { base: path.join(site, "app"), onDependency: () => {} });
const out = compiler.build(process.argv.slice(2));
for (const c of process.argv.slice(2)) {
  const esc = c.replace(/([^a-zA-Z0-9_-])/g, "\\$1");
  const i = out.indexOf("." + esc);
  console.log(c, "=>", i < 0 ? "NO CSS" : out.slice(i, out.indexOf("}", i) + 1).replace(/\s+/g, " "));
}
