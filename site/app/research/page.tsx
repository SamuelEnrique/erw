import type { Metadata } from "next";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { Brand } from "@/components/Brand";
import { Fold, ToolHeader, ToolPage, ToolSection } from "@/components/tool/ToolPage";
import { FindingCard, heldMultiples } from "@/components/analysis/FindingCard";   // session 7605: heldMultiples, a held grid's panels out
import { CardChart } from "@/components/analysis/CardChart";
import { RequestForm } from "@/components/analysis/RequestForm";
import { AskForm } from "@/components/analysis/AskForm";   // session 315: the reader's own question, first
import { Num } from "@/components/Num";
import { gridOfWords } from "@/components/analysis/FindingCard";
import { catalogue as liveCatalogue } from "@/lib/data";
import { licenseByGrid, licenseByRow, licenseNeeded } from "@/lib/license";
import { ImpactForm } from "@/components/analysis/ImpactForm";
import { ScannerFound } from "@/components/analysis/ScannerFound";
import { RequestFlow } from "@/components/analysis/RequestFlow";
import { Library } from "@/components/research/Library";
import { ofTheFlow } from "@/lib/analysisflow";
import { DOCS, analysisWeeks, digestChartDays, digestDates, weeklyWeeks } from "@/lib/markdown";
import { METHOD, SUPERSEDED, loadCards, loadCatalogue } from "@/lib/findings";
import { GRIDS, NO_GRID, OTHER_TOPIC, TOPIC_RULES, filesHeld, gridsOf, newestChartWeek, roundupChart, topicsOf } from "@/lib/research";
import { ChartOfWeekView } from "./view";
import { figureText, figureWords } from "@/lib/researchrules";   // session 5501: the record's figures written as the chart-maker rounds them; session 7605: their keys in plain words
import { analysisForReader, cardShown, digestShown, tableShown } from "@/lib/researchhide";   // chain 805 (R1): no battery card, table or chart for a reviewer
import { internalView } from "@/lib/researchviewer";
import { Daily } from "@/components/research/Daily";              // session 12600 (chain 810): one finding a day, in the motion layout
import { InternalOnly } from "@/components/research/InternalOnly";
import { Fold as LookFold } from "@/components/look";   // session 14000 (look B, the mockup "Research"): the lead into "Method"
import { FindPanel, ResearchPanels, ResearchTabs } from "@/components/research/Views";   // session 14000 (look B, the mockup "Research"): Today and Library
import { gridLabel } from "@/lib/researchrules";
import { approvedFindings } from "@/lib/daily";
import { BATTERY, todayPacific } from "@/lib/dailyrules";
import { WATCH_WORDS, chartFrom } from "@/lib/chartfrom";
// the motion frame's and the daily finding's styles: imported by the page, so the components draw in Node without them
import "@/components/research/motion/motion.css";
import "@/components/research/daily.css";

// Session 5503 (chain 269): what makes each chart, and when, in the words of the method note's "Final form"
// Session 7629 (ranked list, entry 48, decided by chain 795 on 29 November 2026): a stored chart's correction, by its date, drawn under its record. The
// 12 November record named July 2024 as the record until then, where July 2026 broke it first (eia_state_generation_monthly,
// the data machine's copy: 1,034,451 MWh; docs/reviews/ruling-impact-research-2026-11-17.md, line 2).
const CORRECTIONS: Record<string, string> = {
  "2026-11-12": "Corrected 29 November 2026 (EIA, the table eia_state_generation_monthly, as read on 17 November 2026): the record until now was 1,034,451 MWh, in July 2026, not July 2024's 765,381 MWh, so August 2026 was above it by 26,053 MWh (2.5 percent), not by 295,122. It is still the highest monthly value held since January 2001.",
};
const TODAY_NOTE = "Chosen and drawn by code with each Digest: the scanner's strongest new flag of the day, or else the watch list's largest change. No person chooses it. A day with no Digest, or nothing new, has none, so the newest is shown with its date.";
const WEEK_NOTE = "Chosen and drawn by code every Sunday at 23:00 UTC, by the rule in the method note: the week's most notable real change among the measures. No person chooses it.";

export const revalidate = 3600;
export const metadata: Metadata = { title: "Research" };

