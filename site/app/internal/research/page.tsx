import type { Metadata } from "next";
import fs from "node:fs";
import path from "node:path";
import { cookies } from "next/headers";
import { notFound } from "next/navigation";
import { Brand } from "@/components/Brand";
import { Section } from "@/components/Section";
import { COOKIE } from "@/lib/release";
import { internalOk } from "@/lib/thesis/server";
import { ResearchAnswer, type ResearchCard } from "./ResearchAnswer";
import { ResearchAsk } from "./ResearchAsk";
import { Sixty, readSixty } from "./Sixty";
import { Twenty, readTwenty } from "./Twenty";

// Chain 825 (part B): Research by typed question, internal. A question in; the research engine
// (warehouse/analysis/research/engine.py) picks the tables and the question module by its words; the answer is one
// sentence with its number, one chart drawn with the finding card unchanged, the rows with table, publisher and read day,
// and a Python and a Stata file that reproduce the number. A question the warehouse cannot answer honestly gets a plain
// refusal saying what is held and what is not. No nav link, not indexed, never cached, 404 without the internal cookie.
// The public Research page is untouched. Method: docs/methods/research_typed_questions.md.
export const metadata: Metadata = { title: "Research by question (internal)", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";

type Stored = { computed_at: string; questions: string[]; refusals: string[]; cards: ResearchCard[] };

function stored(): Stored | null {
  const file = path.join(process.cwd(), "data", "research", "answers.json");
  if (!fs.existsSync(file)) return null;
  return JSON.parse(fs.readFileSync(file, "utf-8")) as Stored;
}

export default async function ResearchQuestionsPage() {
  const want = process.env.INTERNAL_COSTS_TOKEN ?? "";
  if (want.length < 24 || !(await internalOk((await cookies()).get(COOKIE)?.value))) notFound();
  const s = stored();
  const sixty = readSixty();
  const twenty = readTwenty();
  const answers = s?.cards.filter((c) => !c.refusal) ?? [];
  const refusals = s?.cards.filter((c) => c.refusal) ?? [];
  const day = s ? new Date(s.computed_at).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }) : "";
  return (
    <Brand>
      <div data-research-page={answers.length}>
        <h1 className="mb-1 text-3xl">Research by question (internal)</h1>
        <p className="mb-5 max-w-3xl text-sm text-muted">
          Type a question. One of the written answers takes it when it asks what that answer gives; no model is called for those. Any other
          question goes to the one planner, the site&apos;s Ask: a model chooses the tables and the reads and writes the sentence. Each read is then run
          again on the warehouse&apos;s own copy of the table by other code, and the card is shown only if every number of the sentence comes back from
          those rows and the Python file prints it again: one sentence with its number, one chart, the rows with each table&apos;s publisher, license
          and read day, and a CSV, a Python and a Stata file. A question it cannot answer honestly gets a plain refusal saying what is held and what is
          not; a held grid&apos;s figures are never shown.
        </p>
        <Section title="Ask">
          <ResearchAsk />
        </Section>
        <Section title={`${answers.length} questions, answered`} aside={day ? `computed ${day}` : "not built"}>
          {s ? (
            <>
              <p className="mb-4 max-w-3xl text-xs text-muted">
                Each was asked three times in three wordings; the three answers agreed, and each headline number matched a hand check against the
                tables by another route. Stata is not on the machine that computed them, so the Stata files were written but not run there.
              </p>
              {answers.map((c) => <ResearchAnswer key={c.id} card={c} stored />)}
            </>
          ) : <p className="text-sm" data-research-stored="none">The stored answers are not built (warehouse/analysis/research/build_page.py).</p>}
        </Section>
        <Section title="Two refusals" aside={`${refusals.length}`}>
          {refusals.map((c) => <ResearchAnswer key={c.card_id} card={c} stored />)}
        </Section>
        {sixty ? (
          <Section title="Sixty test questions for the general path" aside={`asked ${sixty.asked_on}`}>
            <Sixty doc={sixty} />
          </Section>
        ) : null}
        {twenty ? (
          <Section title="Twenty more: oil and power" aside={`run ${twenty.asked_on}`}>
            <Twenty doc={twenty} />
          </Section>
        ) : null}
      </div>
    </Brand>
  );
}
