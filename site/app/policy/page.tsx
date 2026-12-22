import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { Cite } from "@/components/Cite";
import { NoData } from "@/components/NoData";
import { Related } from "@/components/Related";
import { Section } from "@/components/Section";
import { SiteLink } from "@/components/SiteLink";
import { policyActions, policyReads, renderTime } from "@/lib/data";
import { FIRST_VIEW_METHOD, METHOD, VIEWS, chosenOf, tagOf, viewHref, viewOf, type View } from "@/lib/policyweek";
import { allTags, pausedSources, weekData } from "@/lib/policyweekdata";
import { PausedLine } from "./Paused";
import { licenseNeededTables } from "@/lib/license";
import { attempt } from "@/lib/supabase";
import { PolicyTable, type Row } from "./PolicyTable";
import { TableDownloads } from "@/components/tool/TableDownloads";
import { WeekView } from "./WeekView";
import { MonitorView } from "./MonitorView";
import { filtersOf, type MonitorFile } from "@/lib/policymonitor";
import monitorFile from "@/data/policy/monitor.json";
// chain 302 (session 7201): the states' laws on large loads (state_large_load_laws), from the large-load page file
import largeLoadFile from "@/data/siting/large_load_rules.json";
import { changesInWords, statesOf, type RulesFile as LargeLoadFile } from "@/lib/largeloadrules";
import { citeOf } from "@/lib/policyreads";
import status from "@/data/license_status.json";

// Session 469: the names of the ERW's tables the site knows (license_status.json), so that a read naming one is shown with it.
const TABLES = [...Object.keys(status.all ?? {}), ...Object.keys(status.tables ?? {})];

/** Session 7204: how many rows name each state (a row can name several: "VA, MD, DE"). */
function countByState(states: string[]): Record<string, number> {
  const out: Record<string, number> = {};
  for (const s of states) for (const st of statesOf(s)) out[st] = (out[st] ?? 0) + 1;
  return out;
}

export const revalidate = 3600;
export const metadata: Metadata = { title: "Policy" };

const dotted = "cursor-help border-b border-dotted border-muted";
const TYPE: Record<string, string> = { rule: "Final rule", proposed_rule: "Proposed rule", notice: "Notice", press_release: "News release" };

// Session 157: the page's two views, both in the address (lib/policyweek.ts), and the Method note. One tool, one page,
// one address: /policy is the page as it was (every action, scored); /policy?view=week is "What changed this week".
function Views({ view }: { view: View }) {
  return (
    <div className="mb-4 flex flex-wrap items-center justify-between gap-x-6 gap-y-2">
      <nav aria-label="Views" className="flex flex-wrap gap-1 text-xs" data-views="1">
        {VIEWS.map(([k, label]) => (
          <a key={k} href={viewHref(k)} aria-current={view === k ? "page" : undefined} data-view={k} style={{ color: view === k ? "var(--color-surface)" : "var(--color-ink)" }}
            className={`border px-2 py-1 no-underline ${view === k ? "border-accent bg-accent" : "border-rule bg-white hover:border-accent"}`}>{label}</a>
        ))}
      </nav>
      <p className="text-xs text-muted" data-method="1"><SiteLink href={METHOD.href}>Method, sources and gaps</SiteLink></p>
    </div>
  );
}

// Session 157: "What changed this week" (app/policy/WeekView.tsx). The rows are read and worded on the server
// (lib/policyweekdata.ts); the window and the filters the address names are the ones the view opens with.
async function Week({ q }: { q: Record<string, string | undefined> }) {
  const d = await weekData(renderTime());
  const chosen = chosenOf(q, { bodies: d.bodies.map((b) => b.key), topics: d.topics.map((t) => t.key), grids: d.grids.map((g) => g.key) });
  return (
    <>
      <p className="mb-2 max-w-3xl">
        The regulatory actions of the last seven and thirty days, by agency and topic: federal regulators, state commissions and grid operators.
      </p>
      {/* session 2401: the paused sources, named in place with the record's words on hover */}
      <PausedLine file={d.paused.file} names={d.paused.names} />
      <Section title="What changed this week">
        <WeekView today={d.today} rows={d.rows} bodies={d.bodies} topics={d.topics} grids={d.grids} dropped={d.dropped.length} missing={d.missing} droppedWhy={d.droppedWhy} held={d.held} chosen={chosen} />
        <Cite tables={["policy_actions", "policy_reads"]} note="Proceedings and orders of FERC and the state commissions from the site's own file, data/policy/state_rules.json" />
      </Section>
      <TableDownloads tables={["policy_actions", "policy_reads"]} />
      <Related href="/policy" />
    </>
  );
}

