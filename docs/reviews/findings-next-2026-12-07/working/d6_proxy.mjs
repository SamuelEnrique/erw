// D6 (chain 805, part D): what site/proxy.ts answers a stranger and a reviewer at a file's address. Read-only.
// Nothing of the site is imported (that would need a build): the two regular expressions and the matcher are copied
// out of site/proxy.ts as text at run time, and three small pure functions are restated here by hand from the file:
//   closedFile (proxy.ts lines 100 to 105), exempt (lib/release.ts lines 137 to 140), and the part of visitorGets
//   (proxy.ts lines 111 to 118) that holds for an address with a file extension that is not .rsc.
// The matcher is read as the regular expression "^" + matcher + "$": Next compiles it with path-to-regexp, where the
// parenthesised part is the pattern of one unnamed parameter. That reading is this script's, not Next's own compile.
// Counts and names only: no file is opened, so no figure can be printed.
import fs from "node:fs";
import path from "node:path";

const ROOT = "C:/Users/Shared/Documents/erw-w2";
const src = fs.readFileSync(path.join(ROOT, "site/proxy.ts"), "utf8");
const lit = (name) => {
  const m = new RegExp("export const " + name + " = /(.*)/([a-z]*);").exec(src);
  if (!m) throw new Error("not found: " + name);
  return new RegExp(m[1], m[2]);
};
const CLOSED_FILES = lit("CLOSED_FILES");
const HELD_FILES = lit("HELD_FILES");
const mm = /matcher: \[(".*")\],/.exec(src);
const MATCHER = new RegExp("^" + JSON.parse(mm[1]) + "$");
console.log("d6_proxy.mjs, run", new Date().toISOString());
console.log("HELD_FILES length", HELD_FILES.source.length, "flags", HELD_FILES.flags, "| CLOSED_FILES", CLOSED_FILES.source, "| matcher length", MATCHER.source.length);

function closedFile(p0) {
  let plain = p0;
  try { plain = decodeURIComponent(p0); } catch { /* as the file does */ }
  const p = plain.split(/[?#]/)[0];
  return CLOSED_FILES.test(p) || HELD_FILES.test(p);
}
const exempt = (p) => p.startsWith("/api/") || p.startsWith("/internal/") || p.startsWith("/_next/") || p === "/in-review"
  || p === "/severance/finder/download" || /\.[a-z0-9]+$/i.test(p);

/** What a stranger and a reviewer are answered at a file address (an extension, not .rsc).
 *  "served, proxy not run": the matcher leaves the address alone, the file is static.
 *  "served (open)": the proxy runs, the rule does not name the file, exempt() is true, NextResponse.next() for anyone.
 *  "404 for both": closedFile is true; reviewerGets is false for an exempt path, so only the internal cookie opens it. */
function answer(p) {
  if (/\.rsc$/i.test(p)) return "transport address, not judged here";
  if (!MATCHER.test(p)) return "served, proxy not run";
  if (closedFile(p)) return "404 for both";
  return exempt(p) ? "served (open)" : "a page, not judged here";
}

console.log("\n== named addresses: eight files on disk today; three not on disk, asked as a rule test; one with its extension in capitals");
console.log("   (Windows finds it on disk whatever the case); then five other downloads of site/public/findings");
const named = [
  "/findings/erw_2026_impact_event_control.csv",
  "/findings/impact_study.py",
  "/analysis-files/gallery/watch_nyiso_reg/.json",
  "/analysis-files/gallery/watch_spp_regup/.json",
  "/analysis-files/gallery/watch_curtailment_spp/.json",
  "/analysis-files/gallery/index.json",
  "/analysis-files/2026-W49/results.json",
  "/analysis-files/2026-W45/results.json",
  "/analysis-files/gallery/peak_premium_block/hub=CAPITL_iso=nyiso_window=7.json",
  "/analysis-files/gallery/peak_premium_block/hub=.H.INTERNAL_HUB_iso=isone_window=7.json",
  "/analysis-files/gallery/peak_premium_block/hub=INDIANA.HUB_iso=miso_window=7.json",
  "/findings/erw_2026_impact_event_control.CSV",
];
// the other downloads of site/public/findings in which d6_census.py counted rows naming a held grid (all on disk)
named.push("/findings/erw_2026_event_interchange_flips.csv", "/findings/erw_2026_grids_peak_hour_solar.csv", "/findings/erw_2026_grids_spikes_batteries.csv",
  "/findings/erw_2026_gas_share_hours.csv", "/findings/erw_2026_negative_hours_hubs.csv");
for (const p of named) {
  const onDisk = fs.existsSync(path.join(ROOT, "site/public", p));
  console.log(`${answer(p).padEnd(24)} | on disk ${String(onDisk).padEnd(5)} | matcher runs ${String(MATCHER.test(p)).padEnd(5)} | HELD_FILES ${String(HELD_FILES.test(p)).padEnd(5)} | ${p}`);
}

function walk(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const f = path.join(dir, e.name);
    if (e.isDirectory()) walk(f, out); else out.push(f.replace(/\\/g, "/"));
  }
  return out;
}
const WORDS = ["nyiso", "isone", "iso-ne", "miso", "spp"];
for (const top of ["analysis-files", "findings"]) {
  const base = ROOT + "/site/public/" + top;
  const files = walk(base).map((f) => "/" + f.slice((ROOT + "/site/public/").length));
  const all = {};
  for (const p of files) all[answer(p)] = (all[answer(p)] ?? 0) + 1;
  console.log(`\n== site/public/${top}: ${files.length} files; by answer:`, JSON.stringify(all));
  const groups = new Map();
  for (const p of files) {
    const low = p.toLowerCase();
    const ws = WORDS.filter((w) => low.includes(w));
    if (!ws.length) continue;
    const parts = p.split("/").filter(Boolean);
    const where = parts.length > 2 ? parts.slice(0, parts.length > 3 ? 3 : 2).join("/") : parts[0];
    const key = `${ws.join("+")} | ${where} | ${path.extname(p) || "(none)"} | ${answer(p)}`;
    groups.set(key, (groups.get(key) ?? 0) + 1);
  }
  console.log(`   files whose path carries ${WORDS.join(", ")} (any case): ${[...groups.values()].reduce((a, b) => a + b, 0)}`);
  for (const [k, n] of [...groups].sort()) console.log(`   ${String(n).padStart(4)}  ${k}`);
  const byWord = {};
  for (const p of files) for (const w of WORDS) if (p.toLowerCase().includes(w)) {
    const a = answer(p);
    byWord[w] = byWord[w] ?? {};
    byWord[w][a] = (byWord[w][a] ?? 0) + 1;
  }
  console.log("   by word and answer:", JSON.stringify(byWord));
  // beside the task's five strings: EIA's codes of the same regions and PJM, as a file's ba= or iso= value
  const codes = {};
  for (const p of files) {
    const m = /(?:ba|iso)=(nyis|isne|miso|swpp|pjm|nyiso|isone|spp)(?=[_.])/i.exec(path.basename(p));
    if (!m) continue;
    const k = `${m[0].toLowerCase()} | ${p.split("/").filter(Boolean).slice(0, 3).join("/")} | ${answer(p)}`;
    codes[k] = (codes[k] ?? 0) + 1;
  }
  console.log("   by a file name's ba= or iso= value (nyis, isne, miso, swpp, pjm, nyiso, isone, spp):");
  for (const k of Object.keys(codes).sort()) console.log(`   ${String(codes[k]).padStart(4)}  ${k}`);
}
