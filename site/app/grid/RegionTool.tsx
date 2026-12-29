// Session 8602 (chain 504, 19 November 2026): the Grid tool with one of EIA's thirteen regions in view
// (/grid?region=se&view=mix). The same page, the same four tabs and the same Ask panel as for a grid; what each tab
// draws for a region is components/grid/RegionViews.tsx, from the whole country's page files (data/regions/, the data
// machine's). The page for a grid (page.tsx) is not changed by this file: it hands over only when the address names a
// region the index holds.
import { Brand } from "@/components/Brand";
import { Related } from "@/components/Related";
import { ToolPage } from "@/components/tool/ToolPage";
import { TableLicenses } from "@/components/tool/TableLicenses";
import { ToolTabs } from "@/components/tool/Choose";
import { Fold, ViewTabs } from "@/components/look";   // chain 800 (the Grid's look B, session 13041)
import { RegionSelect } from "@/components/grid/RegionSelect";
import { StampedHours } from "@/components/grid/StampedHours";
import { SiteLink } from "@/components/SiteLink";
import { AskView } from "@/components/grid/AskView";
import { AskExamples } from "@/components/grid/AskExamples";
import { NetworkView } from "@/components/grid/NetworkView";
import { RegionAuthorities, RegionCleanView, RegionMixView, RegionTradeView, isNewRegion } from "@/components/grid/RegionViews";
import { GRID_VIEW_TABLES } from "@/lib/gridtables";
import { ALIKE, regionHref, type Alike, type IndexRegion, type RegionIndex } from "@/lib/gridregions";
import { GRID_CHOICES, GRID_VIEWS, gridHref, type GridView } from "@/lib/gridtool";
import { licenseNeededTables } from "@/lib/license";
import { regionAlike, regionMix, regionTrade } from "@/lib/regionsdata";
// chain 800, hostile read G1 and G4 (the sweep), Samuel's word of 4 December 2026: a reviewer is drawn no battery decision and no battery table
import { InternalOnly } from "@/components/grid/InternalOnly";   // session 12213: a server wrapper, nothing it leaves out reaches the payload
import { internalRequest } from "@/lib/internalview";   // chain 800, session 13012 (G1)
import { HELD_GRID } from "@/lib/reviewer";

type Query = Record<string, string | string[] | undefined>;
const one = (v: string | string[] | undefined) => (Array.isArray(v) ? v[0] : v);

/** The `alike` object of each region that has one (Texas, New York, New England, the Mid-Atlantic), for the picker's hovers. */
export function alikeOf(index: RegionIndex | null): Record<string, Alike | null> {
  return index ? Object.fromEntries(Object.keys(ALIKE).map((code) => [code, regionAlike(code)])) : {};
}

const LEAD: Record<GridView, (r: IndexRegion) => string> = {
  // chain 800, hostile read G10, Samuel's word of 4 December 2026: the network holds neighbours abroad that file nothing
  network: (r) => `The balancing authorities in EIA-930, with their neighbours in Canada and Mexico, and the power they exchange. ${r.name} is ${r.bas.length} of them.`,
  mix: (r) => `What generates the power in ${r.name}: the latest hour held, the last 35 days hour by hour, the average day of any month, and year after year.`,
  clean: (r) => `How much CO2 the power of ${r.name} carries: what is held for a region, and what is not.`,
  gravity: (r) => `The power ${r.name} takes from and sends to each neighbouring region, by month, as each side reported it.`,
};

