import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { Brand } from "@/components/Brand";
import { internalRequest } from "@/lib/internalview";

// Chain 820, session 15003 (part B): the internal index. Every /internal page by its address and the title it gives
// itself, so a page with no menu link (the menu, components/Nav.tsx, is frozen until 20 December 2026) is reached from
// here. Behind the internal view as every /internal page is: a 404 unless the request holds the internal cookie
// (lib/internalview.ts); no nav link, not indexed, never cached (next.config.ts gives every /internal address those
// headers). It reads nothing and writes nothing.
export const dynamic = "force-dynamic";

export async function generateMetadata(): Promise<Metadata> {
  return { ...((await internalRequest()) ? { title: "Internal pages (internal)" } : {}), robots: { index: false, follow: false } };
}

const PAGES: [string, string][] = [
  ["/internal/decisions", "Decisions: records of two options, dollars and CO2 each, every table read"],
  // the waits page is left out: session 188 keeps it linked for nobody (tests/test_session188_waits.py)
  ["/internal/findings", "Scanner drafts"],
  ["/internal/holds", "Held figures that show"],
  ["/internal/siting-gaps", "All grids: the cells not held"],
  ["/internal/health", "Scheduled jobs"],
  ["/internal/costs", "Costs"],
  ["/internal/usage", "Usage"],
  ["/internal/ask", "Ask: spend"],
  ["/internal/open", "Internal view: open"],
  ["/internal/lock", "Internal view: lock"],
];

export default async function InternalPages() {
  if (!(await internalRequest())) notFound();
  return (
    <Brand noUsage>
    <div className="max-w-3xl" data-internal-pages={PAGES.length}>

      <h1 className="mb-1 text-3xl">Internal pages</h1>
      <p className="mt-1 text-sm text-muted">Each page answers only to the internal view. None has a menu link.</p>
      <ul className="mt-4 divide-y divide-rule border-y border-rule">
        {PAGES.map(([href, words]) => (
          <li key={href} className="py-2 text-sm">
            <Link className="underline" href={href} prefetch={false}>{href}</Link>
            <span className="text-muted">: {words}</span>
          </li>
        ))}
      </ul>
    </div>
    </Brand>
  );
}
