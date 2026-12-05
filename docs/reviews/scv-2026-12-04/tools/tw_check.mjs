// Chain 820: compile the site's stylesheet with Tailwind, scanning only site/components/look, and list every class the
// parts write that produced no CSS. No build, no server. Run from site/:  node ../docs/reviews/scv-2026-12-04/tools/tw_check.mjs
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";

const site = process.cwd();
const req = createRequire(path.join(site, "package.json"));
const { compile } = req("@tailwindcss/node");
const { Scanner } = req("@tailwindcss/oxide");

const css = fs.readFileSync(path.join(site, "app", "globals.css"), "utf8");
const compiler = await compile(css, { base: path.join(site, "app"), onDependency: () => {} });
const scanner = new Scanner({ sources: [{ base: path.join(site, "components", "look"), pattern: "*.tsx", negated: false }] });
const candidates = scanner.scan();
const out = compiler.build(candidates);
// every class string in the parts' className attributes and class constants
const used = new Set();
for (const f of fs.readdirSync(path.join(site, "components", "look")).filter((n) => n.endsWith(".tsx"))) {
  const src = fs.readFileSync(path.join(site, "components", "look", f), "utf8");
  for (const m of src.matchAll(/(?:className=|const [A-Z]+ = |BASE = |ON = |OFF = )[{`"]*["`]([^"`]+)["`]/g)) for (const c of m[1].split(/\s+/)) if (c && !c.includes("$")) used.add(c);
  // a ternary of class strings (the YearBars data-bar words and operators are not classes: a class starts with a letter,
  // a bracket or a variant, and is not a data value)
  for (const m of src.matchAll(/\? "([^"]+)" : "([^"]*)"/g)) for (const c of `${m[1]} ${m[2]}`.split(/\s+/)) if (c && /^[a-z\[]/.test(c) && !/^var\(/.test(c) && !["highlight", "ink", "hatched", "none"].includes(c)) used.add(c);
}
const esc = (c) => c.replace(/([^a-zA-Z0-9_-])/g, "\\$1");
for (const c of [...used]) if (!/^[a-z[!-]/.test(c)) used.delete(c);  // operators and figures lifted by the patterns are not classes
const missing = [...used].filter((c) => !out.includes(`.${esc(c)}`) && !["group", "sr-only"].includes(c) || (c === "sr-only" && !out.includes(".sr-only")));
console.log(`classes written: ${used.size}; with no CSS: ${missing.length}`);
for (const c of missing) console.log(`  ${c}`);
process.exitCode = missing.length ? 1 : 0;
