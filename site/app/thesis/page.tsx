import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { cookies } from "next/headers";
import Link from "next/link";
import { notFound } from "next/navigation";
import { SiteLink } from "@/components/SiteLink";
import { PitchbookPanel, type ProviderReceived } from "@/components/thesis/PitchbookPanel";
import { Landing } from "@/components/thesis/paper/Landing";
import { ReportTabs } from "@/components/thesis/Report";
import { RunForm } from "@/components/thesis/RunForm";
import { RunWatch } from "@/components/thesis/RunWatch";
import { RunSteps } from "@/components/thesis/HowItWorks";
import { CostTable, Fold, InputsAndResults } from "@/components/look";
import { reviewerMayRead, viewerOf, type Viewer } from "@/lib/thesis/access";
import { FORCED_MARK, FORCED_NOTE } from "@/lib/thesis/niche";
import { EXPECT_MIN, RUN_STEPS, STAGES, tell } from "@/lib/thesis/progress";
import { REVIEWER_RUNS_OFF } from "@/lib/thesis/runwords";
import { isShowcase, showcaseDay, showcaseFor, type Showcase } from "@/lib/thesis/showcase";
import { heldOf, notMapped, notMappedOf, type ProviderPayload } from "@/lib/thesis/providers";
import { getProviderResults, getRun, listRuns, runBy } from "@/lib/thesis/server";
import type { Run, RunRow } from "@/lib/thesis/types";
import { METHOD, arr, cardFacts, choiceOf, hrefOf, str, whenWords, type CardFacts } from "@/lib/thesis/view";

