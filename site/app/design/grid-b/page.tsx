// Chain 985 (session 33004): the Lower 48 grid, direction B, "Every grid has its hour". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/grid.json";
import { Character } from "../_lib/parts";
import { GridRow, dayOf } from "../_lib/gridparts";
import { Hours, type Grid } from "./Hours";

export const metadata: Metadata = { title: { absolute: "The grid, direction B | ERW" }, robots: { index: false, follow: false } };

const PLACE: Record<string, { where: string; off: number; tz: string }> = {
  ERCO: { where: "most of Texas", off: 6, tz: "Central" }, SWPP: { where: "the Plains", off: 6, tz: "Central" }, MISO: { where: "the Midwest, down to Louisiana", off: 6, tz: "Central" }, CISO: { where: "most of California", off: 8, tz: "Pacific" },
  PJM: { where: "New Jersey to Illinois", off: 5, tz: "Eastern" }, NYIS: { where: "New York", off: 5, tz: "Eastern" }, ISNE: { where: "New England", off: 5, tz: "Eastern" },
};
const N = data.week.hours.length, days = N / 24;
const grids: Grid[] = data.grids.map((g) => {
  const avg = Array.from({ length: 24 }, (_, h) => Array.from({ length: days }, (_, d) => g.mw[h + 24 * d] as number).reduce((a, v) => a + v, 0) / days);
  const peak = avg.indexOf(Math.max(...avg));
  return { id: g.id, name: g.name, ...PLACE[g.id], avg, peak, local: (peak + 5 - PLACE[g.id].off + 24) % 24 };
}).sort((a, b) => a.peak - b.peak || b.avg[b.peak] - a.avg[a.peak]);

export default function GridB() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="grid-b">
        <div className="flex flex-col gap-5">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3">
            <h1 className="m-0">Seven grids, seven habits.</h1>
            <p className="m-0 max-w-[58ch] text-base">For whoever has to buy power, move it or keep it on: when each large US grid works hardest, and how hard.</p>
          </header>
          <GridRow on="US" />
          <Hours grids={grids} span={`${dayOf(data.week.hours[0], 5)} to ${dayOf(data.week.hours[N - 1], 5)} 2026`} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>The country does not wake up all at once.</strong> This week the middle of it worked hardest at breakfast, the Northeast at dinner. Nobody has asked them to take turns, though it helps.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">These seven operators run most of the Lower 48&apos;s power, not all of it. The rest, much of the West and the Southeast, is in <Link href="/grid?view=network">the network</Link>, hour by hour.</p>
        </section>
      </div>
    </Brand>
  );
}
