// Chain 890 (session 17810): what row RT1 would cost. For every refusal recorded in this chain's run files, refusalFigures()
// (site/lib/chat/refused.ts) as it is, and with the question's numbers no longer exempt (the row's change): which refusals the
// change would send back once more. No model, no request.
//   cd site && node --import ./scripts/eval-register.mjs ../runs/c890/check_rt1.mjs > ../runs/c890/check_rt1.out 2>&1; echo "exit=$?"
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { refusalFigures } from "../../site/lib/chat/refused.ts";

const here = path.dirname(fileURLToPath(import.meta.url));
let refusals = 0;
const newly = [];
for (const f of ["run_l.json", "run_h.json", "run_l2.json", "run_m.json", "run_m5b.json", "run_g.json"]) {
  const run = JSON.parse(fs.readFileSync(path.join(here, f), "utf8"));
  for (const q of run.questions) {
    if (q.status !== "not_in_warehouse" || !q.answer) continue;
    refusals += 1;
    const now = refusalFigures(q.answer, q.question), after = refusalFigures(q.answer, "");
    if (after.length > now.length) newly.push({ id: q.id, now, after });
  }
}
console.log(JSON.stringify({ refusals, sent_back_by_rt1: newly.length, which: newly }));
