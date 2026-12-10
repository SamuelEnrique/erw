// Chain 840 (part D2): twenty more test questions, in the two subjects the sixty answered least (oil and power), for the
// internal view of /internal/research. Read from site/data/research/twenty_c840.json (warehouse/analysis/research/
// run_twenty.py): each question's outcome, the written answer that took it and its first sentence. They were run with no
// model call; a question no written answer takes is listed as left for the planner. Nothing here asks a question.
import fs from "node:fs";
import path from "node:path";

type Row = { id: string; subject: string; expect: string; question: string; outcome: string; answer: string | null; sentence: string | null;
  reproduced: boolean | null };
type Summary = { questions: number; answered: number; refused: number; "for the planner": number; right_refusals: number; reproduced: number };
type Doc = { asked_on: string; summary: Summary; rows: Row[] };

export function readTwenty(): Doc | null {
  const file = path.join(process.cwd(), "data", "research", "twenty_c840.json");
  if (!fs.existsSync(file)) return null;
  return JSON.parse(fs.readFileSync(file, "utf-8")) as Doc;
}

export function Twenty({ doc }: { doc: Doc }) {
  const s = doc.summary;
  const meant = doc.rows.filter((r) => r.expect === "refuse").length;
  return (
    <div data-research-twenty={s.answered}>
      <ul className="mb-3 max-w-3xl list-disc pl-5 text-sm">
        <li>Written before any was run: ten on oil and ten on power, the two subjects the sixty answered least; one of each cannot be answered.</li>
        <li data-twenty-answered={s.answered}>{s.answered} of {s.questions} answered by a written answer, with no model call; {s.reproduced} of them printed again by their Python file, and each number checked by hand against its table.</li>
        <li data-twenty-refused={s.right_refusals}>Of the {meant} that cannot be answered: {s.right_refusals} refused.</li>
        <li data-twenty-planner={s["for the planner"]}>{s["for the planner"] ? `${s["for the planner"]} left for the planner, not asked: the chain's spending cap was reached.` : "None left for the planner: a written answer took every question it could answer."}</li>
      </ul>
      <details className="text-xs" data-twenty-table="1">
        <summary className="cursor-pointer text-muted">The twenty, one line each</summary>
        <div className="mt-2 max-h-[32rem] overflow-auto">
          <table className="w-full text-xs">
            <thead>
              <tr className="border-b border-rule text-left text-muted">
                <th className="py-1 pr-2">#</th><th className="py-1 pr-2">Question</th><th className="py-1 pr-2">Outcome</th><th className="py-1 pr-2">The card&apos;s sentence, or why refused</th>
              </tr>
            </thead>
            <tbody>
              {doc.rows.map((r) => (
                <tr key={r.id} className="border-b border-rule align-top" data-twenty-row={r.id} data-outcome={r.outcome}>
                  <td className="py-1 pr-2 font-mono">{r.id}</td>
                  <td className="py-1 pr-2">{r.question}{r.expect === "refuse" ? " (cannot be answered)" : ""}</td>
                  <td className="py-1 pr-2">{r.outcome}{r.answer ? ` (${r.answer})` : ""}</td>
                  <td className="py-1 pr-2">{r.sentence ?? ""}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </details>
    </div>
  );
}