/** The choices this page makes for a region, said on the page. */
function RegionDecisions({ region }: { region: IndexRegion }) {
  return (
    <details className="mt-10 border-t border-rule pt-3 text-sm" data-decisions="8602">
      <summary className="cursor-pointer py-1 text-accent">Decisions on this page (the thirteen regions)</summary>
      <ul className="mt-2 max-w-3xl list-disc space-y-1 pl-5 text-sm">
        <li>A region is one of the thirteen of EIA&apos;s hourly grid monitor (Form EIA-930), with the balancing authorities EIA places in it. The page draws no region of its own making.</li>
        <li>A region is chosen by its own word in the address (<code className="font-mono">region={region.code.toLowerCase()}</code>), so every address of a grid reads as it did.</li>
        <li>A region has the tool&apos;s four tabs. A part of a tab that the region&apos;s file does not hold is drawn blank with its reason on hover; none is hidden and none is filled.</li>
        <li>A region&apos;s days and local hours are counted in the time zone of most of its demand, as its file says ({region.tz}).</li>
        <li>Demand is the sum of the region&apos;s balancing authorities that file demand, for an hour that every one of them holds; net imports are EIA&apos;s total interchange with its sign turned.</li>
        <li>Trade between two regions is shown from both sides&apos; reports with their gap; neither is adjusted to the other.</li>
        <li>The Ask panel is not changed: it answers from the warehouse&apos;s tables, as for the Lower 48, and does not read a region&apos;s page file.</li>
        {/* session 8606, the done line: the choices of sessions 8605 and 8606, and what the cross-check found */}
        <li data-decision="hours">Hour by hour, a source above zero is stacked up from zero and a source below zero (storage or pumped hydro taking in power) down from zero; an hour a source does not hold is a gap. Net generation is the sum of the eight sources.</li>
        <li data-decision="months">A month is in a region&apos;s file when at least 90 percent of its days hold every hour of every source (the data machine&apos;s rule). A month short of that is absent, never zero; the page counts the absent months and names them on hover.</li>
        <li data-decision="part-month">The newest month of trade is usually a part of a month. Its figures are shown as held, with the hours they cover, and are not scaled up to a whole month.</li>
        {/* chain 800, hostile read G1 (the sweep), Samuel's word of 4 December 2026: a decision about batteries is not drawn for a reviewer */}
        <InternalOnly><li data-decision="storage">Storage is what EIA&apos;s form holds as battery and other energy storage. CAISO, NYISO and PJM file no battery series; the Storage row says so on hover for their regions and the figure is not changed.</li></InternalOnly>
        <li data-decision="never-printed">A source no balancing authority of the region has ever reported to EIA is blank, never zero, and its hover says so. Net load is demand less wind and solar; where one of the two has never been reported there is none of it to take away, and the page says which.</li>
        <li data-decision="crosscheck">The files are summed from the balancing authorities&apos; rows of EIA&apos;s six-month files. Set beside EIA&apos;s own regional series for three hours of each region on 19 November 2026, 388 of 439 figures are the same to 1 MW; the rows that differ are in <code className="font-mono">replication/grid/crosscheck_regions.csv</code>.</li>
      </ul>
    </details>
  );
}

