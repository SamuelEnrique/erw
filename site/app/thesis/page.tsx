import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { cookies } from "next/headers";
import Link from "next/link";
import { notFound } from "next/navigation";
import { SiteLink } from "@/components/SiteLink";
import { PitchbookPanel, type ProviderReceived } from "@/components/thesis/PitchbookPanel";
import { ReportTabs } from "@/components/thesis/Report";
import { RunForm } from "@/components/thesis/RunForm";
import { RunWatch } from "@/components/thesis/RunWatch";
import { CostTable, Fold, HeadlineFigure, InputsAndResults } from "@/components/look";
import { THESIS_RUNS_PER_TOKEN } from "@/lib/reviewer";
import { reviewerMayRead, runCap, viewerOf, type Viewer } from "@/lib/thesis/access";
import { FORCED_MARK, FORCED_NOTE } from "@/lib/thesis/niche";
import { EXPECT_MIN, STAGES, tell } from "@/lib/thesis/progress";
import { isShowcase, showcaseDay, showcaseFor, type Showcase } from "@/lib/thesis/showcase";
import { heldOf, notMapped, notMappedOf, type ProviderPayload } from "@/lib/thesis/providers";
import { getProviderResults, getRun, listRuns, runBy, usedBy } from "@/lib/thesis/server";
import type { Run, RunRow } from "@/lib/thesis/types";
import { METHOD, arr, choiceOf, hrefOf, str, whenWords } from "@/lib/thesis/view";

