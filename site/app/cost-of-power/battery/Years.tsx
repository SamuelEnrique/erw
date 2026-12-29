// Energy Research Warehouse (ERW) site. Session 352: what the same battery earns in the highest and the lowest whole
// year held, at the model's own step; said only when two whole years are held.
//
// Chain 1010, item BAT-03 (chain 1003's row C1003-25): until then each year carried scenario A's NPV on its revenue,
// USD 1.64 billion at 2021's for the page's default battery. The sum was right, and the sentence left out that the one
// year was repeated in every year of the battery's life. The owner's list drops the NPV from this line and names
// Winter Storm Uri beside 2021. The "Price years" choice in the box still prices the whole page on any year, and its
// summary says which. The line lives in a file of its own so that a test can draw it without the page's state.
import { Num } from "@/components/Num";
import { highLow, type PriceYear } from "@/lib/priceyears";

const num = (v: number) => v.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

/** 2021 at an ERCOT price point: the year of Winter Storm Uri, which the line says beside the year. */
export const uriYear = (w: { id: string; entity: string }) => w.id === "year_2021" && w.entity.startsWith("ercot:");

export function YearsLine({ ws, size }: { ws: PriceYear[]; size: string }) {
  const bw = highLow(ws);
  if (!bw) return null;
  const one = (w: PriceYear) => (
    <>USD <Num check={`series|price_years_by_window|${w.entity}|${w.variable}|${w.ts}`} raw={w.value}>{num(w.value)}</Num> per kW in {w.id.slice(5)}{uriYear(w) ? <span data-years-uri="1">, the year of Winter Storm Uri,</span> : null}</>
  );
  return (
    <p className="mt-3 max-w-3xl text-sm" data-years-line="1">
      The same {size} battery, at the model&apos;s efficiency and one cycle a day, would have earned {one(bw.high)} in its highest whole year held and {one(bw.low)} in its
      lowest. The &quot;Price years&quot; choice in the box prices the page on any of them.
    </p>
  );
}