export async function RegionTool({ sp, index, region, view, node }: { sp: Query; index: RegionIndex; region: IndexRegion; view: GridView; node: string | null }) {
  const code = region.code, slug = code.toLowerCase();
  const us48 = GRID_CHOICES.find((g) => g.slug === "us48")!;
  // chain 800, session 13012 (G1): a held grid's long name is not handed to a reviewer's picker, where its link is plain text
  const internal = await internalRequest();
  const mixFile = view === "mix" ? regionMix(code) : null;
  const trade = view === "gravity" ? regionTrade(code) : null;
  const tabName = GRID_VIEWS.find(([k]) => k === view)![1];
  const tables = view === "mix" ? mixFile?.tables ?? [] : view === "gravity" ? trade?.tables ?? [] : view === "network" ? GRID_VIEW_TABLES.network : [];
  const fresh = isNewRegion(code);
  return (
    <Brand>
      <ToolPage>
        <div data-grid-tool="region" data-grid-region={code} data-grid-tool-view={view}>
          {/* session 14000 (look B, the mockup "GridMix"): the frame the grid's page now draws (app/grid/page.tsx): the
              title and the four views on one row, the region's lead under it (not in the mockup, kept as it was, it
              carries the region's own note), then the grid and the region on one fog row */}
          <header className="mb-6 border-b border-rule pb-[18px]" data-grid-head={view}>
            <div className="flex flex-wrap items-baseline justify-between gap-x-8 gap-y-3">
              <h1 className="m-0 font-serif text-3xl font-semibold leading-tight text-ink sm:text-[38px]">{`${region.name}: an EIA region`}</h1>
              <div className="[&_a]:px-0 [&_a]:pb-0.5 [&_a]:pt-0 [&_nav]:mb-0 [&_nav]:gap-x-6 [&_nav]:border-b-0 [&_nav]:text-[15px]">
                <ToolTabs label="Views" items={GRID_VIEWS.map(([k, label]) => ({ key: k, label, href: regionHref(code, k), on: k === view }))} />
              </div>
            </div>
            <p className="mt-3 max-w-[68ch] text-base leading-relaxed">{LEAD[view](region)}{fresh ? <> <span title="Until the whole country's files (19 November 2026) the site drew the seven grids and the Lower 48. None of the seven grids is among this region's balancing authorities." className="cursor-help border-b border-dotted border-muted" data-region-new="1">None of the seven grids is among its balancing authorities.</span></> : null}</p>
          </header>
          {/* chain 800 (the Grid's look B, session 13041): the frame the grid's page draws (app/grid/page.tsx): the grids as
              ViewTabs (none current: a region is in view; the held grids not drawn for a reviewer), the regions as one
              Select in a Fold, the tables and licenses in a Fold at the foot; session 13090: as on the grid's page (row
              LA28), the held grids' tabs are left out on the server for a reviewer, where main's merge kept them
              without their long names (G1) */}
          <div className="mb-8 flex flex-wrap items-start gap-x-10 gap-y-1 bg-paper px-5 py-2" data-grid-where="1">
            <div className="flex flex-wrap items-center gap-x-4 [&_nav]:border-b-0">
              <span className="text-[13px] font-semibold" aria-hidden="true">Grid</span>
              <div><ViewTabs label="Grid" current="" reviewerHides={["pjm", "miso", "nyiso", "isone"]} tabs={GRID_CHOICES.filter((g) => internal || !HELD_GRID.test(g.slug)).map((g) => ({ key: g.slug, label: g.label, href: gridHref(g.slug, view), title: g.name }))} /></div>
            </div>
            <div className="min-w-[240px] flex-1 [&_details]:border-y-0 [&>div]:mb-0">
              <RegionSelect index={index} on={code} view={view} alike={alikeOf(index)} />
            </div>
          </div>
          <div className="grid gap-8 lg:grid-cols-[minmax(0,1fr)_340px]">
            <div className="min-w-0">
              {view === "network" ? (
                <div data-region-view="network">
                  <RegionAuthorities region={region} index={index} node={node} />
                  {/* keyed by the authority chosen: the network restores its view from the address once, when it is first drawn, so a new choice from the list above draws it anew with that panel open */}
                  <NetworkView key={node ?? "none"} keep={`?region=${slug}&view=network`} node={node} />
                </div>
              ) : null}
              {view === "mix" ? <RegionMixView region={region} mixFile={mixFile} period={one(sp.period) ?? null} cal={one(sp.cal) ?? null} /> : null}
              {view === "clean" ? <RegionCleanView region={region} /> : null}
              {view === "gravity" ? <RegionTradeView region={region} trade={trade} month={one(sp.month) ?? null} /> : null}
              {/* chain 1010 (LIB-17): under the views of California and of the Mid-Atlantic, the hours that stand an
                  hour off in EIA's files (lib/stampedhours.ts); the region files move no hour */}
              <StampedHours code={code} />
              {/* chain 800, hostile read G11, Samuel's word of 4 December 2026: the decisions block, with its session
                  numbers and "the data machine", is an internal note: not drawn for a reviewer */}
              <InternalOnly><RegionDecisions region={region} /></InternalOnly>
              {tables.length ? (
                <div className="mt-6" data-grid-licenses={view}>
                  <InternalOnly otherwise={<Fold label="Tables and licenses" value={`${new Set(tables.filter((t) => !/batter|storage/.test(t))).size} tables`}><TableLicenses tables={tables.filter((t) => !/batter|storage/.test(t))} /></Fold>}>
                    <Fold label="Tables and licenses" value={`${new Set(tables).size} tables`}><TableLicenses tables={tables} /></Fold>
                  </InternalOnly>
                </div>
              ) : null}
            </div>
            <aside className="min-w-0 lg:border-l lg:border-rule lg:pl-6" aria-label="Ask" data-ask-side="us48" data-ask-tab={view} data-ask-region={code}>
              <h2 className="mb-1 font-serif text-lg text-accent" id="ask">Ask</h2>
              <AskView grid={us48} question={one(sp.q) ?? ""} tab={view} compact />
              {/* chain 800 (session 13041): as on the grid's page, the panel's lines in one Fold under the box, shortened by the
                  first-visit read's G5-2 and G5-1 as its second reader changed them (the region's last clause kept) */}
              <div className="mt-3"><Fold label="About these answers">
                <div className="flex flex-col gap-2 text-sm">
                  <p className="m-0" data-ask-on-screen="1">On screen: {region.name}, an EIA region, the {tabName} tab; the panel is asked as for the Lower 48 and does not read this region&apos;s page file.</p>
                  <p className="m-0" data-ask-licenses={licenseNeededTables().length}>
                    Reads the public tables of the site&apos;s live set only, through four read-only tools; the {licenseNeededTables().length} tables held for a license, and the held grids&apos; rows of a table held by grid, are not read.
                  </p>
                  <p className="m-0" data-ask-rules="1">Every number in an answer comes from a query of a table, and the answer names the table. Public tables only; at most 10 questions per hour.</p>
                  <p className="m-0" data-ask-whole="fold"><SiteLink href="/ask">Ask about the whole warehouse</SiteLink>: the same chat, on a page of its own.</p>
                </div>
              </Fold></div>
              <AskExamples grid={us48} />
            </aside>
          </div>
          {/* chain 800, hostile read G13: the related pages are closed to a reviewer */}
          <InternalOnly><Related href="/grid" /></InternalOnly>
        </div>
      </ToolPage>
    </Brand>
  );
}
