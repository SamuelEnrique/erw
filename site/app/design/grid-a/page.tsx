// Chain 985 (session 33004): the Lower 48 grid, direction A, "A week, hour by hour". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/grid.json";
import { Character } from "../_lib/parts";
import { GridRow, type By } from "../_lib/gridparts";
import { Week } from "./Week";

export const metadata: Metadata = { title: { absolute: "The grid, direction A | ERW" }, robots: { index: false, follow: false } };

export default function GridA() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="grid-a">
        <div className="flex flex-col gap-5">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3">
            <h1 className="m-0">What the US runs on, by the hour.</h1>
            <p className="m-0 max-w-[58ch] text-base">For anyone who trades power, plans around it or writes about it: how much electricity the Lower 48 states use, and what makes it.</p>
          </header>
          <GridRow on="US" />
          <Week hours={data.week.hours} by={data.week.by as By} demand={data.week.demand} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>A battery is not a power plant.</strong> It buys at noon and sells at seven, like everyone else with a good idea. So storage stands in its own row, in or out, and never in the stack.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Want one hour of one grid explained? <Link href="/ask">Ask about it</Link>. Want where the power crosses from one region to the next? <Link href="/grid?view=network">Open the network</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
