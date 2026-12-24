import type { Metadata } from "next";
import { Fragment } from "react";
import { Brand } from "@/components/Brand";
import { CostTable, Fold } from "@/components/look";
import data from "@/data/labs.json";
import { ArmBars, wrong, type Run } from "./ArmBars";

// Chain 997 (session 41009), part F: a preview for the owner, not a page of the site. It has no entry in lib/release.ts, so
// a visitor sees the in-review page. Every figure comes from data/labs.json, which docs/benchmark/run/page_data.py writes
// from the round files; none is typed here. The questions of both outside sets are kept private: only their counts are shown.
export const metadata: Metadata = { title: "What a model gets right about US energy", robots: { index: false, follow: false } };

const SAID = [["web", "Web search"], ["code", "Web and code"], ["erw", "ERW's tools"]] as const;
type Said = { mark: string; value: string | number | null; chance: number | null };
const ours = data.ours as Run[], outside = data.outside as Run[], seen = data.seen as Run[];
const of = (rows: Run[], arm: string) => rows.filter((r) => r.arm === arm);
const ERW = "Claude with the ERW's tools only", CODE = "Claude with web search and its own code";
const rights = (rows: Run[]) => { const v = [...new Set(rows.map((r) => r.right))].sort((a, b) => a - b); return v.length > 1 ? `${v[0]} and ${v[v.length - 1]}` : `${v[0]}`; };
const num = (v: string | number | null) => (typeof v === "number" ? v.toLocaleString("en-US", { minimumFractionDigits: v >= 100 ? 0 : 2, maximumFractionDigits: v >= 100 ? 0 : 2 }) : v);
const UNIT: Record<string, string> = { pct: "%", ratio: "", name: "", "kgCO2/USD": " kg a dollar", "USD/MW": " dollars a MW" };
const key = (t: { key: string | number; unit: string | null }) => `${num(t.key)}${t.unit ? UNIT[t.unit] ?? ` ${t.unit}` : ""}`;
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
        <p className="mb-2 max-w-[68ch] text-base">On questions written from the ERW&apos;s own tables, Claude with the ERW&apos;s tools got {rights(of(ours, ERW))} of {n} right. With the open web and its own code it got {rights(of(ours, CODE))}, or {data.web_and_code_if_wording_allowed} if four answers that count differently are allowed: a tie.</p>
        <p className="mb-2 max-w-[68ch] text-base">On {m} questions an outsider wrote from publishers&apos; files, the ERW&apos;s tools fall far behind: {rights(of(outside, ERW))} right, against {rights(of(outside, CODE))} with the web and code.</p>
        <p className="mb-8 max-w-[68ch] text-sm text-muted">An earlier outsider&apos;s {seen[0].of} gave {rights(of(seen, ERW))} against {rights(of(seen, CODE))}. The tools were mended after it, so it is no longer a fair test, and it stands apart in the figures below.</p>

        <figure className="m-0">
          <figcaption><h2 className="mb-1 text-xl">How many questions Claude got right, by what it could use</h2></figcaption>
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
              rows={[...ours.map((r) => ({ r, set: `Our own ${n}` })), ...outside.map((r) => ({ r, set: `The outsider's ${m}` })), ...seen.map((r) => ({ r, set: `The earlier ${seen[0].of}, since seen` }))].map(({ r, set }) => ({ key: set + r.arm + r.run, cells: { arm: r.run ? `${r.arm}, ${r.run}` : r.arm, set, right: r.right, wrong: wrong(r), sure: r.sure, declined: r.declined } }))}
              source="Sure of it: the reader put its own chance of being right at 50% or more." />
          </Fold>
        </div>

        <h2 className="mb-1 mt-12 text-xl">Ten questions that show the gap</h2>
        <p className="mb-4 max-w-[68ch] text-sm">Chosen from our own {n} because the ERW&apos;s tools got them right and web search did not. On the first eight, web search with code was right too. No run without tools got any of the ten.</p>
        <div className="hidden md:block">
          <CostTable caption="Ten questions, the answer, and what each run said"
            columns={[{ key: "q", label: "Question" }, { key: "key", label: "Answer" }, ...SAID.map(([k, label]) => ({ key: k, label }))]}
            rows={data.ten.map((t) => ({ key: t.id, cells: { q: <span className="block min-w-[30ch] font-normal">{t.question}</span>, key: <span className="font-medium">{key(t)}</span>, ...Object.fromEntries(SAID.map(([k]) => [k, said(t[k])])) } }))} />
        </div>
        {/* on a phone the question stands above its answers: in the table the first column would hide them */}
        <ul className="m-0 list-none p-0 md:hidden">
          {data.ten.map((t) => (
            <li key={t.id} className="border-t border-rule py-3 text-sm">
              <p className="mb-2">{t.question}</p>
              <dl className="m-0 grid grid-cols-[14ch_1fr] gap-y-1">
                <dt className="text-muted">Answer</dt><dd className="m-0 font-medium">{key(t)}</dd>
                {SAID.map(([k, label]) => <Fragment key={k}><dt className="text-muted">{label}</dt><dd className="m-0">{said(t[k])}</dd></Fragment>)}
              </dl>
            </li>
          ))}
        </ul>
        <p className="mt-2 text-xs text-muted">The first run of each. Source: docs/benchmark/run/round2.json.</p>
      </div>
    </Brand>
  );
}