// Session 23: Automated Analysis (platform tool 26). warehouse/analysis/run.py runs every template weekly and picks
// the chart of the week by rule. Session 170: the page is rebuilt around finding cards (warehouse/analysis/findings/):
// each a question put to the warehouse, answered with one comparing chart, before-and-after callouts, a why paragraph
// and a method footnote, with its data, Python and Stata do-file to download. A person picks a finding and its inputs;
// the request waits in a queue and runs on the data machine. The chart of the week the code disowned (W40, a count of
// what the ERW had read) is no longer drawn here; each week's chart stays on its own page in the archive below.
// Session 181: two additions, the page's layout otherwise as it was. "Found by the scanner": the drafts a person
// approved at /internal/findings (public.scanner_drafts), read by the browser from /internal/findings/approved, which
// answers only the internal view; nothing appears before approval and a dismissed draft never does. "Impact of an
// event on a series": the impact study's own inputs (ImpactForm), a request like the others.
// The request flow (10 October 2026, the session after the scanner's): "Ask for a finding", the impact study's section
// and the template gallery are one flow in two steps (components/analysis/RequestFlow.tsx): what to analyze (the
// findings, the impact study and the ten weekly templates as analyses), then how to show it (a picker of chart forms,
// each drawn as an example, the analysis's own form preselected). The gallery's component is retired
// (app/_retired/analysis-gallery/); its nine public templates, every input they offered and the weekly files they
// read are in the flow, and the internal tenth is listed there. The two single-grid cards that the five-grid cards
// supersede (SUPERSEDED) leave the list of findings: each is linked under its five-grid card, stays at its own
// address, and is a choice of "Version" in the flow. The list of requests stands under the flow.
//
// Session 238 (the owner's task of 12 October 2026): the page is Research, at /research; /analysis and every address
// under it redirect here (next.config.ts). Its order, his: the request form; today's chart (the Digest's daily chart,
// the newest held: docs/digest/charts/, session 232); this week's chart (the newest Roundup's: a finding's card when one
// was chosen for that Roundup, else the rule's pick); the findings library, one card a screen with a card index and a
// filter by grid and by topic (components/research/Library.tsx; how a card's grids and topics are read from its own
// data: lib/research.ts); the archive of every daily and weekly chart, last. Nothing the page showed is dropped: the
// week's results by the rule are folded under this week's chart, the scanner's group closes the library. The request
// flow sends and stores what it did. The page takes the brand (components/Brand.tsx, app/tokens.css): its sections are
// the shared tool components, its own markup carries class names the brand's file styles, and the charts are drawn in
// the tokens (data-chart-tokens, components/echarts.ts).
//
// Session 12600 (chain 810, the owner's words of 29 November and 4 December 2026: one thing that lets a reader find an
// insight on everything in the ERW; for the review committee, one finding a day in the motion layout of his posts).
// The page's order is now: today's finding, full width, in the motion layout, playing by itself
// (components/research/Daily.tsx, components/research/motion/); the days before it, one card a day, newest first;
// the findings library, by grid and topic. A finding reaches a reader only once the owner has approved it: the page is
// given the approved ones (lib/daily.ts) and the ones that wait are shown to the internal view alone, marked
// "awaiting approval". Nothing the page had is dropped: the request form, the requests, the Digest's chart of the day,
// the week's chart by the rule, the scanner's group and the chart archive are all below, in the internal view only
// (components/research/InternalOnly.tsx), in the order they had. No finding about a battery or storage is shown to a
// reviewer, in the daily findings or in the library (the owner's ruling of 4 December 2026).
const day =(d: string) => new Date(`${d}T00:00:00Z`).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });

