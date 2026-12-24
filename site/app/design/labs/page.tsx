import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { CostTable, Fold } from "@/components/look";
import data from "@/data/labs.json";
import { ArmBars, wrong, type Run } from "./ArmBars";

// Chain 997 (session 41009), part F: a preview for the owner, not a page of the site. It has no entry in lib/release.ts, so
// a visitor sees the in-review page. Every figure comes from data/labs.json, which docs/benchmark/run/page_data.py writes
// from the round files; none is typed here. The 40 questions of the outside set are kept private: only their counts are shown.
export const metadata: Metadata = { title: "What a model gets right about US energy", robots: { index: false, follow: false } };

type Said = { mark: string; value: string | number | null; chance: number | null };
const ours = data.ours as Run[], outside = data.outside as Run[];
const of = (rows: Run[], arm: string) => rows.filter((r) => r.arm === arm);
const ERW = "Claude with the ERW's tools only", CODE = "Claude with web search and its own code";
const rights = (rows: Run[]) => { const v = [...new Set(rows.map((r) => r.right))].sort((a, b) => a - b); return v.length > 1 ? `${v[0]} and ${v[v.length - 1]}` : `${v[0]}`; };
const num = (v: string | number | null) => (typeof v === "number" ? v.toLocaleString("en-US", { maximumFractionDigits: v >= 100 ? 0 : 2 }) : v);
// an answer: right is the word alone; wrong gives what was said, since that is what a reader would have been told
const said = (x: Said) => (x.mark === "right" ? "right" : x.mark === "declined" ? "declined" : <span className="font-medium text-accent">wrong: {num(x.value)}</span>);

function Panel({ rows, name, note }: { rows: Run[]; name: string; note: string }) {
  return (
    <section className="min-w-0">
      <h3 className="mb-1 text-base">{name}</h3>
      <p className="mb-4 text-xs text-muted">{note}</p>
      <ArmBars runs={rows} label={`${name}: right, wrong and declined, by what Claude could use`} />
    </section>
  );
}

export default function Labs() {
  const n = ours[0].of, m = outside[0].of;
  return (
    <Brand>
      <div className="mx-auto max-w-[1040px]">
        <h1 className="mb-3 text-3xl">What a model gets right about US energy</h1>
        <p className="mb-2 max-w-[68ch] text-base">On questions written from the ERW&apos;s own tables, Claude with the ERW&apos;s tools got {rights(of(ours, ERW))} of {n} right. With the open web and its own code it got {rights(of(ours, CODE))}.</p>
        <p className="mb-8 max-w-[68ch] text-base">On {m} questions from a writer who never saw the ERW, the order turns round: {rights(of(outside, ERW))} with the ERW&apos;s tools, {rights(of(outside, CODE))} with the web and code.</p>

        <figure className="m-0">
          <figcaption className="mb-1 text-xl">How many questions Claude got right, by what it could use</figcaption>
          <p className="mb-5 text-sm text-ink">Each bar is one run: <strong>right</strong> in black, <strong className="text-accent">wrong</strong> in red, <strong className="text-muted">declined</strong> in grey.</p>
          <div className="grid gap-10 lg:grid-cols-2">
            <Panel rows={ours} name={`Our own ${n} questions`} note="Written from the ERW's tables. Favors the ERW." />
            <Panel rows={outside} name={`An outsider's ${m} questions`} note="Written from publishers' files, on any US energy topic. Favors the web." />
          </div>
          <p className="mt-5 max-w-[68ch] text-xs text-muted">Asked on 24 December 2026, ten questions to a fresh reader. One model family, Claude; no other lab&apos;s model was run. Source: ERW benchmark, docs/benchmark/run.</p>
        </figure>

        <div className="mt-6">
          <Fold label="The figures behind the bars">
            <CostTable caption="Right, wrong and declined by run" fmt={(v) => String(v)}
              columns={[{ key: "arm", label: "What Claude could use" }, { key: "set", label: "Questions" }, { key: "right", label: "Right", numeric: true }, { key: "wrong", label: "Wrong", numeric: true }, { key: "sure", label: "Of those, sure of it", numeric: true }, { key: "declined", label: "Declined", numeric: true }]}
              rows={[...ours.map((r) => ({ r, set: `Our own ${n}` })), ...outside.map((r) => ({ r, set: `The outsider's ${m}` }))].map(({ r, set }) => ({ key: set + r.arm + r.run, cells: { arm: r.run ? `${r.arm}, ${r.run}` : r.arm, set, right: r.right, wrong: wrong(r), sure: r.sure, declined: r.declined } }))}
              source="Sure of it: the reader put its own chance of being right at 50% or more." />
          </Fold>
        </div>

        <h2 className="mb-1 mt-12 text-xl">Ten questions that show the gap</h2>
        <p className="mb-4 max-w-[68ch] text-sm">Chosen from our own {n} because the ERW&apos;s tools got them right and web search did not. On the first six, web search with code was right too. No run without tools got any of the ten.</p>
        <CostTable caption="Ten questions, the answer, and what each run said" fmt={(v) => String(num(v))}
          columns={[{ key: "q", label: "Question" }, { key: "key", label: "Answer" }, { key: "web", label: "Web search" }, { key: "code", label: "Web and code" }, { key: "erw", label: "ERW's tools" }]}
          rows={data.ten.map((t) => ({ key: t.id, cells: { q: <span className="block min-w-[30ch] font-normal">{t.question}</span>, key: <span className="font-medium">{num(t.key)}{t.unit ? ` ${t.unit === "pct" ? "%" : t.unit}` : ""}</span>, web: said(t.web), code: said(t.code), erw: said(t.erw) } }))}
          source="The first run of each. Source: docs/benchmark/run/round2.json." />
      </div>
    </Brand>
  );
}