// Session 135: Thesis Builder as a tool of the site. One page, one address: a niche is typed, a run is queued, and the
// report the server writes is drawn here in tabs, with the PitchBook stage's request and answer. Internal: in review
// (lib/release.ts), never indexed, never cached, never exported. The release gate is a curtain and not security, so the
// page checks the internal view's cookie itself; without it the address is not found. A run is read from the database
// through functions that check the internal token (migration 024); the public key reads nothing of the table.
// Nothing on the page says how a report is made: that is the Method note's, one link. The whole state is in the address.
// Session 150: the stage of the data providers takes PitchBook, Harmonic or Crunchbase (lib/thesis/providers.ts). The
// person chooses the provider in the panel before copying the request; the answers of the two new providers are read
// beside the run (migration 025) and the run's own row is read exactly as before.
export const metadata: Metadata = { title: "Thesis Builder", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";

const STATUS: Record<string, string> = { queued: "Queued", running: "Running", done: "Done", failed: "Failed" };
const PB: Record<string, string> = { received: "received", pending: "pending", none: "not asked" };
const GAP = "cursor-help whitespace-nowrap border-b border-dotted border-muted text-[11px] italic text-muted";
// session 14000 (look B, the mockup "Thesis"): the seven parts were a Fold under the title ("What a report covers",
// HowItWorks); the mockup draws them as a table at the right, "What a report holds": the tab, its line and the kind of
// source it reads, each word read from the strip's list (lib/thesis/progress.ts). A part whose source is the lead's
// cited sources (reads "") says so in its cell. Trends on fog, as the mockup has it: its charts are the real series.
function Holds() {
  return (
    <section aria-label="What a report holds" data-thesis-holds={STAGES.length}>
      <h2 className="mb-2 font-serif text-[22px] font-semibold text-ink">What a report holds</h2>
      <CostTable caption="What a report holds"
        columns={[{ key: "tab", label: "Tab" }, { key: "holds", label: "What it holds" }, { key: "from", label: "Where it comes from" }]}
        rows={STAGES.map((st, i) => ({ key: st.id, highlight: st.id === "trends",
          cells: { tab: `${i + 1}. ${st.label}`, holds: st.line, from: <span className="text-muted">{st.reads || "Cited sources"}</span> } }))} />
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
            <th className="pr-3 text-left font-normal">Status</th><th className="pr-3 text-left font-normal">Requested</th><th className="pr-3 text-right font-normal">Companies</th><th className="pr-2 text-left font-normal">PitchBook</th>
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
                <td className="pr-3 text-right tabular-nums">{status === "done" && typeof r?.companies === "number" ? r.companies : <span className={GAP} title={status === "failed" ? "The run failed." : "The run has not finished."} data-missing="not_held">{status === "failed" ? "none" : "not yet"}</span>}</td>
                <td className="whitespace-nowrap pr-2 text-xs">{PB[str(r?.pitchbook)] ?? ""}</td>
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

// session 14000 (look B, the mockup "Thesis"): the page leads with its one figure, the minutes a report takes, very large
// in the serif and cardinal (HeadlineFigure), the count of tabs beside it, and the sentence under them; the lead sentence
// that stood under the title is the figure's label, in the same words.
function Lead() {
  return (
    <section aria-label="A report" className="border-b border-rule pb-7" data-thesis-lead="1">
      <HeadlineFigure label="A market report on one energy niche, from cited sources"
        value={<>{EXPECT_MIN.low} to {EXPECT_MIN.high}</>} unit="minutes a report"
        secondary={[{ value: STAGES.length, label: "Tabs, each cited" }]} />
      {/* the mockup sets this sentence in the body face at 16 px, not as the figure's serif sentence */}
      <p className="mb-0 mt-4 max-w-[68ch] text-base leading-normal text-ink">Name one product for one customer and press Run. A market report on that niche opens here, tab by tab, with every claim beside its source.</p>
    </section>
  );
}

/** The finished reports a reviewer is shown, as a list ruled between rows (lib/thesis/showcase.ts). Session 14000: the
 * list is the viewer's own (showcaseFor), so a report kept for the internal view is not drawn for a reviewer. */
function Cards({ selected, list }: { selected: string | null; list: Showcase[] }) {
  if (!list.length) return null;
  return (
    <section aria-label="Finished reports" data-thesis-cards={list.length}>
      <h2 className="mb-2 text-sm font-semibold">Finished reports</h2>
      {/* chain 800 (session 13081, look B; the brand read's Thesis change 2): the boxed cards are one list ruled between
          rows, each row one link; the open report's row on fog. Window 2's words as they were. The link keeps a class
          with "border" in it (border-0), so the brand's underline of a link in a list item (app/tokens.css) leaves the
          row's two small lines alone; the title carries its own rule-colored underline, cardinal under the pointer. */}
      <ul className="m-0 list-none border-y border-rule p-0">
        {list.map((c) => {
          const on = c.run_id === selected;
          return (
            <li key={c.run_id} className="border-b border-rule last:border-b-0">
              <Link href={hrefOf({ run: c.run_id, tab: "trends" })} aria-current={on ? "true" : undefined} data-thesis-card={c.run_id}
                className={`group block border-0 px-2 py-3 ${on ? "bg-paper" : "hover:bg-paper"}`}>
                <span className="block underline decoration-rule decoration-1 underline-offset-4 group-hover:text-accent font-serif text-xl leading-snug text-ink">{c.niche}</span>
                {/* session 13501 (first-visit read FT21): plain words, the day read from the run's id, never typed */}
                <span className="mt-1.5 block text-xs text-ink">{c.drawn} charts from published data, {c.sources} sources cited</span>
                <span className="mt-0.5 block text-xs text-muted">Written on {showcaseDay(c.run_id)} in {c.minutes} minutes, for USD {c.usd.toFixed(2)}</span>
              </Link>
            </li>
          );
        })}
      </ul>
      {/* session 14000 (look B, the mockup "Thesis"): the line that stood here (data-thesis-machine) folds in the Ask box,
          under "Charts in a run from this page: EIA series only", as the mockup has it (Machine) */}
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
 * "What the report cannot tell you"), the minutes and the count of tabs read from lib/thesis/progress.ts. */
function Closing() {
  return (
    <section aria-label="How a run works" data-thesis-closing="2">
      <Fold label="How a run works, step by step" value={<>{STAGES.length} tabs in order, about {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes</>}>
        <ol className="m-0 max-w-[68ch] list-decimal pl-5 text-sm leading-snug">
          <li>You name one product for one customer, with a stage and a geography if you like, and press Run.</li>
          <li>The run writes the {STAGES.length} tabs in order, from {STAGES[0].label} to {STAGES[STAGES.length - 1].label}; each claim keeps the source it rests on.</li>
          <li>A number is written only if a cited source holds it; where the sources say nothing, the cell says so.</li>
          <li>The report opens on this page, tab by tab, about {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes after Run.</li>
        </ol>
        <p className="mb-0 mt-2 text-sm">Every step, and the check on each number: <SiteLink href={METHOD}>Method note</SiteLink>.</p>
      </Fold>
      <Fold label="What a report does not do" value="pick a winner">
        <ul className="m-0 max-w-[68ch] list-disc pl-5 text-sm leading-snug">
          <li>The report is neutral: it describes the market and never argues which company or approach will win.</li>
          <li>The ERW does not search for companies; the incumbents are the ones its sources name.</li>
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

  let runs: RunRow[] | null = null;
  if (internal) {
    try {
      runs = arr(await listRuns());
    } catch (e) {
      console.error(`[erw] thesis: the runs could not be read: ${(e as Error).message}`);
    }
  }
  // a reviewer's runs used over the review (migration 041); null while it is not applied (the cap by day stands alone)
  let used: number | null = null;
  if (viewer.kind === "reviewer" && !viewer.preview) {
    try {
      const n = await usedBy(viewer.label);
      used = typeof n === "number" ? n : null;
    } catch {
      used = null;
    }
  }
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
      const by = await runBy(id).then((v) => (typeof v === "string" ? v : null), (e: Error) => (/HTTP 404/.test(e.message) ? undefined : null));
      if (!reviewerMayRead(viewer, run, false, by)) run = null;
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
  const reviewer = viewer.kind === "reviewer" ? { preview: viewer.preview, cap: runCap(), perDay: THESIS_RUNS_PER_TOKEN, used } : null;
  const showcase = showcaseFor(viewer.kind === "reviewer");   // session 14000: a reviewer's list leaves out the internal-only report
  // session 13505 (FT17): no second column to draw. Session 14000: with no run open the right column holds the lead and
  // the table of tabs, so the form stands alone only beside an open run with no finished report listed
  const lone = !internal && !showcase.length && Boolean(choice.run);
  const ask = (
    <section aria-label="Ask for a report" className="flex flex-col gap-4 border border-rule bg-paper p-4">
      <h2 className="m-0 font-serif text-[20px] font-semibold text-ink">Ask for a report</h2>
      <RunForm reviewer={reviewer} />
      {/* session 14000 (look B, the mockup "Thesis"): the machine line, folded, under the form's own fold */}
      {showcase.length ? <Machine /> : null}
    </section>
  );

  return (
    <Brand>
    <div className="border border-rule bg-white px-3 py-4 text-ink sm:px-5" data-thesis="1" data-thesis-viewer={viewer.kind}>
      {/* session 14000 (look B, the mockup "Thesis"): the title in ink at 38 px with the views at its right (Run a report,
          the Method note); the lead sentence and its minutes move into the figure at the right of the form (Lead) */}
      <header className="mb-7 flex flex-wrap items-baseline justify-between gap-x-8 gap-y-3 border-b border-rule pb-4">
        <h1 className="m-0 font-serif text-[32px] font-semibold leading-tight text-ink sm:text-[38px]">Thesis Builder</h1>
        <nav aria-label="Views" className="flex flex-wrap items-baseline gap-x-6 gap-y-1 text-[15px]">
          <span aria-current="page" className="border-b-2 border-accent pb-0.5 font-semibold text-ink">Run a report</span>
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
          <InputsAndResults inputs={ask}>
            {choice.run ? null : <Lead />}
            {choice.run ? null : <Holds />}
            <Cards selected={choice.run} list={showcase} />
            {/* session 14000 (look B, the mockup "Thesis"): the two closing folds under the reports */}
            <Closing />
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
