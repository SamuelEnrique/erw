// Energy Research Warehouse (ERW) site, chain 840 (session 15803, part B): the planner's half of Research's general path.
//
// A typed question that none of Research's written answers takes goes to the one planner, the site's own Ask loop
// (lib/chat/ask.ts ask(), imported unchanged, as scripts/eval-ask-site-loop.mjs runs it: no build, the live set read
// with the anon key, the model under ANTHROPIC_API_KEY). Every tool call and its result is recorded, and every model
// call is written to the site's cost ledger (site_api_calls) under the step given, strictly: a refused ledger row stops
// the question. warehouse/analysis/research/general.py runs this file, reruns each read on the warehouse's own files
// and builds the card; this file only asks.
//
//   node --import ./scripts/eval-register.mjs scripts/research-general.mjs --question "..." --out <file.json>
//        [--step site_ask|site_ask_eval] [--left <USD>]
//
// --left: the dollars still allowed to the caller. The question is not asked unless USD 0.30 (the reserve the
// evaluation runner keeps for one question) is left. The keys come from the main checkout's .env (never printed).
import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.join(here, "..", "..");
const arg = (name, fallback = null) => { const i = process.argv.indexOf(name); return i > 0 && i + 1 < process.argv.length ? process.argv[i + 1] : fallback; };
export const RESERVE = 0.3;
export const STEPS = ["site_ask", "site_ask_eval"];
export const GRIDS = ["ercot", "caiso", "pjm", "miso", "spp", "nyiso", "isone"];

function dotenv(text) {
  const out = {};
  for (const line of text.split(/\r?\n/)) {
    const m = /^\s*([A-Z0-9_]+)\s*=\s*(.*?)\s*$/.exec(line);
    if (m && !line.trim().startsWith("#")) out[m[1]] = m[2].replace(/^(["'])(.*)\1$/, "$2");
  }
  return out;
}

async function main() {
  const question = (arg("--question") ?? "").replace(/\s+/g, " ").trim();
  const out = arg("--out");
  const step = arg("--step", "site_ask");
  // chain 860 (session 16425): one grid's tables and rows only (lib/chat/tools.ts scopeOf, the /ask?grid= path)
  const grid = arg("--grid", null);
  if (grid !== null && !GRIDS.includes(grid)) throw new Error(`--grid must be one of ${GRIDS.join(", ")}`);
  const left = arg("--left") === null ? null : Number(arg("--left"));
  if (!question || !out) throw new Error("--question and --out are required");
  if (!STEPS.includes(step)) throw new Error(`--step must be one of ${STEPS.join(", ")}`);
  const write = (body) => fs.writeFileSync(out, JSON.stringify(body, null, 1) + "\n", "utf8");
  if (left !== null && !(left >= RESERVE)) {
    write({ question, asked: false, why: `not asked: USD ${left} left, under the reserve of USD ${RESERVE} for one question` });
    return 3;
  }
  const envFile = [path.join(root, ".env"), path.join(root, "..", "erw", ".env")].find((p) => fs.existsSync(p));
  const env = envFile ? dotenv(fs.readFileSync(envFile, "utf8")) : {};
  for (const k of ["SUPABASE_URL", "SUPABASE_ANON_KEY", "ANTHROPIC_API_KEY", "SUPABASE_SERVICE_KEY"]) if (!process.env[k] && env[k]) process.env[k] = env[k];
  for (const k of ["SUPABASE_URL", "SUPABASE_ANON_KEY", "ANTHROPIC_API_KEY", "SUPABASE_SERVICE_KEY"]) if (!process.env[k]) throw new Error(`${k} is not set (environment or .env)`);
  const { ask } = await import("../lib/chat/ask.ts");
  const meter = {};
  const questionId = crypto.randomBytes(16).toString("hex");
  const t0 = Date.now();
  let r = null, error = null;
  try {
    r = await ask(question, undefined, grid, null, null, { record: true, step, strictLedger: true, questionId, meter });
  } catch (e) {
    error = String(e?.message ?? e).slice(0, 400);
  }
  const trace = (Array.isArray(r?.trace) ? r.trace : Array.isArray(meter.trace) ? meter.trace : []).map((t) => ({ tool: t.tool, input: t.input, out: t.out, is_error: Boolean(t.isError) }));
  write({
    question, asked: true, question_id: questionId, step, grid, error,
    status: r?.status ?? (error ? "error" : null), answer: r?.answer ?? null, why: r?.why ?? null, citations: r?.citations ?? [],
    not_in_warehouse: r?.status === "not_in_warehouse", model: r?.model ?? null, tool_calls: r?.tool_calls ?? meter.tool_calls ?? null,
    cost_usd: Number(r?.cost_usd ?? meter.cost_usd ?? 0), seconds: r?.seconds ?? Math.round((Date.now() - t0) / 100) / 10,
    usage: r?.usage ?? meter.usage ?? null, reads: r?.reads ?? [], nearest: r?.nearest ?? null, series: r?.series ?? null, trace,
  });
  return error ? 1 : 0;
}

if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
  main().then((c) => process.exit(c), (e) => { console.error(String(e?.message ?? e)); process.exit(2); });
}
