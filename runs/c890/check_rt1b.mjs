// Chain 890 (session 17812): row RT1 as narrowed at 22:10 UTC (runs/c890/rt1.diff, the patched module copied to
// runs/c890/patched/refused.ts): the question's number is a refusal's figure again only inside quotation marks. For every
// refusal recorded in this chain's run files, refusalFigures() as it is and as patched: which the patch sends back. And the
// one case that made the first form of RT1 too blunt (site/scripts/test-ask-refused.test.mjs line 99). No model, no request.
//   cd site && node --import ./scripts/eval-register.mjs ../runs/c890/check_rt1b.mjs > ../runs/c890/check_rt1b.out 2>&1; echo "exit=$?"
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { refusalFigures as now } from "../../site/lib/chat/refused.ts";
import { refusalFigures as patched } from "./patched/refused.ts";

const here = path.dirname(fileURLToPath(import.meta.url));
let refusals = 0;
const sentBack = [];
for (const f of ["run_l.json", "run_h.json", "run_l2.json", "run_m.json", "run_m5b.json", "run_g.json", "run_e.json"]) {
  const run = JSON.parse(fs.readFileSync(path.join(here, f), "utf8"));
  for (const q of run.questions) {
    if (q.status !== "not_in_warehouse" || !q.answer) continue;
    refusals += 1;
    const a = now(q.answer, q.question), b = patched(q.answer, q.question);
    if (b.length > a.length) sentBack.push({ id: q.id, now: a, patched: b });
  }
}
const plant = patched("Not in the warehouse: no plant of 1,227 MW is listed.", "Is there a 1,227 MW plant in the queue?");
console.log(JSON.stringify({ refusals, sent_back_by_patch: sentBack.length, which: sentBack, line_99_case: plant }));
