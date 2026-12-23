import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { Related } from "@/components/Related";
import { Tip, ToolPage } from "@/components/tool/ToolPage";
import { TableLicenses } from "@/components/tool/TableLicenses";
import { GRID_VIEW_TABLES } from "@/lib/gridtables";
import { licenseGridTitle, licenseNeededTables } from "@/lib/license";
import { ToolTabs } from "@/components/tool/Choose";
// chain 820 (look parts), applied by chain 800 (the Grid's look B, session 13041): the grids as tabs, the regions as one Select, the long grey lines into Folds
import { Fold, ViewTabs } from "@/components/look";
import { RegionSelect } from "@/components/grid/RegionSelect";
import { SiteLink } from "@/components/SiteLink";
import { AskView } from "@/components/grid/AskView";
import { AskExamples } from "@/components/grid/AskExamples";
import { MixTable } from "@/components/grid/Conditions";
import { EmissionsParts } from "@/components/grid/Emissions";
import { ExchangeView } from "@/components/grid/ExchangeView";
import { MixClean, MixView } from "@/components/grid/MixView";
import { NetworkView } from "@/components/grid/NetworkView";
import { NowView } from "@/components/grid/NowView";
import { GridCleanParts, GridMixParts } from "@/components/grid/YourGrid";
import { gridOf, load } from "@/lib/grid";
import { GRID_CHOICES, GRID_VIEWS, gridHref, gridPick } from "@/lib/gridtool";
import { choiceOf } from "@/lib/mixpage";
import { regionBy } from "@/lib/gridregions";
import { regionsIndex } from "@/lib/regionsdata";
import { RegionTool, alikeOf } from "./RegionTool";
import { InternalOnly } from "@/components/grid/InternalOnly";   // session 12213: a server wrapper, nothing it leaves out reaches the payload
import { internalRequest } from "@/lib/internalview";   // chain 800, session 13012 (G1): the picker's held grids' names
import { HELD_GRID, heldWord } from "@/lib/reviewer";

/** Chain 800, hostile read G4: the tables a reviewer's view draws, a view's list without its battery and storage tables. */
const NOT_FOR_REVIEWER_TABLE = /batter|storage/;
const forReviewer = (tables: readonly string[]) => tables.filter((t) => !NOT_FOR_REVIEWER_TABLE.test(t));

// Session 237 (the owner's task of 12 October 2026; the roadmap's item 2): the Grid tool. One page, one address. A
// picker of eight (ERCOT, CAISO, PJM, MISO, NYISO, ISO-NE, SPP and the Lower 48) and the views of the grid chosen. The
// grid and the view are in the address (lib/gridtool.ts: /grid?grid=ercot&view=mix), so any view can be shared.
// What stood at this address until then, "Grid conditions" (sessions 15 to 118), is drawn by the Now blocks (the grid's
// block) and the Mix view (the table of every region): components/grid/Conditions.tsx. The pages that redirect here
// (next.config.ts) are drawn whole by the views: /network by Network, /mix and /mix/stress by Mix, /emissions and
// /mix/clean by Clean, the seven /grid/<iso> by Mix, Clean and the Ask panel. runs/session237/inventory.md, copied into
// the session's report, lists every block of every one of them and where it is now.
// Every grid's four numbers come from the public EIA-930 tables; a block that reads a grid operator's own table keeps
// the gate it had (lib/license.ts through lib/supabase.ts and components/Num.tsx).
// Session 299 (the owner's merge of 18 October 2026, and the Grid pack's rulings): four tabs across the top, Network,
// Mix, Clean and Gravity; the grid picker once, above them; Ask as a panel on the right of every tab, reading the grid
// and the tab on screen and answering from the warehouse through the existing /api/ask routes. The Now view's blocks
// (the latest hour: demand, the exchange, carbon, the mix in that hour) open the Mix tab; the Exchange view's blocks sit
// under the gravity shape; an old address (view=now, view=exchange, view=ask) opens the tab that holds its blocks
// (lib/gridtool.ts, OLD_VIEWS). The page opens on the Lower 48 (ruling 4b); the gravity shape's pull is a square-root
// scale (2c), EIA-930 is its one source with CAISO's break named (1a), and the 63 other balancing authorities stay out
// (6a); the exchange hour's age is said twice, against the snapshot's refresh (checkable, in the data line) and against
// the clock when the page was drawn (3c). No block changed its markup inside the wrapper; no number moved.
export const revalidate = 3600;

