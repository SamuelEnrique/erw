// Chain 890 (session 17806): why M5's refusal passed, on the check's own functions (site/lib/chat/refused.ts refusalFigures,
// site/lib/chat/ask.ts unverified), with M5's recorded question and answer (runs/c890/run_m.json). No model, no request.
// The second line is the proposed fix's effect: refusalFigures without the question's numbers exempt.
//   cd site && node --import ./scripts/eval-register.mjs ../runs/c890/check_m5.mjs > ../runs/c890/check_m5.out 2>&1; echo "exit=$?"
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { refusalFigures } from "../../site/lib/chat/refused.ts";
import { unverified } from "../../site/lib/chat/ask.ts";

const here = path.dirname(fileURLToPath(import.meta.url));
for (const [file, id] of [["run_m.json", "M5"], ["run_m.json", "M2"], ["run_h.json", "L21"], ["run_l.json", "L7"]]) {
  const run = JSON.parse(fs.readFileSync(path.join(here, file), "utf8"));
  const q = run.questions.find((x) => x.id === id);
  const sources = [q.question, ...(q.history ?? []).map((t) => t.answer), ...(q.trace ?? []).map((t) => JSON.stringify(t.out))];
  console.log(JSON.stringify({ id, status: q.status,
    as_checked: { refusal_figures: refusalFigures(q.answer, q.question), untraced: unverified(q.answer, sources) },
    without_the_questions_exemption: { refusal_figures: refusalFigures(q.answer, "") } }));
}
