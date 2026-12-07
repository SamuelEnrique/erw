import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { cookies } from "next/headers";
import { notFound } from "next/navigation";
import { DraftReview } from "@/components/analysis/DraftReview";
import { FindingCard } from "@/components/analysis/FindingCard";
import { Section } from "@/components/Section";
import { VERDICTS, VERDICT_DOC } from "@/lib/findingverdicts";
import { COOKIE } from "@/lib/release";
import { listAllDrafts, needsPublisher, STATE_WORDS, type Draft } from "@/lib/scanner";
import { AuditBrowser } from "@/components/analysis/AuditBrowser";
import { AuditPanel, SheetHead } from "@/components/analysis/AuditPanel";
import { Tip } from "@/components/tool/ToolPage";
import { AUDIT, SHEET, auditOf, blockedReason } from "@/lib/findingaudit";
import type { BrowseItem } from "@/lib/findingauditwords";
import { internalOk } from "@/lib/thesis/server";
import { ReviewLine } from "@/components/analysis/ReviewLine";
import { REVIEW, reviewOf } from "@/lib/findingreview";

// Session 181: the scanner's review list (docs/methods/automated_analysis_scanner.md). Internal: no nav link, not
// indexed, never cached, and behind the internal view as /internal/usage is, with one difference: this page takes no
// token in its address. It answers 404 unless the browser holds the internal cookie (set by the form at
// /internal/open), and the database answers nothing unless the server's token equals the secret (scanner_drafts_list,
// migration 029). Each draft is a flag the scanner raised and the card computed for it by code: nothing here was
// written by a model, and nothing here is on /research until it is approved.
export const metadata: Metadata = { title: "Scanner drafts (internal)", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";

const day = (iso: string) => iso.slice(0, 10);

function fullCardWords(d: Draft): string {
  const f = d.card.scanner?.full_card;
  return f ? `queues the impact study on this series around ${d.flag_date} (window ${f.params.window} days, control ${String(f.params.control).replace(/_/g, " ")}), computed on the data machine`
    : "this series is not one the impact study knows, so the draft is marked and waits for a session to write the card";
}

// Session 233: what the weekly hunt prepared with a draft: its three tests, its files (the CSV, the Stata do-file, the
// Python mirror, the two LinkedIn pictures) and the caption computed from its numbers. Nothing here is posted anywhere:
// the files are downloaded by the person who rules on the draft, from /internal/findings/file (internal view only).
function HuntFiles({ id, hunt }: { id: string; hunt: NonNullable<Draft["card"]["hunt"]> }) {
  const href = (name: string, show = false) => `/internal/findings/file?id=${encodeURIComponent(id)}&name=${encodeURIComponent(name)}${show ? "&show=1" : ""}`;
  const label = (name: string) => name.endsWith(".csv") ? "data (CSV)" : name.endsWith(".do") ? "Stata do-file" : name.endsWith(".py") ? "Python mirror"
    : name.endsWith("_1200x627.png") ? "LinkedIn picture, 1200 x 627" : name.endsWith("_1080x1080.png") ? "LinkedIn picture, 1080 x 1080" : name.endsWith("_caption.txt") ? "caption (text)" : name;
  const pictures = hunt.files.filter((f) => f.endsWith(".png"));
  return (
    <div className="mt-3 border-t border-rule pt-3 text-sm" data-hunt-files={id}>
      <p className="text-xs text-muted">Pattern <span className="font-mono">{hunt.pattern}</span>, region {hunt.region_words}. Why it was drafted: {hunt.why}.</p>
      <ul className="mt-1 list-disc pl-5 text-xs" data-hunt-tests={hunt.tests.length}>
        {hunt.tests.map((t) => <li key={t.name}>{t.passed ? "Passed" : "Failed"}: {t.name}. {t.words}.</li>)}
      </ul>
      <p className="mt-2 flex flex-wrap items-center gap-3 text-xs" data-hunt-downloads={hunt.files.length}>
        <span className="text-muted">Files:</span>
        {hunt.files.map((f) => <a key={f} href={href(f)} download={f} data-hunt-file={f}>{label(f)}</a>)}
      </p>
      <div className="mt-2 flex flex-wrap gap-3">
        {pictures.map((f) => (
          // eslint-disable-next-line @next/next/no-img-element
          <img key={f} src={href(f, true)} alt={label(f)} loading="lazy" className="max-h-56 w-auto border border-rule" data-hunt-picture={f} />
        ))}
      </div>
      <p className="mt-2 text-xs text-muted">Caption draft, computed from the numbers; nothing is posted by this page:</p>
      {/* session 9601 (chain 620): a caption's long word (an address, a table's name) broke nowhere, and at 390 px the
          page was 470 px wide; the box now breaks a word that does not fit */}
      <pre className="mt-1 whitespace-pre-wrap border border-rule bg-panel p-2 text-xs [overflow-wrap:anywhere]" data-hunt-caption={id}>{hunt.caption}</pre>
    </div>
  );
}

// Session 267: the verdict of 13 October 2026 beside each draft, as the verification wrote it (site/lib/findingverdicts.ts).
// Words only: it rules on nothing, and a draft raised after that evening reads "no verdict".
function VerdictLine({ id }: { id: string }) {
  const v = VERDICTS[id];
  // session 304: each verdict is dated; a draft of 14 October's twelve reads "dismissed" (the four to drop) or "no verdict yet" (Samuel approves at this page)
  if (!v) return <p className="mb-2 text-xs text-muted" data-draft-verdict="none">No verdict yet (raised after the verifications of 13 and 14 October 2026).</p>;
  const day = v.day === "2026-10-14" ? "14 October 2026" : "13 October 2026";
  if (v.day === "2026-10-14" && v.verdict !== "drop") return (
    <p className="mb-2 text-xs" data-draft-verdict="pending" data-draft-verdict-day={v.day}>
      <span className="text-muted">Verdict of {day} (session {v.by}; block {v.block} of <span className="font-mono">{VERDICT_DOC}</span>): <strong>no verdict yet</strong>. The verification read it as {v.verdict}; it waits for your approval here. {v.reason}</span>
    </p>
  );
  return (
    <p className="mb-2 text-xs" data-draft-verdict={v.day === "2026-10-14" ? "dismissed" : v.verdict} data-draft-verdict-day={v.day}>
      <span className="text-muted">Verdict of {day} (session {v.by}{v.by === "251" ? ", by session 252's rule" : ""}; block {v.block} of <span className="font-mono">{VERDICT_DOC}</span>):
      <strong>{v.day === "2026-10-14" ? "dismissed" : v.verdict}</strong>. {v.reason}</span>
    </p>
  );
}

// Session 316 (the Research pack's ruling 4b): a record of EIA's newest month shows EIA's own figure beside ours, read by
// the data machine (publisher_figure.py) with the address and the time; until it is read the draft cannot be approved.
function PublisherLine({ d }: { d: Draft }) {
  if (!needsPublisher(d)) return null;
  const p = d.card.publisher;
  if (!p) return <p className="mb-2 text-xs text-muted" data-publisher="missing">EIA&apos;s own figure for this month is not read yet: approval waits for it (the data machine runs publisher_figure.py).</p>;
  return (
    <p className="mb-2 text-xs" data-publisher={p.same ? "same" : "differs"} data-publisher-value={p.value}>
      <span className="text-muted">{p.source}&apos;s own figure for {p.period}: </span><strong className="font-mono">{p.value.toLocaleString("en-US", { maximumFractionDigits: 4 })} {p.unit}</strong>
      <span className="text-muted"> ({p.eia_value.toLocaleString("en-US", { maximumFractionDigits: 4 })} {p.eia_unit} as EIA writes it); ours {p.ours === null ? "none" : p.ours.toLocaleString("en-US", { maximumFractionDigits: 4 })}: <strong>{p.same ? "the same" : "differs"}</strong>. Read {p.read_at.replace("T", " ").replace("Z", " UTC")} from <a href={p.url} className="underline">{p.url.replace(/^https:\/\//, "").slice(0, 60)}...</a></span>
    </p>
  );
}

function DraftBlock({ d }: { d: Draft }) {
  // chain 507: the findings audit of 19 November 2026 beside the draft (its verdict, four checks, already known, second
  // route, tables and files), the sheet's head on the forty, and Approve stopped where the audit says why
  const audit = auditOf(d.id);
  return (
    <div className="border border-rule p-3" data-draft-id={d.id} data-draft-rule={d.rule} data-draft-strength={d.strength} data-draft-verdict-of={VERDICTS[d.id]?.verdict ?? "none"}>
      {audit?.sheet ? <SheetHead id={d.id} row={audit} /> : null}
      <p className="mb-2 text-xs text-muted">
        Raised {day(d.raised_at)} by {d.rule === "hunt" ? "the weekly hunt" : "scanner"} {d.scanner_version}; rule {d.rule}; strength {d.strength.toLocaleString("en-US", { maximumFractionDigits: 2 })}; table{" "}
        <span className="font-mono">{d.table_name}</span>; flagged {d.flag_date}
      </p>
      <AuditPanel id={d.id} row={audit} />
      <ReviewLine id={d.id} row={reviewOf(d.id)} />
      <VerdictLine id={d.id} />
      <PublisherLine d={d} />
      <FindingCard card={d.card} roundup={false} />
      {d.card.hunt ? <HuntFiles id={d.id} hunt={d.card.hunt} /> : null}
      <DraftReview id={d.id} state={d.state} history={d.state_history ?? []} requestId={d.request_id} fullCard={fullCardWords(d)} blocked={blockedReason(d.id)} />
    </div>
  );
}

// chain 507: one of the sheet's forty that the review list did not return (the list stops at 500 drafts until migration
// 039 is applied): its head, its audit and the control, the state taken as a draft (all 613 drafts were on 19 November)
function SheetOnlyBlock({ id }: { id: string }) {
  const audit = auditOf(id);
  if (!audit) return null;
  return (
    <div className="border border-rule p-3" data-draft-id={id} data-draft-unlisted="1">
      <SheetHead id={id} row={audit} />
      <p className="mb-2 text-xs">
        Not among the drafts the review list returned<Tip label="why not listed" id={`unlisted-${id}`}>The database function returns the newest 500 drafts; this one is older. Migration 039 (scanner_drafts_list_from) reads every page; until it is applied the state shown is taken as a draft, and a ruling may answer &quot;no such draft&quot;.</Tip>
      </p>
      <AuditPanel id={id} row={audit} />
      <ReviewLine id={id} row={reviewOf(id)} />
      <DraftReview id={id} state="draft" history={[]} requestId={null} fullCard="this draft is not in the list the page read; ask after migration 039 is applied" blocked={blockedReason(id)} />
    </div>
  );
}

function browseItem(d: Draft): BrowseItem {
  const a = auditOf(d.id);
  const text = `${a?.sentence ?? ""} ${a?.title ?? d.card.title ?? ""} ${a?.slug ?? ""} ${d.table_name}`.toLowerCase();
  return { id: d.id, family: a?.family ?? "", verdict: a?.verdict ?? "none", known: a?.known.state ?? "none", reader: a?.sheet?.reader ?? "", rank: a?.sheet?.rank ?? 0, text, ruling: d.state };
}

export default async function FindingsReviewPage() {
  const want = process.env.INTERNAL_COSTS_TOKEN ?? "";
  if (want.length < 24 || !(await internalOk((await cookies()).get(COOKIE)?.value))) notFound();

  let drafts: Draft[];
  let capped = false;
  try {
    ({ drafts, capped } = await listAllDrafts());
  } catch (e) {
    return (
      <Brand>
      <div data-drafts="unread">
        <h1 className="mb-2 text-3xl">Scanner drafts (internal)</h1>
        <p className="text-sm">The review list could not be read: {(e as Error).message.slice(0, 160)}. Until migration 029 is applied there is no list.</p>
      </div>
      </Brand>
    );
  }
  const count = (s: Draft["state"]) => drafts.filter((d) => d.state === s).length;
  // chain 507: the drafts waiting for a ruling, in the list's order (newest and strongest first), then the sheet's drafts
  // the list did not return; the browser shows the sheet of forty first, in the sheet's order, and filters the rest.
  // The ruled drafts are listed under "Ruled" as before.
  const open = drafts.filter((d) => d.state === "draft" || d.state === "full_card_asked");
  const ruled = drafts.filter((d) => d.state === "approved" || d.state === "dismissed");
  const listed = new Set(drafts.map((d) => d.id));
  const unlisted = SHEET.filter((s) => !listed.has(s.id));
  const openItems: BrowseItem[] = [
    ...open.map(browseItem),
    ...unlisted.map(({ id, row }) => ({ id, family: row.family, verdict: row.verdict, known: row.known.state, reader: row.sheet?.reader ?? "", rank: row.sheet?.rank ?? 0,
      text: `${row.sentence} ${row.title} ${row.slug}`.toLowerCase(), ruling: "draft" })),
  ];
  const auditedNotListed = Object.keys(AUDIT.drafts).filter((id) => !listed.has(id)).length;
  return (
    <Brand>
    <div data-drafts={drafts.length}>
      <h1 className="mb-1 text-3xl">Scanner drafts (internal)</h1>
      <p className="mb-5 max-w-3xl text-sm text-muted">
        What the daily scanner flagged, newest and strongest first. Each draft is a chart, callouts and a method footnote computed by code from the
        flag: no paragraph, no model. Approve puts the card on /research, marked as the scanner&apos;s; Dismiss keeps it off for good; Ask for a
        full card queues an analysis or marks the draft for a session. Every ruling is kept with its time.
      </p>
      <div className="mb-8 grid grid-cols-2 gap-px border border-rule bg-rule sm:grid-cols-4">
        {(["draft", "full_card_asked", "approved", "dismissed"] as const).map((s) => (
          <div key={s} className="bg-panel p-3"><div className="text-xs text-muted">{STATE_WORDS[s]}</div><div className="text-2xl tabular-nums" data-n={s}>{count(s)}</div></div>
        ))}
      </div>
      <p className="mb-4 text-sm" data-audit-source="1">
        The findings audit of 19 November 2026 beside every draft of the findings hunt
        <Tip label="the audit" id="audit-source">Chain 506 checked each of the {Object.keys(AUDIT.drafts).length} drafts of docs/findings four ways (the sentence, the figure reproduced, the Stata file read, the chart), asked whether a publisher already printed it, and ranked forty for a Stata run. The audit: {AUDIT.audit}. The sheet: {AUDIT.sheet_doc}. Approve is stopped on a draft the audit did not reproduce, withdrew, or found on a table that is not public.</Tip>
        {capped ? (
          <span data-audit-capped={auditedNotListed}>; the review list stopped at 500 drafts, and {auditedNotListed} audited drafts are not in it
            <Tip label="the 500 limit" id="audit-capped">The database function returns the newest 500. Migration 039 (scanner_drafts_list_from) reads every page; until it is applied the sheet&apos;s drafts beyond the 500 are drawn from the audit with the state taken as a draft, and the others are not shown.</Tip></span>
        ) : null}
      </p>
      {/* chain 805 (session 14505): the hunt's drafts read again with the checks of the audit of 26 November 2026 */}
      <p className="mb-4 text-sm" data-review-source={REVIEW.counts.drafts}>
        Each draft of the findings hunt read again on {REVIEW.made}: {REVIEW.counts.forty_no_flag} of the sheet&apos;s forty and {REVIEW.counts.rest_no_flag} of the other drafts carry no flag
        <Tip label="the checks" id="review-source">The audit of 26 November 2026 ({REVIEW.audit}) found what the hunt&apos;s five tests let through: a step read as a change between two years, fewer than eight years, a mean of clock hours, hours chosen by net load, a held grid. {REVIEW.made_by} runs those as checks over each draft&apos;s own yearly file, with four more of the same kind. A flag names what to look at before the sentence is used; it does not say the figure is wrong. The {REVIEW.counts.listed} drafts outside the forty with no flag, at most two regions a candidate, are listed in the hunt&apos;s own order in {REVIEW.doc}.</Tip>
      </p>
      <Section title="Waiting for a ruling" aside={`${openItems.length}`}>
        {openItems.length === 0 ? <p className="text-sm text-muted" data-open-drafts="0">No draft waits.</p> : (
          <div data-open-drafts={openItems.length}>
            <AuditBrowser items={openItems} readers={AUDIT.readers}>
              {[...open.map((d) => <DraftBlock key={d.id} d={d} />), ...unlisted.map(({ id }) => <SheetOnlyBlock key={id} id={id} />)]}
            </AuditBrowser>
          </div>
        )}
      </Section>
      <Section title="Ruled" aside={`${ruled.length}`}>
        {ruled.length === 0 ? <p className="text-sm text-muted" data-ruled-drafts="0">Nothing has been ruled on yet.</p> : (
          <div className="flex flex-col gap-8" data-ruled-drafts={ruled.length}>{ruled.map((d) => <DraftBlock key={d.id} d={d} />)}</div>
        )}
      </Section>
    </div>
    </Brand>
  );
}
