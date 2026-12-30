// Chain 985 (session 33015): Battery game, direction B, "Eight choices.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/play.json";
import type { Day } from "../_lib/play";
import { Character } from "../_lib/parts";
import { Eight } from "./Eight";

export const metadata: Metadata = { title: { absolute: "Battery game, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="play-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Eight choices.</h1>
            <p className="m-0 max-w-[58ch] text-base">For anyone who has ever thought they could do better than the electricity company: a real day in eight parts, no clock, one best answer.</p>
          </header>
          <Eight days={data.days as Day[]} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>There are 6,561 ways to play this.</strong> We tried them all, so you do not have to. One of them is the best. On most of these days, most of them lose money.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Harder rules, the leaderboard and today&apos;s prices: <Link href="/play/battery">the full game</Link>. How it keeps score: <Link href="/data/methods/battery_game">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
