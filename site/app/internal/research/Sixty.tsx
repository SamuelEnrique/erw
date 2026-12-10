// Chain 840 (part B6): the sixty test questions of Research's general path, as asked on 10 December 2026, for the internal
// view of /internal/research. Read from site/data/research/sixty_c840.json (warehouse/analysis/research/build_sixty.py):
// each question's outcome, the card's number or its refusal, what it cost and how long it took, and the hand check of
// every answered number by another route. Nothing here asks a question or calls a model.
import fs from "node:fs";
import path from "node:path";

type Row = { id: string; persona: string; subject: string; expect: string; question: string; asked: boolean; outcome: string; how: string;
  number: string; sentence: string; refusal: string; usd: number | null; seconds: number | null; check: string; by_hand: string };
type Summary = { questions: number; asked: number; not_asked: string[]; unanswerable: number; unanswerable_refused: number; answerable_asked: number;
  answered: number; answered_right: number; answered_another_question: number; answered_wrong_number: number; refused_answerable: number; usd: number;
  planner_questions: number; usd_mean: number | null; usd_median: number | null; usd_max: number | null; over_usd_005: number; seconds_median: number | null;
  seconds_max: number | null; over_60_seconds: number; by_subject: Record<string, { answerable_asked: number; answered: number }> };
type Doc = { asked_on: string; summary: Summary; rows: Row[] };

export function readSixty(): Doc | null {
  const file = path.join(process.cwd(), "data", "research", "sixty_c840.json");
  if (!fs.existsSync(file)) return null;
  return JSON.parse(fs.readFileSync(file, "utf-8")) as Doc;
}

const usd = (v: number | null) => (v === null || v === undefined ? "" : `USD ${v.toFixed(3)}`);

export function Sixty({ doc }: { doc: Doc }) {
  const s = doc.summary;
  return (
    <div data-research-sixty={s.asked}>
      <ul className="mb-3 max-w-3xl list-disc pl-5 text-sm">
        <li>Written before the engine was run on any of them: fifteen each as a developer, an investor, a commission&apos;s staff and a student would ask; ten of the sixty are ones the warehouse cannot answer.</li>
        <li data-sixty-unanswerable={s.unanswerable_refused}>Of the {s.unanswerable} it cannot answer: {s.unanswerable_refused} refused, {s.unanswerable - s.unanswerable_refused} answered.</li>
        <li data-sixty-answered={s.answered}>Of the {s.answerable_asked} others asked: {s.answered} answered, {s.refused_answerable} refused. Of the {s.answered} answered, {s.answered_right} carry a number that answers the question and came back by hand; {s.answered_wrong_number} a wrong number; {s.answered_another_question} gave a written card for a neighbouring question (its number right for the question it names, not the one asked), mended since so that such a question goes to the planner.</li>
        <li data-sixty-not-asked={s.not_asked.length}>Not asked: {s.not_asked.length ? s.not_asked.join(", ") : "none"} (the chain&apos;s spending cap was reached).</li>
        <li data-sixty-cost={s.usd}>Cost: {usd(s.usd)} for {s.planner_questions} questions that reached the planner; {usd(s.usd_mean)} on average, {usd(s.usd_median)} the median, {usd(s.usd_max)} the dearest; {s.over_usd_005} of {s.planner_questions} cost more than USD 0.05. Time: {s.seconds_median} s the median, {s.seconds_max} s the longest; {s.over_60_seconds} over 60 s.</li>
      </ul>
      <details className="text-xs" data-sixty-table="1">
        <summary className="cursor-pointer text-muted">The sixty, one line each</summary>
        <div className="mt-2 max-h-[32rem] overflow-auto">
          <table className="w-full text-xs">
            <thead>
              <tr className="border-b border-rule text-left text-muted">
                <th className="py-1 pr-2">#</th><th className="py-1 pr-2">Asked as</th><th className="py-1 pr-2">Question</th><th className="py-1 pr-2">Outcome</th>
                <th className="py-1 pr-2">Number, or why refused</th><th className="py-1 pr-2">Hand check</th><th className="py-1 pr-2">Cost, time</th>
              </tr>
            </thead>
            <tbody>
              {doc.rows.map((r) => (
                <tr key={r.id} className="border-b border-rule align-top" data-sixty-row={r.id} data-outcome={r.outcome}>
                  <td className="py-1 pr-2 font-mono">{r.id}</td>
                  <td className="py-1 pr-2">{r.persona}, {r.subject}{r.expect === "refuse" ? " (cannot be answered)" : ""}</td>
                  <td className="py-1 pr-2">{r.question}</td>
                  <td className="py-1 pr-2">{r.outcome}{r.how ? ` (${r.how})` : ""}</td>
                  <td className="py-1 pr-2">{r.outcome === "answered" ? (r.number ? `${r.number}: ${r.sentence}` : r.sentence) : r.refusal}</td>
                  <td className="py-1 pr-2">{r.check ? `${r.check}: ${r.by_hand}` : ""}</td>
                  <td className="py-1 pr-2 font-mono">{r.asked ? `${usd(r.usd)}, ${r.seconds ?? ""} s` : ""}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </details>
    </div>
  );
}
