// Chain 1010, Part 2 (lane "sit", session 49101): one finding of Research's daily queue drawn to HTML with the site's
// own code, without a build, for tests/test_c1010_tax21.py. The finding is drawn as the page draws the day's finding
// (components/research/Daily.tsx), as approved and on its own day, so the words a reader would be sent can be read.
//   node --import ./scripts/tsx-register.mjs scripts/c1010-daily-draw.mjs <finding id>
// Prints one JSON object: { id, sentence, drawn (the words under data-daily-sentence), words (the page's words) }.
import fs from "node:fs";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";

const findings = JSON.parse(fs.readFileSync(new URL("../data/findings/daily/findings.json", import.meta.url), "utf-8"));
const { Daily } = await import("../components/research/Daily.tsx");
const f = findings.find((x) => x.id === process.argv[2]);
if (!f) { console.error(`no finding ${process.argv[2]}`); process.exit(2); }
const html = renderToStaticMarkup(h(Daily, { approved: [{ ...f, approved: true }], built: f.date }));
const ent = (s) => s.replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&");
const words = (s) => ent(s.replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim();
const m = html.match(/<[^>]*data-daily-sentence="1"[^>]*>([\s\S]*?)<\/(?:p|span)>/);
const shut = html.replace(/<details(?![^>]*\sopen)[^>]*>[\s\S]*?<\/details>/g, " ");
process.stdout.write(JSON.stringify({ id: f.id, sentence: f.sentence, drawn: m ? words(m[1]) : null, words: words(html), shut: words(shut) }));
