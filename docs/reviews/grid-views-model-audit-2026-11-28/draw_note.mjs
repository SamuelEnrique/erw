// Session 11410: a method note drawn as /data/methods/<slug> draws it (lib/markdown's DOCS and render), no build. Run
// from site/:  node --import ../runs/c770/11410/register.mjs ../runs/c770/11410/draw_note.mjs <slug> <out.txt>
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const [slug, out] = process.argv.slice(2);
const md = await import(pathToFileURL(path.join(process.cwd(), "lib", "markdown.ts")).href);
const text = md.DOCS.methods[slug];
if (!text) { console.log(`no note ${slug}`); process.exitCode = 1; } else {
  const html = md.render(text, `docs/methods/${slug}.md`);
  const ent = (s) => s.replace(/&#x27;/g, "'").replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">");
  fs.writeFileSync(out, ent(html.replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim() + "\n");
  console.log(`${slug}: ${html.length} bytes of HTML; em dash ${html.includes(String.fromCharCode(0x2014)) ? "FOUND" : "none"}`);
}