// Session 24: the policy and regulatory monitor (platform tool 12)
export default async function PolicyPage({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) {
  const sp = await searchParams;
  const q = Object.fromEntries(Object.entries(sp).map(([k, v]) => [k, typeof v === "string" ? v : undefined]));
  const view = viewOf(q, licenseNeededTables().includes("policy_actions"));
  if (view === "monitor") {
    // session 3060 (chain 166): the monitor, from data/policy/monitor.json alone (warehouse/policy/monitor_site.py)
    const m = monitorFile as unknown as MonitorFile;
    const ll = largeLoadFile as unknown as LargeLoadFile;
    return (
      <Brand>
      <div data-policy="monitor">
        <h1 className="mb-1 text-3xl">Policy</h1>
        <Views view={view} />
        <PausedLine file={pausedSources().file} names={pausedSources().names} />
        <Section title="The monitor">
          <MonitorView rows={m.rows} built={m.built} held={m.records} opened={filtersOf(q)} today={new Date(renderTime()).toISOString().slice(0, 10)}
            laws={{ laws: ll.laws, held: ll.held_laws, built: ll.built, retrieved: ll.retrieved, searches: ll.law_searches ?? [],
              // session 7204: the utilities' rules and their changes by state, for the laws block's link to the All grids tab
              rules: countByState([...ll.rules, ...ll.held_rules].map((r) => r.state)), changes: countByState(ll.changes.map((c) => c.state)), window: changesInWords(ll) }} />
          <Cite tables={["policy_actions", "policy_reads"]} note="One row a proceeding: the documents of policy_actions that name it, grouped by warehouse/policy/records.py; body, instrument, status, dates, next step and figure by the written rules of warehouse/policy/fields.py; the impact sentence's clause a model's, kept only when its words stand in the text" />
        </Section>
        {/* session 7019 (done-line request 9): state_large_load_laws is in the Redivis draft but out of release v1 (its license verdict is
            unsettled), so the line would promise a release file that is not there; the laws block's own CSV hands over its rows */}
        <TableDownloads tables={["policy_actions", "policy_reads"]} />
        <Related href="/policy" />
      </div>
      </Brand>
    );
  }
  if (view === "week") {
    return (
      <Brand>
      <div data-policy="week">
        <h1 className="mb-1 text-3xl">Policy</h1>
        <Views view={view} />
        <Week q={q} />
      </div>
      </Brand>
    );
  }
  const [a, r] = await Promise.all([attempt(policyActions), attempt(policyReads)]);
  const now = renderTime();
  // Session 9601 (chain 620, the browser read of 20 November 2026): when the list of actions cannot be drawn (a table
  // held for a license, or a failed read) the page was the two words "license needed" alone, with no heading and no
  // way to its other views, which do draw; the menu's "Policy" opened it. The heading and the views stay; the reason
  // stands where the list would have been. Nothing held is drawn.
  if (!a.ok) return (
    <Brand>
    <div data-policy="not-drawn">
      <h1 className="mb-1 text-3xl">Policy</h1>
      <Views view={view} />
      <div className="mb-2 max-w-3xl" data-policy-not-drawn="1">
        <p className="mb-1">The list of every action is not drawn here:</p>
        <NoData what="policy actions" reason={a.reason} />
        {/* chain 840 (window 2's row BW14): the two views that do draw, named as links where the list would have been */}
        <p className="mt-1 text-sm" data-policy-views-drawn="1">
          These two views are drawn from what may be shown: <a href={viewHref("week")} className="underline">What changed this week</a> and{" "}
          <a href={viewHref("monitor")} className="underline">The monitor</a>.
        </p>
      </div>
    </div>
    </Brand>
  );
  const reads = new Map((r.ok ? r.data : []).map((x) => [x.action_event_id, x]));
  // Session 164: the rule's tags of every action, so that a reader reaches each tagged action whatever its date.
  const tagged = allTags(a.data);
  // Session 469: each read's citation (its figures and their source, or "no figure"), worked out here from the read's own words.
  const rows: Row[] = a.data.map((x) => { const read = reads.get(x.event_id) ?? null;
    return { ...x, event_date: x.event_date.slice(0, 10), read, cite: read ? citeOf(read, TABLES) : null, tags: tagged.chips[x.event_id] ?? [] }; });
  const tag = tagOf(q, tagged.topics.map((t) => t.key));
  // session 2401: the paused sources (data/policy/paused.json): the line under the lead, and the filter's option where a paused regulator has an agency code
  const paused = pausedSources();
  const since = new Date(now - 7 * 86_400_000).toISOString().slice(0, 10);
  const week = rows.filter((x) => x.event_date >= since && Number(x.significance) >= 5).sort((p, q) => Number(q.significance) - Number(p.significance)).slice(0, 6);
  return (
    <Brand>
    <div data-policy="all">
      <h1 className="mb-1 text-3xl">Policy</h1>
      <Views view={view} />
      {/* Session 164: the method paragraph that stood here is off the face. Each of its three sentences is the hover of
          the words it explains (lib/policyweek.ts, FIRST_VIEW_METHOD) and stands in the Method note. */}
      <p className="mb-2 max-w-3xl" data-policy-lead="1">
        Energy rules, proposed rules and notices of DOE, <span className={dotted} title={FIRST_VIEW_METHOD.ferc} data-policy-hover="ferc">FERC</span>, EPA, NRC, BLM and Interior from the Federal Register, and news releases of the NRC, DOE,
        the Texas PUC and the CPUC, since 2025-10-01, each <span className={dotted} title={FIRST_VIEW_METHOD.scored} data-policy-hover="scored">scored for significance</span> and, when it scores 5 or more,{" "}
        <span className={dotted} title={FIRST_VIEW_METHOD.read} data-policy-hover="read">read for its impact</span>.
      </p>
      <PausedLine file={paused.file} names={paused.names} />
      <Section title="This week in policy">
        {week.length === 0 ? (
          <p className="text-sm text-muted">No action scored 5 or more since {since}.</p>
        ) : (
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
            {week.map((x) => (
              <a key={x.event_id} href={x.source_url} className="block border border-rule bg-panel p-3 text-sm no-underline hover:border-accent">
                <div className="text-xs text-muted">
                  {x.agency} {TYPE[x.action_type] ?? x.action_type}, {x.event_date}
                </div>
                <div className="mt-1 text-ink">{x.title.length > 160 ? x.title.slice(0, 157) + "..." : x.title}</div>
                {x.read?.plain_read ? <div className="mt-1 text-xs text-muted">{x.read.plain_read}</div> : x.why ? <div className="mt-1 text-xs text-muted">{x.why}</div> : null}
              </a>
            ))}
          </div>
        )}
      </Section>
      <Section title="Every action">
        <PolicyTable rows={rows} tags={tagged.topics.map((t) => ({ key: t.key, label: t.label, why: t.why }))} tag={tag} missing={tagged.missing} pausedAgencies={paused.agencies} />
        <Cite tables={["policy_actions", "policy_reads"]} note="Scores from warehouse/policy/score.py (the news rubric); reads from warehouse/policy/reads.py; the evidence spans are kept in the internal policy_reads_evidence" />
      </Section>
      {/* session 332: the two public tables, as CSV with a Python and a Stata reader (session 328's shared line) */}
      <TableDownloads tables={["policy_actions", "policy_reads"]} />
      <Related href="/policy" />
    </div>
    </Brand>
  );
}
