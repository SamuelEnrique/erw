// Chain 985 (session 33065): a finished report, word for word, as the data of its view. Nothing is changed: the page parses
// this text (site/lib/thesis/reportmd.ts) and tests/test_c985_report_view.py holds the two files to each other.
//   node docs/state/c985/tools/report_data.mjs
import fs from "node:fs";
import path from "node:path";
import { createHash } from "node:crypto";
import { fileURLToPath } from "node:url";
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..", "..", "..");
const from = "docs/state/c995/agent/lng_agent4.md";
const md = fs.readFileSync(path.join(ROOT, from), "utf-8").replace(/\r\n/g, "\n");
const out = { report: from, sha256: createHash("sha256").update(md, "utf-8").digest("hex"), md };
fs.writeFileSync(path.join(ROOT, "site", "data", "thesis", "us-lng-export-terminals.json"), JSON.stringify(out, null, 1) + "\n");
console.log(out.sha256, md.length);
