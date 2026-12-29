import type { Metadata } from "next";
import { Brand } from "@/components/Brand";  // session 261: the page takes the brand (docs/brand.md), as /learn/bill does
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { Section } from "@/components/Section";
import { SETS } from "@/lib/problems";
import { answersInFiles, countWord, editionHolds, editionPath, editions, longDate, teacherPath } from "@/lib/problemEditions";
import { GUIDE, instructorNote } from "@/lib/problemkit";  // session 3650: each set's grids, tables and skills; the instructors' hover
import { Tip } from "@/components/tool/ToolPage";
import { ProblemDecisions } from "./Decisions";  // session 7534 (chain 304): the decisions block

// Session 44: the problem sets' index (lib/problems.ts).
export const metadata: Metadata = { title: "Problem sets" };

export default function ProblemSets() {
  // chain 1010 (TEA-17): for which questions of the newest edition the data file still holds the answer, counted from
  // the edition's own files (lib/problemEditions.ts, answersInFiles), so that a teacher knows which files not to hand out
  const inFiles = editions().length ? answersInFiles(editions()[0]) : null;
  return (
    <Brand>
    <div>
      {/* session 3650: for instructors, the table keys and the method note, as a hover only */}
      <h1 className="mb-1 text-3xl">Problem sets<Tip label="for instructors" id="instructors">For instructors. {instructorNote()}</Tip></h1>
      <p className="mb-5 max-w-3xl text-sm text-muted">
        Questions for an undergraduate class, answered from the warehouse&apos;s own tables. Each question names its tables, and each answer opens to
        a worked solution with the actual numbers and a line on why it matters.
      </p>
      {/* session 293 (Samuel's ruling 8a): each set live, and as a dated edition with a teacher's copy */}
      <p className="mb-5 max-w-3xl text-sm">
        Each set comes two ways. The live set asks its questions of the newest data, so its numbers move as the tables update. A dated edition keeps the
        numbers of its day{editions().length ? <>, the newest of {longDate(editions()[0])}</> : null}: its students&apos; copy has no answers, each question
        comes with the rows it needs, and its teacher&apos;s copy has every answer, ready to print.
        {inFiles && (inFiles.whole.length || inFiles.others) ? (
          <span data-answers-in-files={inFiles.ids.length}> The students&apos; copy shows no answers. For {[...inFiles.whole, ...(inFiles.others ? [`${inFiles.whole.length ? "for " : ""}${countWord(inFiles.others)} other question${inFiles.others === 1 ? "" : "s"}`] : [])].join(", and ")}, the
          data file still holds the answer: hand out the questions without the file.</span>
        ) : null}
      </p>
      <Section title="Sets">
        <ul className="space-y-3">
          {SETS.map((s) => (
            <li key={s.slug}>
              <Link href={`/learn/problems/${s.slug}`} className="text-lg">{s.title}</Link>
              <div className="text-sm text-muted">{s.line}</div>
              {/* session 3650: the grids, the tables and the skills the set uses, and its figures as CSV (public tables only) */}
              {GUIDE[s.slug] ? (
                // session 11000: the line holds table names and file paths in mono, each one word that cannot wrap: on a
                // phone of 360 px the page was 373 px wide (320 px: the same). A name too long for the line now breaks.
                <div className="text-sm [overflow-wrap:anywhere]" data-set-facts={s.slug}>
                  Grid: {GUIDE[s.slug].grids.join(", ")}. Tables: {GUIDE[s.slug].tables.map((t, i) => <span key={t}>{i ? ", " : ""}<Link href={`/data#${t}`} className="font-mono">{t}</Link></span>)}{GUIDE[s.slug].tables.length ? null : "none of the warehouse's"}.
                  {/* session 8901: a set of the whole country also reads the figures behind the site's own pages. Session 30069: said in
                      words; the list told a student paths no reader can open. The set's CSV
                      names the file of each figure. */}
                  {GUIDE[s.slug].files?.length ? <span data-set-files={s.slug}>{" "}It also reads the figures behind this site&apos;s own pages; its CSV says which.</span> : null}
                  {" "}Skills: {GUIDE[s.slug].skills.join(", ")}. <a href={`/learn/problems/${s.slug}/data.csv`} download>The set&apos;s data, CSV</a>.
                </div>
              ) : null}
              {editions().length && editionHolds(s.slug, editions()[0]) ? (
                <div className="text-sm">The live set; <Link href={editionPath(s.slug, editions()[0])}>the edition of {editions()[0]}</Link>; <Link href={teacherPath(s.slug, editions()[0])}>its teacher&apos;s copy</Link>.</div>
              ) : editions().length ? (
                // session 8901: a set added after the newest edition was built has no dated copy yet
                <div className="text-sm" data-no-edition={s.slug}>The live set; no dated edition holds this set yet. The live page shows every answer and worked solution under each question.</div>
              ) : null}
            </li>
          ))}
        </ul>
      </Section>
      {/* session 7534 (chain 304): every set's decisions, each with its default and source on hover */}
      <ProblemDecisions />
    </div>
    </Brand>
  );
}
