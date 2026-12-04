// Energy Research Warehouse (ERW) site, chain 810 (session 12600): the last frame of each of Research's daily findings
// as a PNG picture, drawn without a browser and without a build (this laptop does not always have the memory for
// either). The chart is the page's own chart part at its last instant; the frame around it (the header, the title, the
// rule and the source line) is laid out here to the frame's own measures (components/research/motion/motion.css).
//   node --import ./scripts/tsx-register.mjs scripts/research-daily-stills.mjs <folder> [finding id ...]
// Writes <id>_wide.png (the desk's frame, 1200 px) and <id>_tall.png (the phone's, 358 px, at twice its size).
// The pictures are set in this machine's own faces (Georgia, Segoe UI, Consolas) where the page's (Source Serif 4, IBM
// Plex Sans, IBM Plex Mono) are not installed: a still is for reading a finding's figures and form, not its type.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createElement as h } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import sharp from "sharp";

const here = path.dirname(fileURLToPath(import.meta.url));
const findings = JSON.parse(fs.readFileSync(path.join(here, "..", "data", "findings", "daily", "findings.json"), "utf-8"));
const charts = { ...(await import("../components/research/motion/charts-a.tsx")), ...(await import("../components/research/motion/charts-b.tsx")) };
const PART = { columns: "ColumnsChart", line: "LineChart", area: "AreaChart", bars: "BarsChart", multiples: "MultiplesChart", ribbon: "RibbonChart", slope: "SlopeChart", stairs: "StairsChart",
  blocks: "BlocksChart", heat: "HeatChart", stack: "StackChart", grid100: "Grid100Chart", diverging: "DivergingChart", dots: "DotsChart" };

// the brand's tokens as the frame reads them (app/tokens.css, .brand-a), written out because a picture has no page
const C = { fog: "#F7F3EA", rule: "#E3DED1", cap: "#6B675F", ink: "#2E2D29", card: "#8C1515", mark: "#9a958c" };
const SERIF = "'Source Serif 4', Georgia, 'Times New Roman', serif";
const SANS = "'IBM Plex Sans', 'Segoe UI', system-ui, sans-serif";
const MONO = "'IBM Plex Mono', Consolas, monospace";
const STYLE = `.mo-f-ink{fill:${C.ink}}.mo-f-cap{fill:${C.cap}}.mo-f-card{fill:${C.card}}.mo-f-mark{fill:${C.mark}}.mo-f-rule{fill:${C.rule}}.mo-f-fog{fill:${C.fog}}
.mo-s-ink{stroke:${C.ink}}.mo-s-cap{stroke:${C.cap}}.mo-s-card{stroke:${C.card}}.mo-s-rule{stroke:${C.rule}}.mo-s-fog{stroke:${C.fog}}
.mo-t{font-family:${SANS}}.mo-n{font-family:${MONO};font-weight:500}.mo-halo{paint-order:stroke;stroke:${C.fog};stroke-width:4px}.mo-hit{fill:none;stroke:none}.mo-hit-line{stroke:none;fill:none}`;

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
/** Words into lines of at most `chars` characters. */
function wrap(text, chars) {
  const lines = [];
  for (const word of text.split(" ")) {
    const last = lines[lines.length - 1];
    if (last !== undefined && `${last} ${word}`.length <= chars) lines[lines.length - 1] = `${last} ${word}`; else lines.push(word);
  }
  return lines;
}

function frame(f, W, tall) {
  const pad = W * (tall ? 0.0667 : 0.0375);
  const kicker = Math.max(13, W * (tall ? 0.0315 : 0.0177));
  const title = Math.max(tall ? 18 : 22, W * (tall ? 0.0574 : 0.0323));
  const source = Math.max(12, W * (tall ? 0.0195 : 0.0109));
  const inner = W - 2 * pad;
  const cw = Math.round(inner), ch = Math.round(tall ? inner * 1.02 : inner / 2.55);
  const titleLines = wrap(f.title, Math.floor(inner / (title * 0.5)));
  const sourceLines = wrap(f.source, Math.floor(inner / (source * 0.5)));
  let y = pad + kicker;
  const out = [];
  out.push(`<text x="${pad}" y="${y}" font-size="${kicker}"><tspan font-family="${SERIF}" font-weight="600" fill="${C.card}">ERW</tspan><tspan font-family="${SANS}" fill="${C.ink}" dx="${kicker * 0.3}" font-size="${kicker * 0.956}">Research</tspan></text>`);
  y += W * (tall ? 0.026 : 0.0125);
  for (const line of titleLines) { y += title * 1.1; out.push(`<text x="${pad}" y="${y - title * 0.18}" font-family="${SERIF}" font-weight="600" font-size="${title}" fill="${C.ink}">${esc(line)}</text>`); }
  y += W * (tall ? 0.04 : 0.02);
  const part = renderToStaticMarkup(h(charts[PART[f.chart.type]], { c: f.chart, t: 1, w: cw, h: ch, uid: "s" }));
  out.push(`<g transform="translate(${pad} ${y})">${part}</g>`);
  y += ch + W * (tall ? 0.04 : 0.016);
  out.push(`<rect x="${pad}" y="${y}" width="${inner}" height="2" fill="${C.rule}"/>`);
  y += 2 + W * (tall ? 0.028 : 0.012);
  for (const line of sourceLines) { y += source * 1.42; out.push(`<text x="${pad}" y="${y - source * 0.35}" font-family="${SANS}" font-size="${source}" fill="${C.cap}">${esc(line)}</text>`); }
  const H = Math.ceil(y + pad);
  return { svg: `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><style>${STYLE}</style><rect width="${W}" height="${H}" fill="${C.fog}"/>${out.join("")}</svg>`, titleLines: titleLines.length, sourceLines: sourceLines.length, H };
}

const outDir = process.argv[2];
if (!outDir) { console.log("give a folder"); process.exit(2); }
fs.mkdirSync(outDir, { recursive: true });
const only = process.argv.slice(3);
for (const f of findings) {
  if (only.length && !only.includes(f.id)) continue;
  const wide = frame(f, 1200, false), tall = frame(f, 358, true);
  await sharp(Buffer.from(wide.svg)).png().toFile(path.join(outDir, `${f.id}_wide.png`));
  await sharp(Buffer.from(tall.svg), { density: 144 }).png().toFile(path.join(outDir, `${f.id}_tall.png`));
  console.log(`${f.date} ${f.id}: wide 1200 x ${wide.H} (title ${wide.titleLines} lines, source ${wide.sourceLines}); tall 358 x ${tall.H} (title ${tall.titleLines} lines, source ${tall.sourceLines})`);
}
