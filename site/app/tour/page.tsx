import type { Metadata } from "next";
import { Brand } from "@/components/Brand";  // session 261: the page takes the brand (docs/brand.md), as /learn/bill does
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { RULED_STOPS, stopPath } from "@/lib/tour";
import { TourBar } from "./TourBar";
import { minutesOf } from "./shown";
import { shownStops } from "./stops";   // chain 1010, TEA-23: a stop whose page is shut is not listed, counted or timed

// Session 53: the guided tour for a first-time visitor, each stop a sentence and a link. No numbers here: each stop's
// page carries its own, checked.
// Session 292 (Samuel's ruling 11a of 14 October 2026): a guided path. This is its first page (stop 0 of the progress
// bar): the seven stops in a list and one action, "Start the tour", which opens /tour/1; each stop then has the bar,
// Back and Next (app/tour/[stop]/page.tsx).
export const metadata: Metadata = { title: "The tour" };
// session 30035 (row C990-28): the list was typed out and promised two stops that wait (the ERW forecast, energy equities)
const listWords = (w: string[]) => (w.length < 2 ? w.join("") : `${w.slice(0, -1).join(", ")} and ${w[w.length - 1]}`);

const small = (t: string) => t.charAt(0).toLowerCase() + t.slice(1);

export default function Tour() {
  const stops = shownStops();
  const ruled = (href: string) => RULED_STOPS.some((r) => r.href === href);
  const later = stops.filter((s) => !ruled(s.href));
  // the ruled seven have their own words while all seven are shown; with one of them shut, the stops shown are named by their titles
  const seven = stops.filter((s) => ruled(s.href)).length === RULED_STOPS.length;
  return (
    <Brand>
    <div>
      <h1 className="mb-1 text-3xl">The tour</h1>
      <p className="mb-5 max-w-3xl text-base">
        {stops.length} stops through the Energy Research Warehouse for a first visit, about {minutesOf(stops)} minutes in all: {seven
          ? `the three tools, the grid, research, the price board and the daily digest${later.length ? `, then the whole country: ${listWords(later.map((s) => small(s.title)))}` : ""}`
          : listWords(stops.map((s) => small(s.title)))}. Each stop says what to look at and opens the page.
      </p>
      <TourBar at={0} />
      <ol className="mb-6 max-w-3xl">
        {stops.map((s, i) => (
          <li key={`${i}-${s.href}`} className="border-b border-rule py-3">
            <div className="flex flex-wrap items-baseline justify-between gap-2">
              <Link href={stopPath(i + 1)} className="font-serif text-lg">{i + 1}. {s.title}</Link>
              <span className="text-xs text-muted">about {s.seconds} seconds</span>
            </div>
            <p className="max-w-3xl text-sm">{s.line}</p>
          </li>
        ))}
      </ol>
      {stops.length ? (
      <div className="mb-6">
        <Link href={stopPath(1)} className="inline-block border border-accent bg-accent px-4 py-2 no-underline"><span className="text-white">Start the tour</span></Link>
      </div>
      ) : <p className="mb-6 max-w-3xl text-sm" data-tour-none="1">No page of the tour is open yet.</p>}
      <p className="max-w-3xl text-sm text-muted">
        After the tour: the <Link href="/">home page</Link> shows the five groups of tools, and <Link href="/data">data and methods</Link> says how every
        number is built.
      </p>
    </div>
    </Brand>
  );
}