// Session 135: Thesis Builder as a tool of the site. One page, one address: a niche is typed, a run is queued, and the
// report the server writes is drawn here in tabs, with the PitchBook stage's request and answer. Internal: in review
// (lib/release.ts), never indexed, never cached, never exported. The release gate is a curtain and not security, so the
// page checks the internal view's cookie itself; without it the address is not found. A run is read from the database
// through functions that check the internal token (migration 024); the public key reads nothing of the table.
// Nothing on the page says how a report is made: that is the Method note's, one link. The whole state is in the address.
// Session 150: the stage of the data providers takes PitchBook, Harmonic or Crunchbase (lib/thesis/providers.ts). The
// person chooses the provider in the panel before copying the request; the answers of the two new providers are read
// beside the run (migration 025) and the run's own row is read exactly as before.
// Session 14502 (chain 805, Samuel's rulings of 6 December 2026). Run is off for a reviewer (B1): the form is drawn with
// its button disabled and one line, the route refuses, and nothing on the page promises a reviewer a run. The finished
// reports are the headline: each card states one finding, read from its stored run. The page explains itself without a
// run: the steps of a run open as a numbered strip, then the table of what each tab holds. The "Try" examples are the
// niches of the reports listed. The internal view's Run box is as it was.
export const metadata: Metadata = { title: "Thesis Builder", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";

const STATUS: Record<string, string> = { queued: "Queued", running: "Running", done: "Done", failed: "Failed" };
const GAP = "cursor-help whitespace-nowrap border-b border-dotted border-muted text-[11px] italic text-muted";
// session 14000 (look B, the mockup "Thesis"): the seven parts were a Fold under the title ("What a report covers",
// HowItWorks); the mockup draws them as a table at the right, "What a report holds": the tab, its line and the kind of
// source it reads, each word read from the strip's list (lib/thesis/progress.ts). A part whose source is the lead's
// cited sources (reads "") says so in its cell. Trends on fog, as the mockup has it: its charts are the real series.
// Session 14502: the table stands under the steps of a run ("how a run works, in order, and what each tab holds"); its
// title at 20 px, a size of the brand's six, as the other section titles of the page.
function Holds() {
  return (
    <section aria-label="What a report holds" data-thesis-holds={STAGES.length}>
      <h2 className="mb-2 font-serif text-[20px] font-semibold text-ink">What a report holds</h2>
      {/* session 14502: at a phone's width the three columns left the third past the table's box (read at 390 px), so
          under 640 px the same rows are a list, each tab with its line and where it comes from; the table from 640 px */}
      <div className="hidden sm:block">
        <CostTable caption="What a report holds"
          columns={[{ key: "tab", label: "Tab" }, { key: "holds", label: "What it holds" }, { key: "from", label: "Where it comes from" }]}
          rows={STAGES.map((st, i) => ({ key: st.id, highlight: st.id === "trends",
            cells: { tab: `${i + 1}. ${st.label}`, holds: st.line, from: <span className="text-muted">{st.reads || "Cited sources"}</span> } }))} />
      </div>
      <ol className="m-0 list-none border-t border-ink p-0 sm:hidden" data-thesis-holds-list={STAGES.length}>
        {STAGES.map((st, i) => (
          <li key={st.id} className={`border-b border-rule px-1 py-2 ${st.id === "trends" ? "bg-paper" : ""}`}>
            <p className="m-0 text-sm font-semibold text-ink">{i + 1}. {st.label}</p>
            <p className="m-0 mt-0.5 text-sm leading-snug text-ink">{st.line}</p>
            <p className="m-0 mt-0.5 text-xs text-muted">Where it comes from: {st.reads || "Cited sources"}</p>
          </li>
        ))}
      </ol>
    </section>
  );
}

function Runs({ runs, selected }: { runs: RunRow[]; selected: string | null }) {
  if (!runs.length) return <p className="text-sm text-muted" data-thesis-runs="0">No run yet.</p>;
  return (
    <div className="max-h-[22rem] overflow-auto border border-rule">
      <table className="w-full min-w-[820px] border-collapse text-sm" data-thesis-runs={runs.length}>
        <thead>
          <tr className="sticky top-0 border-b border-rule bg-panel text-xs text-muted">
            <th className="py-1 pl-2 pr-3 text-left font-normal">Niche</th><th className="pr-3 text-left font-normal">Stage</th><th className="pr-3 text-left font-normal">Geography</th>
            <th className="pr-3 text-left font-normal">Status</th><th className="pr-3 text-left font-normal">Requested</th><th className="pr-2 text-right font-normal">Companies</th>
          </tr>
        </thead>
        <tbody>
          {runs.map((r) => { const id = str(r?.run_id), on = id === selected, status = str(r?.status);
            return (
              <tr key={id} className={`border-b border-rule/70 ${on ? "bg-paper" : "bg-white"}`} data-run={id} data-status={status} aria-current={on ? "true" : undefined}>
                <th scope="row" className="max-w-[26rem] py-1 pl-2 pr-3 text-left font-normal">
                  <Link href={hrefOf({ run: id, tab: "scope" })} className={`text-ink underline decoration-rule underline-offset-2 hover:text-accent ${on ? "font-semibold" : ""}`} title="Open this run">{str(r?.niche)}</Link>
                </th>
                <td className="pr-3 text-xs">{str(r?.stage)}</td>
                <td className="pr-3 text-xs">{str(r?.geography)}</td>
                <td className="whitespace-nowrap pr-3" title={status === "failed" ? str(r?.note) : undefined}>{STATUS[status] ?? status}</td>
                <td className="whitespace-nowrap pr-3 text-xs tabular-nums text-muted">{whenWords(str(r?.requested_at))}</td>
                {/* chain 900 (session 21037), row AF2 of docs/state/after_freeze.md: the count is the report's own Companies tab
                    (migration 043, thesis_list); the PitchBook column is out of the table until a run holds an answer a
                    reader may see (on 18 December none of 63 finished runs did, and 55 read "Companies 0") */}
                <td className="pr-2 text-right tabular-nums">{status === "done" && typeof r?.companies === "number" ? r.companies : <span className={GAP} title={status === "failed" ? "The run failed." : "The run has not finished."} data-missing="not_held">{status === "failed" ? "none" : "not yet"}</span>}</td>
              </tr>
            ); })}
        </tbody>
      </table>
    </div>
  );
}

/** What the panel says of each answer of Harmonic or Crunchbase the run holds. */
function received(run: Run): ProviderReceived[] {
  return heldOf(run).filter((h) => h.provider !== "pitchbook").map((h) => {
    const p = h.payload as ProviderPayload;
    const all = [...arr(p.companies), ...arr(p.additional_companies)];
    const fields = [...notMapped(p.not_mapped), ...all.flatMap((c) => notMappedOf(c)), ...arr(p.lists).flatMap((l) => arr(l?.results).flatMap((r) => notMapped(r?.not_mapped)))];
    return { provider: h.provider, pulled_on: str(p.pulled_on), pasted_at: h.pasted_at, found: arr(p.companies).filter((c) => c?.found).length, asked: arr(p.companies).length,
      more: arr(p.additional_companies).filter((c) => c?.found).length, lists: arr(p.lists).length, not_mapped: fields.length };
  });
}

function Selected({ run, choice, viewer }: { run: Run; choice: ReturnType<typeof choiceOf>; viewer: Viewer }) {
  const told = tell(run, Date.now());       // chain 805: a run queued or running past its job's limit is told as stopped
  const status = told.kind === "stopped" ? "failed" : str(run.status);
  const report = run.report && typeof run.report === "object" ? run.report : null;
  return (
    <section className="mt-7" aria-label="The selected run" data-thesis-run={run.run_id} data-status={status}>
      <header className="mb-3 border-b border-rule pb-2">
        <h2 className="font-serif text-2xl text-accent">{str(run.niche)}
          {/* session 169: a run started with "Run anyway" on a niche the gate refused is flagged on its report */}
          {report?.gate?.forced === true ? <>{" "}<span className="cursor-help whitespace-nowrap rounded-sm border border-accent px-1 align-middle font-sans text-xs font-semibold text-accent" title={FORCED_NOTE} data-thesis-forced="1">{FORCED_MARK}</span></> : null}
        </h2>
        <p className="mt-0.5 text-xs text-muted">
          {[str(run.stage), str(run.geography)].filter(Boolean).join(", ")}{str(run.stage) || str(run.geography) ? " | " : ""}
          {/* session 13505 (first-visit FT8): a reviewer reads one time once the run has finished; the internal view keeps all four */}
          {viewer.kind === "reviewer" && run.finished_at ? <>{STATUS[status] ?? status} | finished {whenWords(str(run.finished_at))}</> : <>
          {STATUS[status] ?? status} | requested {whenWords(str(run.requested_at))}
          {run.finished_at ? ` | finished ${whenWords(str(run.finished_at))}` : run.started_at ? ` | started ${whenWords(str(run.started_at))}` : ""}
          {viewer.kind === "internal" && report?.built ? ` | report built ${whenWords(str(report.built))}` : ""}
          </>}
        </p>
        {/* session 14500: a report written from the research earlier runs of the niche kept says so (docs/methods/thesis.md,
            "A report written from kept research") */}
        {Array.isArray(report?.research_from) && report.research_from.length
          ? <p className="mt-0.5 max-w-[68ch] text-xs text-muted" data-thesis-kept={report.research_from.length}>Written from the research of {report.research_from.length} earlier runs on this niche and one short pass of searches.</p>
          : null}
      </header>
      {status === "queued" || status === "running" ? <RunWatch runId={run.run_id} status={status} note={str(run.note)} requestedAt={str(run.requested_at) || null} startedAt={str(run.started_at) || null} /> : null}
      {status === "failed" ? (
        <div className="mb-4 border border-accent bg-panel px-3 py-2 text-sm" role="alert" data-thesis-failed={told.kind === "stopped" ? "stopped" : "1"}>
          <p className="font-semibold">{told.kind === "stopped" ? "The run stopped." : "The run failed."}</p>
          <p className="mt-0.5">{told.kind === "stopped" || told.kind === "failed" ? told.note : str(run.note)}</p>
        </div>
      ) : null}
      {status === "done" && viewer.kind === "internal" ? <PitchbookPanel runId={run.run_id} niche={str(run.niche)} request={run.pitchbook_request ?? null} pitchbookKey={run.pitchbook_key ?? null} pitchbook={run.pitchbook ?? null} receivedAt={run.pitchbook_received_at ?? null} others={received(run)} /> : null}
      {report ? <ReportTabs run={run} choice={choice} /> : status === "done" ? <p className="text-sm text-muted" data-thesis-empty="1">This run holds no report.</p> : null}
    </section>
  );
}

// session 14000 (look B, the mockup "Thesis"): the page led with one figure, the minutes a report takes, very large in the
// serif and cardinal, the count of tabs beside it. Session 14502 (the ruling for part C of 6 December 2026): the finished
// reports are the headline, so the lead is one sentence over them and the minutes stand beside the reports as a small
// fact (Cards). A reviewer starts no run (ruling B1): the sentence a reviewer reads names no Run; the internal view
// keeps the sentence it had, word for word.
// Session 14500 (6 December 2026, the owner's word: "A report that does not reach the bar is not shown; three strong ones
// or fewer, never a weak third"): a reviewer's list may be empty. The page then says so in one plain sentence, and the
// steps and the tabs' table below still say what a run does and what a report holds.
const NO_REPORT_YET = "No finished report is listed yet.";

function Lead({ reviewer, reports }: { reviewer: boolean; reports: number }) {
  return (
    <section aria-label="A report" data-thesis-lead="1">
      <p className="m-0 max-w-[68ch] text-base leading-normal text-ink">
        {reviewer
          ? <>A market report on one energy niche, written from cited sources, with every claim beside its source.{" "}{reports === 0 ? NO_REPORT_YET : reports === 1 ? "Open the finished report below." : "Open a finished report below."}</>
          : <>Name one product for one customer and press Run. A market report on that niche opens here, tab by tab, with every claim beside its source.</>}
      </p>
    </section>
  );
}

/** The finished reports a reviewer is shown, as a list ruled between rows (lib/thesis/showcase.ts). Session 14000: the
 * list is the viewer's own (showcaseFor), so a report kept for the internal view is not drawn for a reviewer.
 * Session 14502: the cards are the page's headline. Each states one finding, the report's own first trend Fact, word
 * for word, read from the stored run when the page is drawn (`facts`, lib/thesis/view.ts cardFacts) and never typed;
 * its counts of charts and of sources are the report's own when it was read, and the list's otherwise. A card whose
 * run could not be read is drawn without the line. One, two or three rows draw alike. The minutes a run takes stand
 * at the right of the heading as a small fact. For a reviewer the line under the list says where the reports were
 * written (the first sentence of the internal view's fold in the Ask box, Machine). */
function Cards({ selected, list, facts, reviewer }: { selected: string | null; list: Showcase[]; facts: Map<string, CardFacts>; reviewer: boolean }) {
  if (!list.length) return null;
  return (
    <section aria-label="Finished reports" data-thesis-cards={list.length}>
      <div className="mb-2 flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1">
        <h2 className="m-0 font-serif text-[20px] font-semibold text-ink">Finished reports</h2>
        <p className="m-0 text-xs text-muted" data-thesis-minutes="1">A run takes about {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes</p>
      </div>
      {/* chain 800 (session 13081, look B; the brand read's Thesis change 2): the boxed cards are one list ruled between
          rows, each row one link; the open report's row on fog. Window 2's words as they were. The link keeps a class
          with "border" in it (border-0), so the brand's underline of a link in a list item (app/tokens.css) leaves the
          row's two small lines alone; the title carries its own rule-colored underline, cardinal under the pointer. */}
      <ul className="m-0 list-none border-y border-rule p-0">
        {list.map((s) => {
          const on = s.run_id === selected;
          const read = facts.get(s.run_id) ?? null;
          // the card as it is drawn: the report's own counts when its run was read, the list's otherwise
          const c = read ? { ...s, drawn: read.drawn, sources: read.sources } : s;
          return (
            <li key={c.run_id} className="border-b border-rule last:border-b-0">
              <Link href={hrefOf({ run: c.run_id, tab: "trends" })} aria-current={on ? "true" : undefined} data-thesis-card={c.run_id}
                className={`group block border-0 px-2 py-3 ${on ? "bg-paper" : "hover:bg-paper"}`}>
                <span className="block underline decoration-rule decoration-1 underline-offset-4 group-hover:text-accent font-serif text-xl leading-snug text-ink">{c.niche}</span>
                {/* session 14502: the finding, the report's own first trend Fact as the run wrote it */}
                {read?.finding ? <span className="mt-1.5 block max-w-[68ch] text-sm leading-normal text-ink" data-thesis-finding="1">{read.finding}</span> : null}
                {/* session 13501 (first-visit read FT21): plain words, the day read from the run's id, never typed */}
                <span className="mt-1.5 block text-xs text-ink" data-thesis-counts={read ? "report" : "list"}>{c.drawn} charts from published data, {c.sources} sources cited</span>
                <span className="mt-0.5 block text-xs text-muted">Written on {showcaseDay(c.run_id)} in {c.minutes} minutes, for USD {c.usd.toFixed(2)}</span>
              </Link>
            </li>
          );
        })}
      </ul>
      {/* session 14000 (look B, the mockup "Thesis"): the line that stood here (data-thesis-machine) folds in the Ask box,
          under "Charts in a run from this page: EIA series only", as the mockup has it (Machine). Session 14502: that
          fold is the internal view's alone (a reviewer starts no run from the page); a reviewer reads its first
          sentence here, open */}
      {reviewer ? <p className="mb-0 mt-2 max-w-[68ch] text-xs text-ink" data-thesis-machine="reviewer">{list.length === 1 ? "This report was" : "These reports were"} written on the ERW&apos;s own machine, with the warehouse&apos;s tables.</p> : null}
    </section>
  );
}

/** Session 12410 (hostile read T8): a run from this page goes to GitHub, which holds no warehouse table. Session 14000
 * (look B, the mockup "Thesis"): the line stood open under the finished reports; it folds in the Ask box, the summary
 * stating its answer, the words unchanged inside. Drawn only while a finished report is listed, as before. */
function Machine() {
  return (
    <Fold label="Charts in a run from this page" value="EIA series only">
      <p className="m-0 max-w-[68ch] text-xs" data-thesis-machine="1">
        These reports were written on the ERW&apos;s own machine, with the warehouse&apos;s tables.
        A run from this page draws its trends from EIA series only.
      </p>
    </Fold>
  );
}

/** Session 14000 (look B, the mockup "Thesis"): the page closes, as the mockup does, on two folds under the reports,
 * each stating its answer. Their words are the Method note's (docs/methods/thesis.md: "the market is the ERW's work",
 * "What the report cannot tell you"), the minutes and the count of tabs read from lib/thesis/progress.ts (Closing,
 * below Steps). */
/** Session 14502 (Samuel's ruling of 6 December 2026: the page explains itself without a run, "how a run works, in
 * order, and what each tab holds"): the steps of a run, open, as a numbered strip (RunSteps), over the table of the
 * tabs (Holds). Until this session the steps were four sentences in a closed fold. */
function Steps() {
  return (
    <section aria-label="How a run works" data-thesis-how="steps">
      <h2 className="mb-3 font-serif text-[20px] font-semibold text-ink">How a run works</h2>
      <RunSteps />
      <p className="mb-0 mt-4 text-sm">Every step, and the check on each number: <SiteLink href={METHOD}>Method note</SiteLink>.</p>
    </section>
  );
}

function Closing({ stepsAbove }: { stepsAbove: boolean }) {
  return (
    <section aria-label={stepsAbove ? "What a report does not do" : "How a run works"} data-thesis-closing={stepsAbove ? "1" : "2"}>
      {/* session 14502: with no run open the steps stand open above (Steps); under an open report they fold here, the
          same strip inside */}
      {stepsAbove ? null : (
        <Fold label="How a run works" value={<>{RUN_STEPS.length} steps in order</>}>
          <RunSteps />
          <p className="mb-0 mt-4 text-sm">Every step, and the check on each number: <SiteLink href={METHOD}>Method note</SiteLink>.</p>
        </Fold>
      )}
      <Fold label="What a report does not do" value="pick a winner">
        <ul className="m-0 max-w-[68ch] list-disc pl-5 text-sm leading-snug">
          <li>The report is neutral: it describes the market and never argues which company or approach will win.</li>
          <li>The ERW does not search for companies: the companies in a report are the ones its sources name, and it ranks none.</li>
          <li>It finds what is written down, and a source can be wrong: each claim keeps its link, so you can read the source yourself.</li>
        </ul>
      </Fold>
    </section>
  );
}

export default async function Thesis({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const sp = await searchParams;
  const asked = Array.isArray(sp.as) ? sp.as[0] : sp.as;
  // chain 805: the internal view, or a reviewer let in by the reviewer link (lib/thesis/access.ts); nobody else
  const viewer = await viewerOf(await cookies(), asked ?? null);
  if (!viewer) notFound();
  const choice = choiceOf(sp);
  const internal = viewer.kind === "internal";
  const paper = (Array.isArray(sp.look) ? sp.look[0] : sp.look) === "paper";      // chain 1012: the new front page is drawn only when asked for

  let runs: RunRow[] | null = null;
  if (internal) {
    try {
      runs = arr(await listRuns());
    } catch (e) {
      console.error(`[erw] thesis: the runs could not be read: ${(e as Error).message}`);
    }
  }
  // session 14502 (Samuel's ruling B1 of 6 December 2026): Run is off for a reviewer, so the count of a reviewer's runs
  // used over the review (migration 041, thesis_used_by) is no longer read here; the Run box says no count
  const showcase = showcaseFor(viewer.kind === "reviewer");   // session 14000: a reviewer's list leaves out the internal-only report
  // session 14502: each listed report's card states one finding, the report's own first trend Fact, so the listed runs
  // are read here, together, as the selected run is read below (the selected run is read once, there). A run that
  // cannot be read leaves its card without the line; nothing else on the page waits on it.
  const listed = Promise.all(showcase.filter((s) => s.run_id !== choice.run).map((s) => getRun(s.run_id).then(
    (got): [string, CardFacts | null] => [s.run_id, got && typeof got === "object" ? cardFacts(got.report) : null],
    (e: Error): [string, CardFacts | null] => { console.error(`[erw] thesis: a listed report could not be read: ${e.message}`); return [s.run_id, null]; })));
  let run: Run | null = null;
  let unread = false;
  if (choice.run) {
    try {
      const got = await getRun(choice.run);
      run = got && typeof got === "object" && typeof got.run_id === "string" ? got : null;
    } catch (e) {
      unread = true;
      console.error(`[erw] thesis: the run could not be read: ${(e as Error).message}`);
    }
    if (run && viewer.kind === "reviewer" && !isShowcase(run.run_id, true)) {
      const id = run.run_id;
      // session 14502: while Run is off for a reviewer (ruling B1) no reviewer holds a run of their own, so a reviewer
      // opens the listed reports and no other run, whatever its address. (Read on a local build as a reviewer: the
      // report kept for the internal view opened by its address, through the rule for a reviewer's own runs while
      // migration 041 is not applied; Samuel's word of 5 December is that it does not.)
      const by = REVIEWER_RUNS_OFF ? null : await runBy(id).then((v) => (typeof v === "string" ? v : null), (e: Error) => (/HTTP 404/.test(e.message) ? undefined : null));
      if (REVIEWER_RUNS_OFF || !reviewerMayRead(viewer, run, false, by)) run = null;
    }
    if (run && run.status === "done" && internal) {
      // the answers of the providers beside PitchBook, kept beside the run. A database that does not hold their
      // store yet (migration 025) answers with an error: the run is then shown as it always was, PitchBook's alone.
      try {
        run = { ...run, providers: arr(await getProviderResults(run.run_id)) };
      } catch (e) {
        console.error(`[erw] thesis: the providers' answers could not be read: ${(e as Error).message}`);
      }
    }
  }
  const facts = new Map<string, CardFacts>();
  for (const [id, f] of await listed) if (f) facts.set(id, f);
  if (run && showcase.some((s) => s.run_id === run?.run_id)) { const f = cardFacts(run.report); if (f) facts.set(run.run_id, f); }
  const reviewer = viewer.kind === "reviewer" ? { preview: viewer.preview, reports: showcase.length } : null;
  // session 13505 (FT17): no second column to draw. Session 14000: with no run open the right column holds the lead and
  // the table of tabs, so the form stands alone only beside an open run with no finished report listed
  const lone = !internal && !showcase.length && Boolean(choice.run);
  const ask = (
    <section aria-label="Ask for a report" className="flex flex-col gap-4 border border-rule bg-paper p-4">
      <h2 className="m-0 font-serif text-[20px] font-semibold text-ink">Ask for a report</h2>
      <RunForm reviewer={reviewer} />
      {/* session 14000 (look B, the mockup "Thesis"): the machine line, folded, under the form's own fold. Session 14502:
          for the internal view only, which alone starts a run from this page; a reviewer reads where the listed reports
          were written under the reports themselves (Cards) */}
      {internal && showcase.length ? <Machine /> : null}
    </section>
  );

  // chain 1002 (session 44005), for Samuel's pick: the new front page, with the Run box, the finished reports and the runs
  // below it. Chain 1012 (session 44118): it is drawn only for the internal view at /thesis?look=paper (/thesis/paper leads
  // there), so that /thesis itself, an open run, and everything a reviewer sees are drawn as before.
  if (internal && paper && !choice.run) return (
    <Landing>
      <div className="cols c-48" data-thesis="1" data-thesis-viewer="internal">
        <div>{ask}</div>
        <section aria-label="Runs">
          <Cards selected={null} list={showcase} facts={facts} reviewer={false} />
          <h2 className="mb-2 font-serif text-[20px] font-semibold text-ink">Runs</h2>
          {runs ? <Runs runs={runs} selected={null} /> : <p className="text-sm" role="alert" data-thesis-unread="1">Runs could not be read.</p>}
        </section>
      </div>
    </Landing>
  );

  return (
    <Brand>
    <div className="border border-rule bg-white px-3 py-4 text-ink sm:px-5" data-thesis="1" data-thesis-viewer={viewer.kind}>
      {/* session 14000 (look B, the mockup "Thesis"): the title in ink at 38 px with the views at its right (Run a report,
          the Method note); the lead sentence and its minutes move into the figure at the right of the form (Lead) */}
      <header className="mb-7 flex flex-wrap items-baseline justify-between gap-x-8 gap-y-3 border-b border-rule pb-4">
        <h1 className="m-0 font-serif text-[32px] font-semibold leading-tight text-ink sm:text-[38px]">Thesis Builder</h1>
        <nav aria-label="Views" className="flex flex-wrap items-baseline gap-x-6 gap-y-1 text-[15px]">
          {/* session 14502: a reviewer starts no run (ruling B1), so the view a reviewer is on is named for what it holds */}
          <span aria-current="page" className="border-b-2 border-accent pb-0.5 font-semibold text-ink">{internal ? "Run a report" : "Reports"}</span>
          <SiteLink href={METHOD}>Method note</SiteLink>
          {internal ? <span className="text-xs text-muted">internal</span> : viewer.preview ? <span className="text-xs text-muted" data-thesis-preview="1">preview of a reviewer&apos;s page</span> : null}
        </nav>
      </header>

      {run ? <Selected run={run} choice={choice} viewer={viewer} />
        : choice.run ? <p className="mb-6 text-sm" role="alert" data-thesis-norun="1">{unread ? "This run could not be read." : "No run is held under this address."}</p>
        : null}

      {/* session 13505 (first-visit FT17): a reader who is not the internal view, with no finished report listed, gets
          the form alone, not a form beside an empty column. Chain 800 (session 13081, look B): otherwise the inputs at
          the left (320 px, InputsAndResults) and the results at the right; the Ask box drawn as the InputPanel is: fog,
          one rule, its title in the serif at 20 px */}
      <div className={run ? "mt-8" : undefined}>
        {lone ? (
          <div className="max-w-[36rem]">{ask}</div>
        ) : (
          <InputsAndResults inputs={ask} resultsFirst={!internal}>
            {/* session 14502 (the rulings of 6 December 2026): the finished reports first, as the headline, under one
                sentence; then how a run works, in order, open; then what each tab holds; then what a report does not do */}
            {choice.run ? null : <Lead reviewer={!internal} reports={showcase.length} />}
            <Cards selected={choice.run} list={showcase} facts={facts} reviewer={!internal} />
            {choice.run ? null : <Steps />}
            {choice.run ? null : <Holds />}
            {/* session 14000 (look B, the mockup "Thesis"): the closing folds under the reports */}
            <Closing stepsAbove={!choice.run} />
            {internal ? (
              <section aria-label="Runs">
                <h2 className="mb-1 text-sm font-semibold">Runs</h2>
                {runs ? <Runs runs={runs} selected={choice.run} /> : <p className="text-sm" role="alert" data-thesis-unread="1">Runs could not be read.</p>}
              </section>
            ) : null}
          </InputsAndResults>
        )}
      </div>
    </div>
    </Brand>
  );
}
