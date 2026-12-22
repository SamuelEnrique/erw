// Energy Research Warehouse (ERW), chain 990: the site's own value check (site/scripts/check-values.mjs), whole, in parts.
//
//   node docs/state/c990/tools/values.mjs <base> <out-dir> [parts, default 3]
//
// check-values takes CHECK_VALUES_PAGES, a list of address prefixes. Its own page list (--list) is grouped by first folder
// and the groups dealt to <parts> runs, each with its own state file, so that no page is left out and none waits for all
// the others. Every part's output is kept whole; the summary prints each part's exit code and its last lines. Exit 0 only
// when every part exits 0. "/" is a prefix of every address, so the home page is read in a run of its own list: it is
// named here as skipped and read by check_home.
import { execFileSync, spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..", "..", "..");
const SCRIPT = path.join(ROOT, "site", "scripts", "check-values.mjs");
const [base, out, parts = "3"] = process.argv.slice(2);
const { pages } = JSON.parse(execFileSync(process.execPath, [SCRIPT, "--list"], { encoding: "utf-8" }));
const groups = new Map();
for (const p of pages) { if (p === "/") continue; const g = "/" + p.split(/[/?]/)[1]; groups.set(g, (groups.get(g) ?? 0) + 1); }
const bins = Array.from({ length: Number(parts) }, () => ({ n: 0, list: [] }));
for (const [g, n] of [...groups].sort((a, b) => b[1] - a[1])) { const b = bins.sort((x, y) => x.n - y.n)[0]; b.n += n; b.list.push(g); }
fs.mkdirSync(out, { recursive: true });
console.log(`${pages.length} addresses in ${bins.length} parts; the home page is not in them ("/" is a prefix of every address)`);
const codes = await Promise.all(bins.map((b, i) => new Promise((done) => {
  const f = path.join(out, `values_${i}.txt`);
  const fd = fs.openSync(f, "w");
  const c = spawn(process.execPath, [SCRIPT, base], { cwd: path.join(ROOT, "site"), stdio: ["ignore", fd, fd],
    env: { ...process.env, CHECK_VALUES_PAGES: b.list.join(","), CHECK_VALUES_STATE: path.join(out, `state_${i}.json`), CHECK_VALUES_TIMEOUT_MIN: "40", INTERNAL_COSTS_TOKEN: "none-local-audit" } });
  c.on("exit", (code) => { fs.closeSync(fd); console.log(`part ${i} exit=${code} (${b.n} addresses: ${b.list.join(" ")})\n${fs.readFileSync(f, "utf-8").trim().split("\n").slice(-3).join("\n")}`); done(code); });
})));
process.exitCode = codes.every((c) => c === 0) ? 0 : 1;
