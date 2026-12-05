// Energy Research Warehouse (ERW) site, session 170: the finding cards' renders, 1080 x 1350 (LinkedIn) and
// 1600 x 900 (X), from a built site in a real browser (scripts/browser.mjs, the machine's own Chrome or Edge headless).
//
//   npm run build && npx next start -p 3170
//   node scripts/render-cards.mjs [base-url] [--only card_id,card_id] [--out dir]     (default http://localhost:3170,
//                                                                                     out public/findings)
//
// Each card is photographed at /research/card/<id>?render=1, the frame app/research/card/render.css draws in the two
// bundled fonts. The renderer fails on any font fallback: before the shot it asks the page whether "Source Serif 4"
// and "Inter" are loaded faces (document.fonts, status "loaded", from the files under public/fonts/), and whether the
// title and the subtitle were laid out in them; a face that did not load, a missing file or a fallback is exit 1 for
// that card and no PNG is written. No script tries this yet (chain 800: an earlier line named a test-render-fonts.mjs
// that was never written); to try it by hand, move one file out of public/fonts/ and run this: every card fails. The internal view is
// opened first (the page is in review). Exit 1 on any failure; 2 when no browser is on the machine.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { withBrowser } from "./browser.mjs";

const here = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const base = (args.find((a) => a.startsWith("http")) ?? "http://localhost:3170").replace(/\/$/, "");
const only = args.includes("--only") ? args[args.indexOf("--only") + 1].split(",") : null;
const outDir = args.includes("--out") ? args[args.indexOf("--out") + 1] : path.join(here, "..", "public", "findings");
export const SIZES = [[1080, 1350], [1600, 900]];
export const FONTS = ["Source Serif 4", "Inter"];
export const FONT_FILES = ["SourceSerif4-Variable.ttf", "SourceSerif4-Italic-Variable.ttf", "Inter-Variable.ttf"];

/** The JavaScript run in the page: are both faces loaded from the bundle, and are the title and subtitle set in them? */
export const FONT_CHECK = `(async () => {
  await document.fonts.ready;
  const faces = [...document.fonts].filter((f) => f.status === "loaded").map((f) => f.family.replace(/^"|"$/g, ""));
  const want = ${JSON.stringify(FONTS)};
  const missing = want.filter((w) => !faces.includes(w));
  const t = document.querySelector(".finding-render .finding-title");
  const s = document.querySelector(".finding-render .finding-subtitle");
  const fam = (el) => (el ? getComputedStyle(el).fontFamily : "");
  // session 11200 (done-line request 591): document.fonts.check() answered false on every card once the site's font
  // loader registered more faces under the same family names (unicode-range subsets, unloaded until a page needs them),
  // so the renderer refused every card. The element's first family must be the wanted face, and a face of that family in
  // the element's own style must be loaded: a font file taken away still fails (tried by hand; see the header)
  const first = (el) => fam(el).split(",")[0].trim().replace(/^"|"$/g, "");
  const ok = (el, w) => el && first(el) === w && [...document.fonts].some((f) => f.family.replace(/^"|"$/g, "") === w && f.status === "loaded" && f.style === getComputedStyle(el).fontStyle);
  const fallback = [];
  if (!ok(t, "Source Serif 4")) fallback.push("title");
  if ((s?.textContent ?? "").trim() && !ok(s, "Source Serif 4")) fallback.push("subtitle");  // session 11800: a card whose whole subtitle names a held grid has none
  return { missing, fallback, faces, title: t ? t.textContent : null };
})()`;

export function cardIds() {
  const dir = path.join(here, "..", "data", "findings");
  return fs.readdirSync(dir).filter((f) => f.endsWith(".json") && f !== "catalogue.json").map((f) => f.slice(0, -5));
}

export function fontsPresent() {
  const dir = path.join(here, "..", "public", "fonts");
  return FONT_FILES.filter((f) => !fs.existsSync(path.join(dir, f)));
}

export async function render(base, ids, outDir, log = console.log) {
  const absent = fontsPresent();
  if (absent.length) {
    log(`FAIL the bundled fonts are not all in public/fonts/: missing ${absent.join(", ")} (no render is made in a fallback font)`);
    return 1;
  }
  fs.mkdirSync(outDir, { recursive: true });
  let bad = 0;
  const code = await withBrowser(async ({ go, wait, unlock, send, sleep }) => {
    await unlock(base);
    for (const id of ids) {
      for (const [w, h] of SIZES) {
        await send("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: false });
        await go(`${base}/research/card/${id}?render=1`);
        // session 11800: the charts are drawn as SVG now (a canvas before); a refused card draws no chart, only its words
        await wait('!!document.querySelector("[data-render=\\"1\\"] canvas, [data-render=\\"1\\"] svg") || /Nothing was drawn/.test(document.querySelector("[data-render=\\"1\\"]")?.textContent ?? "")', 30000, "the card's chart");
        await sleep(1500);
        const r = await send("Runtime.evaluate", { expression: FONT_CHECK, awaitPromise: true, returnByValue: true });
        const v = r.result?.value ?? {};
        if ((v.missing ?? ["unknown"]).length || (v.fallback ?? ["unknown"]).length) {
          bad += 1;
          log(`FAIL ${id} ${w}x${h}: font fallback (missing faces: ${(v.missing ?? []).join(", ") || "none"}; fallback on: ${(v.fallback ?? []).join(", ") || "none"})`);
          continue;
        }
        const shot = await send("Page.captureScreenshot", { format: "png", clip: { x: 0, y: 0, width: w, height: h, scale: 1 } });
        const out = path.join(outDir, `${id}_${w}x${h}.png`);
        fs.writeFileSync(out, Buffer.from(shot.data, "base64"));
        log(`ok   ${out}`);
      }
    }
    return bad ? 1 : 0;
  }, { width: 1600, height: 1350 });
  if (code === null) { log("no Chrome or Edge on this machine: not rendered here"); return 2; }
  return code;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const ids = only ?? cardIds();
  process.exitCode = await render(base, ids, outDir);
}