type Query = Record<string, string | string[] | undefined>;
const one = (v: string | string[] | undefined) => (Array.isArray(v) ? v[0] : v);

/** Session 8602: the region the address names, when the index of the whole country's files holds it; else none, and the page is the grid's as it was. */
function regionOf(sp: Query) {
  const code = regionBy(sp.region);
  if (!code) return null;
  const index = regionsIndex();
  const region = index?.regions.find((r) => r.code === code) ?? null;
  return index && region ? { index, region } : null;
}

export async function generateMetadata({ searchParams }: { searchParams: Promise<Query> }): Promise<Metadata> {
  const sp = await searchParams;
  const p = gridPick(sp);
  // chain 800, session 13060 (row LA11): the page answers 404 there (below), and its title names no held grid either
  if (!(await internalRequest()) && (HELD_GRID.test(p.grid.slug) || heldWord(one(sp.node) ?? "") || heldWord(p.node ?? ""))) return { title: "The grid" };
  const r = regionOf(sp);
  if (r) return { title: `The grid: ${r.region.name}, ${GRID_VIEWS.find(([k]) => k === p.view)![1]}` };
  return { title: `The grid: ${p.grid.label}, ${GRID_VIEWS.find(([k]) => k === p.view)![1]}` };
}

// Chain 800, hostile read G10 and G15, Samuel's word of 4 December 2026: EIA-930's network holds the balancing
// authorities that file the form and the operators in Canada and Mexico they trade with, which file nothing; and the
// Clean tab's newest hour is the latest EIA has estimated, days old, not "now".
const LEAD: Record<string, string> = {
  network: "The balancing authorities in EIA-930, with their neighbours in Canada and Mexico, and the power they exchange, with this grid in view.",
  mix: "What the grid is doing in the latest hours held, and what generates the power: now, the average day of any month, year after year, and how hard the system works.",
  clean: "How much CO2 the power carries, in the latest hour EIA has estimated and since 2018, and how clean each hour is.",
  gravity: "The seven grids around the Lower 48, each sized by its generation and pulled by its imports; and the power this grid sends to and takes from its neighbours.",
};

/** Session 299: the rulings this page carries, said on the page (the chain prompt of 19 October 2026 asks for a decisions block). */
function Decisions() {
  return (
    <details className="mt-10 border-t border-rule pt-3 text-sm" data-decisions="299">
      <summary className="cursor-pointer py-1 text-accent">Decisions on this page (the owner&apos;s rulings of 18 October 2026, session 299)</summary>
      <ul className="mt-2 max-w-3xl list-disc space-y-1 pl-5 text-sm">
        <li>One page, four tabs (Network, Mix, Clean, Gravity), the grid picked once above them, and Ask as a panel beside every tab. The Now view&apos;s blocks open the Mix tab; the Exchange view&apos;s sit under the gravity shape; every older address still resolves to the tab that holds its blocks.</li>
        <li>The page opens on the Lower 48, then the reader picks a grid (ruling 4b; ERCOT until then).</li>
        <li>The gravity shape keeps EIA-930&apos;s net generation as its one source for every grid, and says that CAISO&apos;s reads smaller and more pulled in since December 2025 (1a); its pull is a square-root scale, full at 25 percent of generation (2c); the 63 other balancing authorities are not drawn (6a).</li>
        <li>How old &quot;now&quot; is, said twice: the hour&apos;s age against the snapshot&apos;s hourly refresh, which the value checker can recompute, in the data line; and against the clock when this page was drawn, beside it (3c).</li>
        <li>Nothing a block showed moved: every number carried over keeps its markup inside the wrapper and its check key; ERCOT at full depth, the other grids where their tables are public, &quot;license needed&quot; where they are not.</li>
      </ul>
    </details>
  );
}

/** Session 30039 (row C990-27): a held grid's address was a bare "not found", though other pages name the grid. It says what the
 *  grid is, why no figure of it is drawn, and where the grids are that can be. No figure, no table and no node of it. */
