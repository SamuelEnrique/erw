// Session 11412, finding 51: the method note grid_network.md rendered with the site's own renderer (lib/markdown.ts,
// render), as /data/methods/grid_network shows it. Prints the two paragraphs this finding changes, tags removed.
//   cd site && node --import ./scripts/tsx-register.mjs ../runs/c770/s11412/draw51.mjs
import { readFileSync } from "node:fs";
import { render } from "@/lib/markdown";

const md = readFileSync(new URL("../../../docs/methods/grid_network.md", import.meta.url), "utf8");
const html = render(md, "docs/methods/grid_network.md");
const items = html.split("</li>").map((s) => s.replace(/<[^>]+>/g, "").replace(/&quot;/g, "\"").replace(/&#39;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim());
for (const lead of ["The outer ring's weight follows", "NYISO and ISO-NE have no ring"]) {
  const it = items.find((s) => s.includes(lead));
  console.log(it ? it.slice(it.indexOf(lead)) : `MISSING: ${lead}`);
}
console.log("em dashes:", html.split(String.fromCharCode(0x2014)).length - 1);
