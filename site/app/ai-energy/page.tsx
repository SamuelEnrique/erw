import { SiteLink } from "@/components/SiteLink";
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { AutoSubmitSelect } from "@/components/AutoSubmit";
import { Hint } from "@/components/demand/Hint";
import { HeadlineNumber, HeadlineRow, SourceLine, ToolHeader, ToolPage, ToolSection, ToolTable } from "@/components/tool/ToolPage";
import { TableDownloads } from "@/components/tool/TableDownloads";
import { ORDERS, figure, measures, ofMeasure, ordered, publishers, readAiFile, type AiFile, type Order } from "@/lib/aienergy";
import raw from "@/data/ai_energy.json";
import { AiEnergyDecisions } from "./Decisions";
import { untilLive } from "@/lib/release";  // session 30064: the keep-away tag ends when this page opens

// Session 8012 (chain 505, part B2): "Energy per AI query, as published". Every figure a model maker, a cloud operator
// or a peer-reviewed paper printed for the energy of a query, a token, a training run or a fleet, as its publisher
// printed it: the publication's own words, its date and what the figure measures, sortable by publisher and by what is
// measured. The page reads data/ai_energy.json (warehouse/derived/ai_energy_page.py, from the table
// ai_energy_published, whose rows a session read from each publication's saved copy; method
// docs/methods/ai_energy_published.md). No figure of the ERW's own: nothing averaged or summed across publishers, no
// unit converted, no ranking of companies. In review (no line in lib/release.ts); in no menu (chain 505).
/** Session 30038 (row C990-22): a power of ten with its exponent raised; "1.0×10−4" was printed flat. The digits stay the publication's. */
const raised = (t: string) => { const m = /^(.*×10)([−-]?\d+)$/.exec(t); return m ? <>{m[1]}<sup>{m[2]}</sup></> : t; };
export const metadata: Metadata = untilLive("/ai-energy", { title: "Energy per AI query, as published", robots: { index: false, follow: false } });
export const dynamic = "force-dynamic";

const F = readAiFile(raw) as AiFile;
// Chain 1010, Part 2 (QRY-05): the one publication of the page that gives AI's share of a fleet. The share is the
// publication's, typed from its page 7 as the ERW's saved copy holds it ("one week of April in 2019, 2020, and 2021.
// Each time the ML portion was 10% to 15% of Google's total energy consumption for that week"), and drawn only while a
// row of that publication is in the page's file, whose address the link takes. No row of the file is a share.
const FLEET_SHARE = F.rows.find((r) => r.event_id.startsWith("ai_energy:patterson_2022_")) ?? null;

type Query = Record<string, string | string[] | undefined>;
const one = (q: Query, k: string) => (typeof q[k] === "string" ? (q[k] as string) : undefined);
const dateWords = (d: string) => new Date(`${d}T00:00:00Z`).toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric", timeZone: "UTC" });

