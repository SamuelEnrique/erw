"use client";
// Chain 825 (part B): one answer of the typed path, drawn with the finding card unchanged (components/analysis is
// frozen until 20 December and is only imported here), then what the card does not show: whether the Python file
// reprinted every number, the Stata file's state, the rows behind the number with each table's publisher, license and
// read day, and the three files, made in the browser from what the answer carries (no file on the deployed site).
import { FindingCard } from "@/components/analysis/FindingCard";
import type { Card } from "@/lib/findings";

export type TableLine = { table: string; publisher: string; license: string; read: string; rows_to?: string };
export type ResearchCard = Card & {
  question?: string; answers?: string; table_lines?: TableLine[]; rows_count?: number; csv_text?: string; python_file?: string;
  reproduced?: { python: { key: string; card: string | number; file: string; matched: boolean }[]; python_all_matched: boolean; stata: string };
  // chain 840: the general path's card: its number (the one the Python file printed again), and what the planner cost
  path?: string; headline?: { key: string; value: number; as_written: string };
  general?: { kind?: string; cost_usd?: number | null; seconds?: number | null; tool_calls?: number | null; model?: string | null };
};

function save(name: string, text: string) {
  const url = URL.createObjectURL(new Blob([text], { type: "text/plain;charset=utf-8" }));
  const a = document.createElement("a");
  a.href = url; a.download = name; a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

const show = (v: string | number | null | undefined) => (v === null || v === undefined ? "" : String(v));

export function ResearchAnswer({ card, stored = false }: { card: ResearchCard; stored?: boolean }) {
  const rows = card.rows ?? [];
  const cols = rows.length ? Object.keys(rows[0]) : [];
  const rep = card.reproduced;
  // chain 840 (the laptop's row FV13): a stored card was asked by the warehouse, not by the reader ("Asked as"), and the
  // card's own line of inputs is left out where it only repeats the question
  const inputs = Object.fromEntries(Object.entries(card.inputs_words ?? {}).filter(([k, v]) => !(k === "question" && v === card.question)));
  const g = card.general;
  return (
    <div className="mb-8 border border-rule p-3" data-research-answer={card.id} data-research-path={card.path ?? "written"}>
      {card.question ? <p className="mb-2 text-sm" data-research-question="1"><span className="text-muted">{stored ? "Asked as: " : "You asked: "}</span>{card.question}</p> : null}
      {/* chain 825 (the laptop's row FV7): what the card answers, so a question matched to a near answer is seen as such */}
      {card.answers && card.answers.trim() !== (card.question ?? "").trim() ? <p className="mb-2 text-sm" data-research-answers="1"><span className="text-muted">This card answers: </span>{card.answers}</p> : null}
      <FindingCard card={{ ...card, inputs_words: inputs }} roundup={false} files={false} />
      {card.headline ? (
        <p className="mt-3 text-sm" data-research-headline={card.headline.key}>
          <span className="text-muted">The number: </span>{card.headline.as_written}, as the Python file prints it again from the CSV ({card.headline.key}).
        </p>
      ) : null}
      {g && g.cost_usd !== undefined && g.cost_usd !== null ? (
        <p className="mt-1 text-xs text-muted" data-research-planner={g.kind ?? ""}>
          Planned by the site&apos;s Ask ({g.model ?? "model not named"}, {g.tool_calls ?? 0} reads of the warehouse): USD {Number(g.cost_usd).toFixed(3)}, {g.seconds ?? "?"} s.
        </p>
      ) : null}
      {card.refusal ? null : (
        <>
          {rep ? (
            <p className="mt-3 text-xs" data-research-reproduced={rep.python_all_matched ? "matched" : "not matched"}>
              {rep.python_all_matched ? `The Python file, run on the CSV, reprinted all ${rep.python.length} numbers of the card.` : "The Python file did not reprint every number of the card."}{" "}
              Stata: {rep.stata}.
            </p>
          ) : null}
          {card.table_lines?.length ? (
            <ul className="mt-2 list-disc pl-5 text-xs" data-research-tables={card.table_lines.length}>
              {card.table_lines.map((t) => (
                <li key={t.table}>Table <span className="font-mono">{t.table}</span>: publisher {t.publisher}; license {t.license}; read {t.read || "not stated in its header"}{t.rows_to ? `; rows used to ${t.rows_to}` : ""}</li>
              ))}
            </ul>
          ) : null}
          <p className="mt-2 flex flex-wrap items-center gap-3 text-xs" data-research-downloads="1">
            <span className="text-muted">Files:</span>
            {card.csv_text ? <button type="button" className="underline" onClick={() => save(card.csv_name ?? `${card.id}.csv`, card.csv_text ?? "")} data-download="csv">data (CSV)</button> : null}
            {card.python_file ? <button type="button" className="underline" onClick={() => save(`${card.id}.py`, card.python_file ?? "")} data-download="python">Python</button> : null}
            {card.do_file ? <button type="button" className="underline" onClick={() => save(`${card.id}.do`, card.do_file ?? "")} data-download="stata">Stata do-file</button> : null}
          </p>
          {rows.length ? (
            <details className="mt-2 text-xs" data-research-rows={card.rows_count ?? rows.length}>
              <summary className="cursor-pointer text-muted">
                The rows behind the number ({card.rows_count ?? rows.length}{card.rows_count && card.rows_count > rows.length ? `, the first ${rows.length} shown; the CSV holds every row` : ""})
              </summary>
              <div className="mt-2 max-h-96 overflow-auto">
                <table className="w-full text-xs">
                  <thead><tr className="border-b border-rule text-left text-muted">{cols.map((c) => <th key={c} className="py-1 pr-3">{c}</th>)}</tr></thead>
                  <tbody>
                    {rows.map((r, i) => <tr key={i} className="border-b border-rule">{cols.map((c) => <td key={c} className="py-1 pr-3 font-mono">{show(r[c])}</td>)}</tr>)}
                  </tbody>
                </table>
              </div>
            </details>
          ) : null}
        </>
      )}
    </div>
  );
}