function HeldGrid({ slug }: { slug: string | null }) {
  const name = slug ? licenseGridTitle(slug).split(":")[0] : "This grid";
  return (
    <Brand>
      <div className="max-w-3xl" data-held-grid-page={slug ?? "node"}>
        <h1 className="mb-3 text-3xl">The grid</h1>
        <p className="mb-3">{name} is not shown here. {slug === "miso" ? "The ERW stopped asking its operator for data while the operator's terms are reviewed." : "Its operator's terms ask for permission before its data is published again, and the ERW does not have it."}</p>
        <p>These can be read whole: <SiteLink href="/grid?grid=ercot">ERCOT</SiteLink>, <SiteLink href="/grid?grid=caiso">CAISO</SiteLink>, <SiteLink href="/grid?grid=spp">SPP</SiteLink> and{" "}
          <SiteLink href="/grid?grid=us48">the Lower 48 states</SiteLink>, whose regions come from the US Energy Information Administration.</p>
      </div>
    </Brand>
  );
}

export default async function GridTool({ searchParams }: { searchParams: Promise<Query> }) {
  const sp = await searchParams;
  const p = gridPick(sp);
  const { grid, view } = p;
  // chain 800, session 13012 (G1): a held grid's long name is not handed to a reviewer's picker, where its link is plain text
  const internal = await internalRequest();
  // chain 800, session 13060 (the laptop's audit row LA11): a held grid chosen by any word the address may use (grid, ba,
  // node, grids, a spelling gridBy reads, "iso-ne" or "pjm."), or a held grid's panel opened by node, is not drawn for
  // any request but the internal view's. The proxy refuses those addresses to a reviewer first (lib/reviewer.ts
  // queryMay); this is the page's own stop behind it, so a held grid's tool never reaches a reviewer's browser.
  if (!internal && (HELD_GRID.test(grid.slug) || heldWord(one(sp.node) ?? "") || heldWord(p.node ?? ""))) return <HeldGrid slug={HELD_GRID.test(grid.slug) ? grid.slug : null} />;
  // session 8602: one of EIA's thirteen regions in view: the same tool, drawn from the whole country's page files
  const inRegion = regionOf(sp);
  if (inRegion) return <RegionTool sp={sp} index={inRegion.index} region={inRegion.region} view={view} node={one(sp.node) && /^[A-Z0-9]{2,6}$/.test(one(sp.node)!) ? one(sp.node)! : null} />;
  const index = regionsIndex();
  const cfg = grid.slug === "us48" ? null : gridOf(grid.slug);
  // the grid's own reads (lib/grid.ts), for the tabs that draw its page's blocks
  const data = cfg && (view === "mix" || view === "clean") ? await load(cfg) : null;
  // the mix page's own choice, read from the same address: its view is written under "mix", its grids open on the grid in view
  const mixQuery: Query = { ...sp, view: view === "clean" ? "clean" : one(sp.mix), grid: undefined };
  if (grid.slug === "us48") { if (!one(sp.ba)) mixQuery.ba = "us48"; } else if (!one(sp.grids)) mixQuery.grids = grid.slug;
  const mix = { ...choiceOf(mixQuery), base: { href: gridHref(grid.slug, view === "clean" ? "clean" : "mix"), viewKey: view === "clean" ? null : "mix", grid: grid.slug } };
  // the page's own words the network component keeps in the address; on the Gravity tab the shape word is the component's own
  const keep = view === "gravity" ? `?grid=${grid.slug}&view=gravity` : gridHref(grid.slug, "network").slice("/grid".length);
  const tabName = GRID_VIEWS.find(([k]) => k === view)![1];
  return (
    <Brand>
      <ToolPage>
        <div data-grid-tool={grid.slug} data-grid-tool-view={view} data-grid-ask={p.ask ? "open" : "panel"}>
          {/* chain 820 (look parts), applied by chain 800 (session 13041): the tables and licenses line moved from under
              the title to one Fold at the foot of the page (below) */}
          {/* session 14000 (look B, the mockup "GridMix"): the tab's lead, not in the mockup, is the crumb's hover tip, word
              for word, so the figures come up to the first screen */}
          {/* session 14000 (look B, the mockup "GridMix"): the title and the four views on one row, as the mockup draws
              them (the title left in ink at 38px, the views right at 15px, one rule under both), in place of a crumb, the
              title and the views three rows further down; the crumb's tip, the tab's lead word for word, stands beside the
              title. The views are the same ToolTabs (data-tabs, data-tab, aria-current), only their spacing set here */}
          <header className="mb-6 flex flex-wrap items-baseline justify-between gap-x-8 gap-y-3 border-b border-rule pb-[18px]" data-grid-head={view}>
            <div className="flex items-baseline gap-1">
              <h1 className="m-0 font-serif text-3xl font-semibold leading-tight text-ink sm:text-[38px]">{grid.slug === "us48" ? "The Lower 48 states" : `${grid.label}: ${grid.name}`}</h1>
              <Tip label="this tab" id={`grid-lead-${view}`}>{LEAD[view]}</Tip>
            </div>
            <div className="[&_a]:px-0 [&_a]:pb-0.5 [&_a]:pt-0 [&_nav]:mb-0 [&_nav]:gap-x-6 [&_nav]:border-b-0 [&_nav]:text-[15px]">
              <ToolTabs label="Views" items={GRID_VIEWS.map(([k, label]) => ({ key: k, label, href: gridHref(grid.slug, k), on: k === view }))} />
            </div>
          </header>
          {/* session 14000 (look B, the mockup "GridMix"): where, on one fog row as the mockup's "Where and when" panel
              names it: the grid, then the EIA region, each under its caption; the region's choice stays in its Fold (the
              mockup's select has no place on this row), opening under the row with the same form and addresses */}
          <div className="mb-8 flex flex-wrap items-start gap-x-10 gap-y-1 bg-paper px-5 py-2" data-grid-where="1">
            <div className="flex flex-wrap items-center gap-x-4 [&_nav]:border-b-0">
              <span className="text-[13px] font-semibold" aria-hidden="true">Grid</span>
              {/* chain 820 (look parts): the grids as the tabs they are; a reviewer's browser does not draw the held grids
                  (ViewTabs reviewerHides); each grid's full name, the old button's hover, is the tab's own title */}
              {/* chain 800, session 13060 (row LA28), kept by session 13090's merge: the held grids' tabs are left out on the
                  server for any request but the internal view's, so neither their names nor their addresses are in a
                  reviewer's page source (reviewerHides stays as the browser's second stop) */}
              <div><ViewTabs label="Grid" current={grid.slug} reviewerHides={["pjm", "miso", "nyiso", "isone"]} tabs={GRID_CHOICES.filter((g) => internal || !HELD_GRID.test(g.slug)).map((g) => ({ key: g.slug, label: g.label, href: gridHref(g.slug, view), title: g.name }))} /></div>
            </div>
            {/* session 8602: EIA's thirteen regions, under the grids; chain 820 (look parts): one Select in a Fold, the same addresses */}
            <div className="min-w-[240px] flex-1 [&_details]:border-y-0 [&>div]:mb-0">
              <RegionSelect index={index} on={null} view={view} alike={alikeOf(index)} />
            </div>
          </div>
          <div className="grid gap-8 lg:grid-cols-[minmax(0,1fr)_340px]">
            <div className="min-w-0">
              {view === "network" ? <NetworkView keep={keep} node={p.node} grid={grid} /> : null}
              {view === "mix" ? (
                <div data-grid-view="mix">
                  {/* session 299: the Now view's blocks, the grid's latest hour, open the tab */}
                  <div data-grid-now="1"><NowView grid={grid} cfg={cfg} data={data} /></div>
                  {/* chain 800, session 13094 (the laptop's audit row LA40): the line "This view is by grid, and the Lower 48 is not
                      one of its grids ..." is said in the mix's own title (MixView, ByGridTitle), its words in the title's tip */}
                  <MixView c={mix} />
                  {cfg && data ? <div className="mt-10"><GridMixParts g={cfg} d={data} /></div> : null}
                  <div className="mt-10"><MixTable /></div>
                </div>
              ) : null}
              {view === "clean" ? (
                <div data-grid-view="clean">
                  {cfg && data ? <GridCleanParts g={cfg} d={data} /> : null}
                  <EmissionsParts focus={`eia930:${grid.ba}`} grid={grid.slug} />
                  <div className="mt-10"><MixClean c={mix} /></div>
                </div>
              ) : null}
              {view === "gravity" ? (
                <div data-grid-view="gravity">
                  {/* session 299: the network component in its gravity shape (the address carries shape=gravity), the Exchange view's blocks under it */}
                  <NetworkView keep={keep} node={p.node} shape="gravity" grid={grid} />
                  <div className="mt-10"><ExchangeView grid={grid} /></div>
                </div>
              ) : null}
              {/* chain 800, hostile read G11, Samuel's word of 4 December 2026: the block of the owner's rulings, with its
                  session and ruling numbers, is an internal note: not drawn for a reviewer */}
              <InternalOnly><Decisions /></InternalOnly>
              {/* chain 820 (look parts), applied by chain 800 (session 13041): the tables this view reads and their licenses,
                  moved from under the title to one Fold at the foot; its count is of the list drawn (hostile read G4: a
                  reviewer's list holds no battery or storage table) */}
              <div className="mt-6" data-grid-licenses={view}>
                <InternalOnly otherwise={<Fold label="Tables and licenses" value={`${new Set(forReviewer(GRID_VIEW_TABLES[view])).size} tables`}><TableLicenses tables={forReviewer(GRID_VIEW_TABLES[view])} /></Fold>}>
                  <Fold label="Tables and licenses" value={`${new Set(GRID_VIEW_TABLES[view]).size} tables`}><TableLicenses tables={GRID_VIEW_TABLES[view]} /></Fold>
                </InternalOnly>
              </div>
            </div>
            {/* session 299: Ask as a panel beside every tab: it names the grid and the tab on screen, and answers through the existing routes */}
            <aside className="min-w-0 lg:border-l lg:border-rule lg:pl-6" aria-label="Ask" data-ask-side={grid.slug} data-ask-tab={view}>
              <h2 className="mb-1 font-serif text-lg text-accent" id="ask">Ask</h2>
              <AskView grid={grid} question={one(sp.q) ?? ""} tab={view} compact />
              {/* chain 820 (look parts): the panel's two grey lines, under the box in one Fold. Chain 800 (session 13041):
                  shortened by the first-visit read's G5-2 and G5-1 as its second reader changed them; the words AskView's
                  lead and source line gave up (G5-3, G5-4, G5-6) are here, so nothing is lost */}
              <div className="mt-3"><Fold label="About these answers">
                <div className="flex flex-col gap-2 text-sm">
                  <p className="m-0" data-ask-on-screen="1">On screen: {grid.slug === "us48" ? "the Lower 48" : grid.label}, the {tabName} tab.</p>
                  {/* session 502: what the panel reads and under which license (lib/chat/tools.ts refuses a held table by name, and a read of a table held by grid gives none of those grids' rows) */}
                  <p className="m-0" data-ask-licenses={licenseNeededTables().length}>
                    Reads the public tables of the site&apos;s live set only, through four read-only tools; the {licenseNeededTables().length} tables held for a license, and the held grids&apos; rows of a table held by grid, are not read.
                  </p>
                  {/* AskView said these two for the general chats only (ERCOT's box is Ask ERCOT's, with its own words) */}
                  {grid.slug !== "ercot" ? <p className="m-0" data-ask-rules="1">Every number in an answer comes from a query of a table, and the answer names the table. Public tables only; at most 10 questions per hour.</p> : null}
                  {/* G5-7: the Lower 48's box is the general chat, so its link to the whole warehouse leaves the face; it is kept here */}
                  {grid.slug === "us48" ? <p className="m-0" data-ask-whole="fold"><SiteLink href="/ask">Ask about the whole warehouse</SiteLink>: the same chat, on a page of its own.</p> : null}
                </div>
              </Fold></div>
              {/* session 1157: the grid's stored example answers, folded under the live box (lib/gridask.ts): no model call, no figure keyed */}
              <AskExamples grid={grid} />
            </aside>
          </div>
          {/* chain 800, hostile read G13, Samuel's word of 4 December 2026: the related pages are closed to a reviewer, whose
              links to them would be plain text that points at nothing */}
          <InternalOnly><Related href="/grid" /></InternalOnly>
        </div>
      </ToolPage>
    </Brand>
  );
}