export default async function AiEnergyPage({ searchParams }: { searchParams: Promise<Query> }) {
  const q = await searchParams;
  const orderKeys = ORDERS.map((o) => o.value) as readonly string[];
  const order = (orderKeys.includes(one(q, "sort") ?? "") ? one(q, "sort") : "publisher") as Order;
  const all = measures(F.rows);
  const m = one(q, "m");
  const measure = m && all.includes(m) ? m : "all";
  const rows = ordered(measure === "all" ? F.rows : ofMeasure(F.rows, measure), order);
  const pubs = new Set(F.rows.map((r) => r.x_title)).size;
  const peer = new Set(F.rows.filter((r) => r.x_publisher_kind === "peer-reviewed paper").map((r) => r.x_title)).size;
  const newest = [...F.rows].sort((a, b) => b.event_date.localeCompare(a.event_date))[0];

  return (
    <Brand>
    <ToolPage>
      <div data-ai-energy="1">
      <ToolHeader
        title="Energy per AI query, as published"
        lead={<>Each figure the publications read so far print for the energy of an AI query, a training run, a deployment or a fleet (a model maker&apos;s, a cloud operator&apos;s or a peer-reviewed paper&apos;s), not every figure ever printed, in the publication&apos;s own words, with its date and{" "}
          <Hint words="what it measures" why="Each publication measures something of its own: one prompt, a thousand inferences, a training run, a deployment, a year of a fleet. Most figures are not comparable with one another, and the page sets none against another. Where two publications give a figure for the same thing (the search that produced the Evolved Transformer), both rows stand, each with its subject. Google's authors, who ran the search, say in two papers listed here that the 2019 estimate took a small trial task for the full one: 18.7 times too high in energy for an average organization, and 88 times in emissions for Google." />.{" "}
          <Hint words="Nothing here is the ERW's own" why="No figure is averaged, summed, converted to another unit or ranked. Each is the number the publication printed, read by a session from the publication's saved copy." />.</>}
        under={<p className="mt-2 text-xs text-muted" data-license-line="1">License: {F.license}. File built {F.built.slice(0, 10)}.</p>}
      />

      <HeadlineRow>
        <HeadlineNumber label="Figures" value={<span data-fig="h-figures">{F.rows.length}</span>} note="each a number a publication printed" />
        <HeadlineNumber label="Publications" value={<span data-fig="h-publications">{pubs}</span>} note={`${peer} of them peer-reviewed papers, counted only where the page the ERW read names the venue`} />
        <HeadlineNumber label="Newest" value={<span className="text-2xl" data-fig="h-newest">{dateWords(newest.event_date)}</span>} note={`${newest.parties}: ${newest.x_title}. A date is the one the publication prints, or, for a company report that prints none, the date of the post that launched it (the figure's hover says which)`} />
      </HeadlineRow>

      <ToolSection title="Every figure, as printed" id="figures">
        <p className="mb-3 max-w-3xl text-sm" data-ai-fleet-note="1">A fleet&apos;s figure is a company&apos;s whole consumption in a year, as the company reports it (its data centers, or its data centers and offices together): AI and every other use in it, wherever the company runs them, not the United States alone.{" "}
          {/* chain 1010, Part 2 (QRY-05): one publication of the page does give AI's share of a fleet, in its text and not as a row */}
          {FLEET_SHARE ? <span data-ai-fleet-share={FLEET_SHARE.event_id}>Only one publication here gives AI&apos;s share of a fleet: <a href={FLEET_SHARE.source_url} rel="noopener noreferrer">Google&apos;s authors</a> put machine learning at 10 to 15 percent of the company&apos;s energy in one week of April in each of 2019, 2020 and 2021.</span> : <>No figure here gives AI&apos;s share of a fleet.</>}</p>
        <form method="get" action="/ai-energy#figures" className="mb-3 flex flex-wrap items-end gap-3 text-sm [&_label]:max-w-full [&_select]:max-w-full" data-ai-form="1">
          <AutoSubmitSelect name="sort" value={order} options={ORDERS.map((o) => ({ value: o.value, label: o.label }))} label="Order" />
          <AutoSubmitSelect name="m" value={measure} options={[{ value: "all", label: "Every measure" }, ...all.map((x) => ({ value: x, label: x }))]} label="What is measured" />
          <button type="submit" className="border border-rule bg-white px-3 py-1 text-sm">Show</button>
          <Hint words="The order shown first" why="By publisher, A to Z, then by date: the page's own choice. No order by the figure's size is offered, so no company is ranked." />
        </form>
        <ToolTable
          words
          minWidth={1100}
          caption="Every figure read, as printed: the energy of AI work, and of whole fleets that run AI among everything else"
          head={["Publisher", "Figure", "Publication", "What it measures", "Of what", "The publication's words"]}
          rows={rows.map((r) => ({ key: r.event_id, cells: [
            <span key="p" data-ai-row={r.event_id}>{r.parties}<span className="block text-xs text-muted">{r.x_publisher_kind}</span></span>,
            <span key="v" className="cursor-help whitespace-nowrap tabular-nums" data-fig={`v-${r.event_id}`} title={`Basis: ${r.x_basis}. Source: ${r.x_title} (${r.source_url}), page ${r.x_page}, as saved on ${r.x_retrieved_at.slice(0, 10)} (sha256 ${r.x_sha256.slice(0, 12)}).`}>{raised(figure(r.x_value, r.x_printed))} {r.x_unit}</span>,
            <span key="t"><a href={r.source_url} rel="noopener noreferrer">{r.x_title}</a><span className="block text-xs text-muted">{dateWords(r.event_date)}{r.x_authors ? `; ${r.x_authors}` : ""}</span></span>,
            <span key="m" className="cursor-help" title={`Period: ${r.x_period}. Peer-reviewed: ${r.x_peer_reviewed}.`}>{r.x_measures}</span>,
            r.x_subject,
            <span key="w" className="cursor-help" title={`Page ${r.x_page} of the publication, as saved; the ERW cut these words from its saved copy.`}>&ldquo;{r.x_printed}&rdquo;<span className="text-xs text-muted"> (p. {r.x_page})</span></span>,
          ] }))}
        />
      </ToolSection>

      <ToolSection title="The publishers" id="publishers">
        <ul className="max-w-3xl list-disc space-y-1 pl-5 text-sm" data-ai-publishers={publishers(F.rows).length}>
          {publishers(F.rows).map((p) => {
            const mine = F.rows.filter((r) => r.parties === p);
            return <li key={p}>{p}: {mine.length} figure{mine.length === 1 ? "" : "s"} in {new Set(mine.map((r) => r.x_title)).size} publication{new Set(mine.map((r) => r.x_title)).size === 1 ? "" : "s"} ({[...new Set(mine.map((r) => r.event_date.slice(0, 4)))].join(", ")})</li>;
          })}
        </ul>
      </ToolSection>

      <AiEnergyDecisions />
      <TableDownloads tables={[F.table]} />
      <SourceLine tables={[F.table]} note={<>Method: <SiteLink href="/data/methods/ai_energy_published">the table&apos;s method note</SiteLink>. Each publication remains its publisher&apos;s; the page quotes the figures with their sources.</>} />
      </div>
    </ToolPage>
    </Brand>
  );
}
