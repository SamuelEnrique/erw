// chain 820 (look parts): EIA's regions as one Select inside a Fold, in place of the row of boxed buttons
// (components/grid/RegionViews.tsx RegionPicker, which RegionTool still draws). A plain GET form to /grid, so it works
// without script and lands on the same address a region's button linked to (lib/gridregions.ts regionHref: region=<code>,
// and view=<view> when the view is not mix). Until the index is on the site, RegionPicker's own line is drawn, as before.
// Chain 800 (the Grid's look B, session 13041, from wiring-grid-mix.patch): each region's hover of the old buttons
// (regionTitle: its balancing authorities, the grids among them, the grid it is most like) is kept, word for word, in a
// Fold under the choice, so nothing the buttons said is lost.
import { Field, Fold, Select } from "@/components/look";
import { RegionPicker, regionTitle } from "@/components/grid/RegionViews";
import { REGION_KEY, type Alike, type RegionIndex, type RegionView } from "@/lib/gridregions";

export function RegionSelect({ index, on, view, alike }: { index: RegionIndex | null; on: string | null; view: RegionView; alike: Record<string, Alike | null> }) {
  // chain 820 (look parts): no index, no choice: the picker's own "not built yet" line, unchanged
  if (!index) return <RegionPicker index={null} on={on} view={view} alike={{}} />;
  const chosen = on ? index.regions.find((r) => r.code === on) ?? null : null;
  return (
    <div className="mb-4" data-region-picker={index.regions.length} data-region-on={on ?? ""} data-region-select="1">
      <Fold label="EIA region" value={chosen ? chosen.name : "none chosen"}>
        <form action="/grid" method="get" className="flex max-w-md flex-col gap-3">
          {view !== "mix" ? <input type="hidden" name="view" value={view} /> : null}
          <Field id="grid-region" label="Region">
            <Select id="grid-region" name={REGION_KEY} defaultValue={chosen ? chosen.code.toLowerCase() : ""}
              options={[{ value: "", label: "Choose a region" }, ...index.regions.map((r) => ({ value: r.code.toLowerCase(), label: r.name }))]} required />
          </Field>
          <button type="submit" className="min-h-[44px] cursor-pointer border-0 bg-accent px-4 text-sm font-medium text-white">Show the region</button>
        </form>
        <div className="mt-3 max-w-3xl">
          <Fold label="What each region holds">
            <ul className="m-0 flex list-none flex-col gap-2 p-0 text-sm" data-region-titles={index.regions.length}>
              {index.regions.map((r) => <li key={r.code} data-region-title={r.code.toLowerCase()}>{regionTitle(r, alike[r.code] ?? null)}</li>)}
            </ul>
          </Fold>
        </div>
      </Fold>
    </div>
  );
}
