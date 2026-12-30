// Chain 985 (session 33008): Price board, direction A, "Is that a lot?". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/board.json";
import { Character } from "../_lib/parts";
import type { Row } from "../_lib/board";
import { Place } from "./Place";

export const metadata: Metadata = { title: { absolute: "Price board, direction A | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="board-a">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Is that a lot?</h1>
            <p className="m-0 max-w-[58ch] text-base">For anyone who has to have a view on energy prices by nine o&apos;clock: what each one is, and where that sits in its own past year.</p>
          </header>
          <Place rows={data.rows as unknown as Row[]} built={data.built} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>A price on its own is just a number with a dollar sign.</strong> Put it beside a year of itself and it starts to talk. Some of them will not stop.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every hub, zone, spread and fuel, one row each: <Link href="/board">the full board</Link>. Four grids are not priced here, because their licenses are not settled: PJM, NYISO, ISO-NE and MISO.</p>
        </section>
      </div>
    </Brand>
  );
}
