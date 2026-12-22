// Chain 985 (session 33015): EV game, direction B, "Where an EV pays.". Design only; it lands only if Samuel picks it.
import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import data from "@/data/design985/play.json";
import { shapes } from "../_lib/shapes";
import type { Ev } from "../_lib/play";
import { Character } from "../_lib/parts";
import { Where } from "./Where";

export const metadata: Metadata = { title: { absolute: "EV game, direction B | ERW" }, robots: { index: false, follow: false } };

export default function Page() {
  return (
    <Brand>
      <div className="flex flex-col gap-12" data-design="ev-b">
        <div className="flex flex-col gap-6">
          <header className="flex flex-wrap items-end justify-between gap-x-14 gap-y-3 border-b border-rule pb-4">
            <h1 className="m-0">Where an EV pays.</h1>
            <p className="m-0 max-w-[58ch] text-base">For a family with an old car and a new question: how long the more expensive car takes to earn its price back, state by state.</p>
          </header>
          <Where ev={data.ev as unknown as Ev} shapes={shapes} />
        </div>
        <section className="grid items-end gap-x-14 gap-y-6 border-t border-rule pt-8 lg:grid-cols-2">
          <Character size={96}><p className="m-0 text-sm"><strong>It depends where you plug it in.</strong> The car is the same. The sockets are not.</p></Character>
          <p className="m-0 max-w-[62ch] text-sm">Every number to change, with its source: <Link href="/play/ev">the full EV page</Link>. How it is worked out: <Link href="/data/methods/ev_game">the method note</Link>.</p>
        </section>
      </div>
    </Brand>
  );
}
