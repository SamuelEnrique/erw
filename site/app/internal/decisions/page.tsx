import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Brand } from "@/components/Brand";
import { internalRequest } from "@/lib/internalview";
import { WORKED, heatRateChoices, workedRecords } from "@/lib/decisionworked";
import { Decisions } from "./Decisions";

// Chain 820, session 15003 (part B): Decisions. A decision record is a question, two options (place, MW, assumptions),
// the dollars and the tons of CO2 of each over a stated period, B less A, and every table read with its publisher,
// license and the time it was read; one record fits one screen at 1280 px. Three worked records come from real rows
// (lib/decisionworked.ts); a reader's own come from the battery tab's "Record this comparison" and are kept in that
// browser alone. Records are modeled, the carbon is at average rates, and no record says which option is better.
// Reached from /internal/pages and by its address. Behind the internal view as every /internal page is: a 404 unless
// the request holds the internal cookie (lib/internalview.ts); no menu link, not indexed, never cached.
// Method: docs/methods/decision_record.md.
export const dynamic = "force-dynamic";

export async function generateMetadata(): Promise<Metadata> {
  return { ...((await internalRequest()) ? { title: "Decisions (internal)" } : {}), robots: { index: false, follow: false } };
}

export default async function DecisionsPage() {
  if (!(await internalRequest())) notFound();
  const worked = workedRecords();
  // chain 870 (Samuel's part D of 11 December 2026): record 4 built at each heat rate the reader may choose; the fleet's first
  const byRate = { fleet: worked, new: workedRecords("new") };
  return (
    <Brand noUsage>
      <div className="max-w-6xl" data-decisions="1">
        <h1 className="mb-1 text-3xl">Decisions (internal)</h1>
        <p className="mb-2 max-w-3xl text-sm text-muted">
          Each record puts two options side by side: dollars and tons of CO2 for each, over the period it names, and B less A. Every figure is modeled under the
          record&apos;s assumptions. Carbon is at the balancing authority&apos;s average rate in each hour; where a record holds it, a second figure gives the tons at the marginal rate (EPA&apos;s AVERT), and the two can run in opposite directions. A difference is a difference, not a
          saving, and no record says which option to take. The four worked records were built {WORKED.built.slice(0, 16).replace("T", " ")} UTC from real rows. Records
          made with &quot;Record this comparison&quot; on the battery tab stay in this browser only. <a className="underline" href="/internal/pages">Internal pages</a>.
        </p>
        <Decisions worked={worked} byRate={byRate} heat={heatRateChoices()} />
      </div>
    </Brand>
  );
}