export default async function ResearchPage() {
  // Chain 805 (session 12410, window 3's hostile read, row R1; Samuel's ruling of 4 December 2026 and his order "no
  // battery card, table or menu item on /research for a reviewer, filtered on the server"): only the internal view reads
  // the battery cards, tables, templates and charts. For any other reader (a reviewer let in by the reviewer link) they
  // are left out here, before anything is drawn, so no title of theirs reaches the HTML or the browser's data
  // (lib/researchhide.ts, the test lib/reviewer.ts NEVER). The parts drawn for the internal view only (InternalOnly
  // below) are not rendered at all for another reader: InternalOnly hides them in the browser, but its children would
  // still travel in the page's data. Not for everyone: the internal view asks for findings through the request flow,
  // battery ones among them, and the page drops nothing it showed the internal view. Reading the cookie renders the
  // page on each request (lib/researchviewer.ts).
  const inside = await internalView();
  // Chain 810 (session 13503, Samuel's word of 5 December 2026): no finding is shown before he approves one, and a
  // reviewer never reads the empty frame's sentence (hostile read R3). With no approved finding of today or a day before it, a
  // reader who is not the internal view is sent no daily part at all: the page opens on the findings library, the page
  // index and the lead name only the library. The internal view keeps the daily part, with the findings that wait.
  const daily = inside || approvedFindings().some((f) => f.date <= todayPacific());
  // session 315: the public tables of the live set, for the reader's form (optional there: a failed read leaves the
  // list empty and the form says so; the page is not held back for it)
  let tables: string[] = [];
  // chain 305 (session 7605, read as its reader): a table held whole (license needed, not by grid or by row:
  // energy_deals, datacenter_facilities, news_index among them) is not offered, so the list is what its legend says,
  // public tables; one held by grid or by row keeps its public rows and stays
  try { tables = (await liveCatalogue()).map((r) => r.table_name).filter((t) => !(licenseNeeded(t) && !licenseByGrid(t) && !licenseByRow(t))).sort(); } catch { tables = []; }
  if (!inside) tables = tables.filter(tableShown);                              // chain 805 (R1): battery_stack_monthly, caiso_battery_storage and the like
  const a = inside ? DOCS.analysis : analysisForReader(DOCS.analysis);          // chain 805 (R1, L1): no battery template or week, no week's note
  const weeks = analysisWeeks().filter((w) => w in a.weeks);
  const all = loadCards().filter((c) => inside || cardShown(c));                 // chain 805 (R1): no battery card, current or superseded
  const cards = all.filter((c) => !(c.id in SUPERSEDED));                       // the current cards; a superseded one is linked under its successor
  const earlier = (id: string) => all.filter((c) => SUPERSEDED[c.id] === id);
  const catalogue = loadCatalogue().filter((e) => inside || cardShown(e));       // chain 805 (R1): the request flow offers no battery finding
  const impact = catalogue.find((c) => c.id === "impact_study");
  const defaults = Object.fromEntries(all.filter((c) => c.card_id === c.id && catalogue.some((e) => e.id === c.id)).map((c) => [c.id, c]));

  // today's chart: the newest day's record and picture the Digest's chart-maker left
  const charts = DOCS.digest_charts ?? {};
  const days = digestChartDays().filter((d) => inside || digestShown(charts[d]));  // chain 805 (R1): no battery chart of the Digest
  const today = days.length ? charts[days[0]] : null;
  const digests = new Set(digestDates());

  // this week's chart: the newest Roundup's
  const week = newestChartWeek();
  const carried = week ? roundupChart(week) : null;
  // chain 805 (R1): for a reader who is not the internal view, a battery card the Roundup chose and a battery chart of
  // the rule are not drawn (`a` holds no battery week for them); the section then says only that this week's chart is
  // drawn in the internal view, and the week's results by the rule keep their other rows. (The section is in the
  // internal view's part of the page, which such a reader is not sent at all: this holds if it ever leaves that part.)
  const wk = carried?.card && !inside && !cardShown(carried.card) ? null : carried;
  const ruleChart = week ? a.weeks[week] : undefined;
  const withheld = Boolean(week) && !inside && (wk !== carried || (!carried?.card && !ruleChart && week! in DOCS.analysis.weeks));
  const res = week ? a.results[week] : undefined;
  const roundups = new Set(weeklyWeeks());

  // the library: each card with the grids and topics its own data names
  const items = cards.map((c) => ({
    id: c.card_id, title: c.title, grids: gridsOf(c), topics: topicsOf(c),
    // session 12600: a card about a battery or storage is drawn in the internal view only (the owner's ruling of 4 December 2026)
    internal: BATTERY.test(`${c.card_id} ${c.title} ${topicsOf(c).join(" ")}`),
    node: (
      <>
        {/* session 13506 (first-visit FR5): the grid and topic line over each card is cut; the two filter rows say it */}
        <FindingCard card={c} held={filesHeld(c)} fold />
        {/* session 13506 (first-visit FR2): the earlier card's line, a builder's note, for the internal view alone */}
        {inside ? earlier(c.id).map((old) => (
          <p key={old.card_id} className="mt-1 text-xs text-muted" data-superseded={old.card_id}>
            The earlier single-grid card, kept at its own address: <Link href={`/research/card/${old.card_id}`}>{old.title}</Link>.
          </p>
        )) : null}
      </>
    ),
  }));
  const gridChoices = [...GRIDS, NO_GRID].filter((g) => items.some((i) => i.grids.includes(g.id))).map(({ id, label }) => ({ id, label }));
  const topicChoices = [...TOPIC_RULES, OTHER_TOPIC].filter((t) => items.some((i) => i.topics.includes(t.id))).map(({ id, label }) => ({ id, label }));

  // session 14000 (look B, the mockup "Research"): with the daily part, the lead's words fold into "Method" under the
  // library (drawn below it, so the library itself stays the same for every reader)
  const methodFold = daily ? (
    <div className="mb-10" data-research-method="1">
      <LookFold label="Method">
        <p className="m-0 max-w-[68ch] text-sm">
          One finding a day from US energy data, with its chart and its source. Below it, the findings library, by grid and
          topic. <Link href={METHOD}>Method note</Link>.
        </p>
      </LookFold>
    </div>
  ) : null;

  // session 14000 (look B, the mockup "Research", its "Find a finding" and "From the library"): beside today's finding,
  // the library's own topics and grids as two choices that open the Library filtered; under it, the library's cards as
  // one compact table, each title a link to its card in the Library. No figure is in the table: a card's figures stay
  // on its card, with its source line. A card the library draws in the internal view only is not listed for another
  // reader, and no held grid is named to one (the library's filter rows keep their own choices, as before).
  const HELD = new Set(["pjm", "miso", "nyiso", "isone"]);
  const listed = items.filter((i) => inside || !i.internal);
  const findTopics = topicChoices.filter((t) => listed.some((i) => i.topics.includes(t.id)) && (inside || t.id !== "batteries"));
  const findGrids = gridChoices.filter((g) => listed.some((i) => i.grids.includes(g.id)) && (inside || !HELD.has(g.id)));
  const subtitleOf = Object.fromEntries(cards.map((c) => [c.card_id, c.subtitle]));
  const fromLibrary = listed.length ? (
    <section className="mb-10 research-from" aria-labelledby="from-library" data-research-from={listed.length}>
      <h2 id="from-library" className="mb-3 border-b border-rule pb-1 font-serif text-xl text-accent">From the library</h2>
      <div className="overflow-x-auto">
        <table className="research-from-table">
          <thead>
            <tr><th scope="col">Finding</th><th scope="col">What it found</th><th scope="col">Grids</th></tr>
          </thead>
          <tbody>
            {listed.map((i) => (
              <tr key={i.id}>
                <th scope="row"><a href={`#card-${i.id}`} data-research-from-card={i.id}>{i.title}</a></th>
                <td>{subtitleOf[i.id]}</td>
                <td>{i.grids.filter((g) => inside || !HELD.has(g)).map(gridLabel).join(", ")}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <p className="mt-2 text-xs text-muted">Each opens in the Library with its chart, its data and its method.</p>
    </section>
  ) : null;

  return (
    <Brand>
      <ToolPage>
        <div data-chart-tokens="1" data-research="1">
          {/* session 14000 (look B, the mockup "Research"): with a finding of the day, the page opens on it under the title;
              the lead's words, not in the mockup, fold into "Method" under the library (below), word for word */}
          <ToolHeader title="Research"
            lead={daily ? undefined : <>
              The findings library: questions put to the warehouse, each answered with one chart, its figures, its tables and
              its data, filed by grid and topic. <Link href={METHOD}>Method note</Link>.
            </>}
            under={daily ? <ResearchTabs /> : undefined} />
          {/* session 13506 (first-visit FR14): the index is drawn only with "The days before it" in it; with two links or
              one it repeats the headings in sight under it */}
          {approvedFindings().filter((f) => f.date <= todayPacific()).length > 1 ? (
          <nav className="page-index" aria-label="On this page">
            {daily ? <a className="inline-block py-1" href="#finding">Today&apos;s finding</a> : null}
            {/* session 12602: the section is drawn only with a day before today's approved, so no link leads nowhere */}
            {approvedFindings().filter((f) => f.date <= todayPacific()).length > 1 ? <a className="inline-block py-1" href="#before">The days before it</a> : null}
            <a className="inline-block py-1" href="#library">Findings library</a>
          </nav>
          ) : null}

          {/* session 14000 (look B, the mockup "Research"): two views, Today and Library, chosen by the tabs beside the
              title (components/research/Views.tsx); both are sent whole, so nothing in either is lost. Without the daily
              part there is no Today: the page is the library, as before */}
          <ResearchPanels today={daily ? (
            <div className="research-today">
              <FindPanel topics={findTopics} grids={findGrids} />
              <div className="research-today-main">
          {/* session 12600 (chain 810): today's finding and the days before it; the approved findings only */}
          {/* session 13503: drawn for a reader only once an approved finding of today or before exists; else the library first */}
          {daily ? <Daily approved={approvedFindings()} built={todayPacific()} /> : null}
          {fromLibrary}
          {/* session 14000 (look B, the mockup "Research", its fold "Method"): the lead that stood under the title */}
          {methodFold}
              </div>
            </div>
          ) : null} library={
          <ToolSection title="Findings library" id="library">
            {cards.length === 0 ? (
              <p className="text-sm text-muted" data-finding-cards="0">No card yet: no finding has run (data/findings/ is empty).</p>
            ) : (
              <Library items={items} grids={gridChoices} topics={topicChoices} />
            )}
          </ToolSection>} />

          {/* session 12600: what the page had before, each part as it was and in the order it had, for the internal view */}
          {/* chain 805 (R1): rendered for the internal view alone, so a reviewer's page and its data carry none of it */}
          {inside ? (<InternalOnly>
          <nav className="page-index" aria-label="In the internal view only">
            <a className="inline-block py-0.5" href="#ask">Ask for an analysis</a>
            <a className="inline-block py-0.5" href="#today">Today&apos;s chart</a>
            <a className="inline-block py-0.5" href="#week">This week&apos;s chart</a>
            <a className="inline-block py-0.5" href="#scanner">Found by the scanner</a>
            <a className="inline-block py-0.5" href="#archive">Chart archive</a>
          </nav>
          <p className="sub-note text-xs text-muted" data-library-rule="1">
            How the library files a card: one card a screen. A card&apos;s grids are the grid names its own tables, inputs and chart carry (a grid the card lists as not held is
            left out); its topics are the kinds of table it read. Neither is a judgment of the finding. A filtered view keeps its address.
          </p>

          <ToolSection title="Ask for an analysis" id="ask" note="Your own question first: it is read and answered by a person, by email. Or choose a finding and its inputs: that request waits in a queue and runs on the data machine.">
            <AskForm tables={tables} />
            {tables.length === 0 ? <p className="mt-1 text-xs text-muted" data-ask-tables-none="1">The list of tables could not be read when this page was built; name them in the question.</p> : null}
            <h3 className="sub-title" id="choose">Or choose a finding and its inputs</h3>
            <RequestFlow catalogue={catalogue} templates={ofTheFlow(a.templates)} gallery={ofTheFlow(a.gallery.templates)} computedAt={a.gallery.computed_at} cards={defaults}
              impactForm={impact ? <ImpactForm entry={impact} /> : null} />
          </ToolSection>
          <ToolSection title="Requests" id="requests">
            <RequestForm catalogue={catalogue} listOnly />
          </ToolSection>

          {/* session 5503 (chain 269): the final form on its default (chain 243's ruling 5), said where it runs: each chart's
              maker and clock, as docs/methods/automated_analysis.md "Final form" lists them; no person chooses either */}
          <ToolSection title="Today's chart" id="today" note={TODAY_NOTE}>
            {today ? (
              <figure className="lead-chart" data-today-chart={today.date}>
                {/* eslint-disable-next-line @next/next/no-img-element */}
                <img src={`/digest-charts/${today.image}`} alt={`${today.title}. ${today.fact}`} width={today.width ?? 1600} height={today.height ?? 900} loading="lazy" />
                <figcaption>
                  <p className="lead-date">{day(today.date)}</p>
                  <h3>{today.title}</h3>
                  <p className="lead-fact" data-today-fact="1">{today.fact}</p>
                  {/* session 7629: a correction line under a stored record, the record left as it was stored */}
                  {CORRECTIONS[today.date] ? <p className="text-sm" data-today-correction={today.date}>{CORRECTIONS[today.date]}</p> : null}
                  {Object.keys(today.numbers ?? {}).length ? (
                    <p className="lead-numbers text-xs text-muted" data-today-numbers={Object.keys(today.numbers).length}>
                      The record&apos;s figures: {Object.entries(today.numbers).map(([k, v], i) => (
                        <span key={k}>{i ? "; " : ""}{figureWords(k)} <Num check={`digest_chart|${today.date}|${today.table}|${k}`} raw={String(v)}><span className="font-mono">{figureText(v)}</span></Num></span>
                      ))}.
                    </p>
                  ) : null}
                  <p className="lead-source text-xs text-muted" data-today-source="1">
                    Source: {today.source ? <>{today.source}, </> : null}ERW table <code className="font-mono">{today.table}</code>. The Digest&apos;s chart of the day, drawn by
                    code{/* chain 1010, TEA-25: a watch-list day holds no flag and no rule, and says so */}
                    {chartFrom(today) === "watch" ? <>: {WATCH_WORDS}</> : <> from the scanner&apos;s strongest flag of the day ({today.rule ? `rule: ${today.rule}` : "rule not recorded"})</>}; <Link href="/data/methods/automated_analysis_scanner">method</Link>.
                    {today.proof ? " This picture is a proof: it was drawn to show the form, and no Digest has carried it yet." : null}
                    {digests.has(today.date) ? <> <Link href={`/digest/${today.date}`}>The Digest of {day(today.date)}</Link>.</> : null}
                  </p>
                </figcaption>
              </figure>
            ) : (
              <p className="text-sm text-muted" data-today-chart="none">No daily chart is held yet (docs/digest/charts/ is empty).</p>
            )}
          </ToolSection>

          <ToolSection title={week ? `This week's chart, ${week}` : "This week's chart"} id="week" note={WEEK_NOTE}>
            {wk?.card ? (
              <figure className="lead-chart" data-week-chart={wk.week} data-week-card={wk.card.card_id}>
                <div>
                  <CardChart spec={heldMultiples(wk.card.chart)} label={wk.card.title} height={360} />
                </div>
                <figcaption>
                  <p className="lead-date">Chosen for the Roundup of {wk.week}</p>
                  <h3>{wk.card.title}</h3>
                  <p className="lead-fact">{wk.card.subtitle}</p>
                  <ul className="lead-numbers">
                    {wk.card.callouts.map((c, i) => (
                      <li key={i}>{c.label}: <Num check={`finding|${wk.card!.card_id}|callout|${i}|before|${gridOfWords(`${c.before.period} ${c.label}`)}`} raw={c.before.text}><span className="font-mono">{c.before.text}</span></Num> ({c.before.period}), <Num check={`finding|${wk.card!.card_id}|callout|${i}|after|${gridOfWords(`${c.after.period} ${c.label}`)}`} raw={c.after.text}><span className="font-mono">{c.after.text}</span></Num> ({c.after.period}){c.unit ? ` ${c.unit}` : ""}</li>
                    ))}
                  </ul>
                  <p className="lead-source text-xs text-muted">
                    {wk.card.source_line} <Link href={`/research/card/${wk.card.card_id}`}>The card, with its data and the files it has</Link>.
                    {roundups.has(wk.week) ? <> <Link href={`/roundup/${wk.week}`}>The Roundup of {wk.week}</Link>.</> : null}
                    {ruleChart ? <> <Link href={`/research/${wk.week}`}>The rule&apos;s own pick of the week</Link>.</> : null}
                  </p>
                </figcaption>
              </figure>
            ) : ruleChart ? (
              <div data-week-chart={week} data-week-card="rule">
                <ChartOfWeekView c={ruleChart} />
              </div>
            ) : (
              <p className="text-sm text-muted" data-week-chart="none">
                {withheld ? "This week's chart is drawn in the internal view only." : wk?.chosen ? "The Roundup of this week chose a finding whose card is not held here." : "No chart of the week is held yet (docs/analysis/ is empty)."}
              </p>
            )}
            {res ? (
              <Fold title={`This week's results by the rule, ${week}`}>
                <div className="overflow-x-auto">
                  <table className="w-full text-sm">
                    <thead>
                      <tr className="border-b border-rule text-left text-xs text-muted">
                        <th scope="col" className="py-1 pr-3">Template</th>
                        <th scope="col" className="py-1 pr-3">Headline</th>
                        <th scope="col" className="py-1 pr-3">Period</th>
                        <th scope="col" className="py-1 pr-3 text-right">Value</th>
                        <th scope="col" className="py-1 pr-3 text-right">Earlier values</th>
                        <th scope="col" className="py-1 pr-3 text-right">Robust z</th>
                        <th scope="col" className="py-1 text-right">Percentile</th>
                      </tr>
                    </thead>
                    <tbody>
                      {res.results.map((r) => (
                        <tr key={r.template} className="border-b border-rule align-top">
                          <th scope="row" className="py-1 pr-3 text-left font-normal">
                            {r.title}
                            {r.template === res.picked ? <strong> (picked)</strong> : null}
                          </th>
                          <td className="py-1 pr-3">{r.headline.label}</td>
                          <td className="py-1 pr-3 font-mono text-xs">{r.headline.period}</td>
                          <td className="py-1 pr-3 text-right">
                            {r.headline.value.toLocaleString("en-US")} {r.headline.unit}
                          </td>
                          <td className="py-1 pr-3 text-right">{r.history_n}</td>
                          <td className="py-1 pr-3 text-right">{r.notability_z ?? "not scored"}</td>
                          <td className="py-1 text-right">{r.percentile ?? ""}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
                <p className="mt-2 text-xs text-muted">
                  The rule: only a measurement of the energy system competes (a count of what the ERW itself has collected is shown and never chosen);
                  the statistic is the headline&apos;s change from the period it is compared with, ranked among the same measure&apos;s own earlier changes
                  (the last 104 weekly or 36 monthly; at least 8), its score the share of them that were smaller; the period must be new and have ended
                  within 100 days; the highest score wins, a tie going to the higher robust z. Internal templates (chokepoint transits) run on the
                  warehouse&apos;s machines only.{" "}
                  {res.skipped.length ? `Skipped this week: ${res.skipped.map((s) => `${s.template} (${s.reason})`).join("; ")}.` : null}
                </p>
              </Fold>
            ) : null}
          </ToolSection>

          <section id="scanner" className="mb-10">
            <h3 className="sub-title">Found by the scanner</h3>
            <ScannerFound />
          </section>

          <ToolSection title="Chart archive" id="archive" note="Every daily chart and every weekly chart held, newest first. A daily chart opens its picture; a week opens its page.">
            <h3 className="sub-title">Daily charts, {days.length}</h3>
            {days.length === 0 ? (
              <p className="text-sm text-muted" data-archive-daily="0">No daily chart is held yet (docs/digest/charts/ is empty).</p>
            ) : (
              <ul className="chart-archive" data-archive-daily={days.length}>
                {days.map((d) => (
                  <li key={d}>
                    <a href={`/digest-charts/${charts[d].image}`} data-archive-day={d}>
                      <span className="archive-date">{d}</span>
                      <span className="archive-title">{charts[d].title}{charts[d].proof ? " (proof)" : ""}</span>
                    </a>
                    <span className="archive-fact">{charts[d].fact.split(": ")[0]}</span>
                  </li>
                ))}
              </ul>
            )}
            <h3 className="sub-title">Weekly charts, {weeks.length}</h3>
            {weeks.length === 0 ? (
              <p className="text-sm text-muted" data-archive-weekly="0">No week has been analysed yet (docs/analysis/ is empty).</p>
            ) : (
              <ul className="chart-archive" data-archive-weekly={weeks.length}>
                {weeks.map((w) => {
                  const chosen = roundupChart(w);
                  return (
                    <li key={w}>
                      <Link href={`/research/${w}`}><span className="archive-date">{w}</span><span className="archive-title">{a.weeks[w].title}</span></Link>
                      {chosen.card
                        ? (inside || cardShown(chosen.card) ? <span className="archive-fact">The Roundup carried a finding: <Link href={`/research/card/${chosen.card.card_id}`}>{chosen.card.title}</Link></span> : null)
                        : <span className="archive-fact">The rule&apos;s pick of the week</span>}
                    </li>
                  );
                })}
              </ul>
            )}
          </ToolSection>
          </InternalOnly>) : null}
        </div>
      </ToolPage>
    </Brand>
  );
}
