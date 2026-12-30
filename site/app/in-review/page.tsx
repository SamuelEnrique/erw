import type { Metadata } from "next";
import { cookies } from "next/headers";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { GROUPS, PAGES, type Page } from "@/lib/pages";
import { RELEASE } from "@/lib/release";
import { REVIEWER_COOKIE, reviewerMay, reviewerOf } from "@/lib/reviewer";
import { ToolSection } from "@/components/tool/ToolPage";

// Session 67: what a visitor sees at the address of a tool in review (the proxy rewrites the request here and passes
// the address asked for). Short, not indexed, with links to the tools that are open.
//
// Session 12210 (chain 800, hostile read item 10, Samuel's word of 4 December 2026: "the in-review page's heading
// generic"): the heading is one line for every address. Until 12210 it was the name lib/pages.ts gives the address or
// its nearest parent, else the address itself, so a reviewer who opened a closed tool read its name as a heading ("What
// a battery earns", "Home battery game": row P6), and a made-up address or a token was printed on the domain as a
// heading (row P7). The address the proxy passes (?path=) is no longer read at all. The page is rendered for each
// request, so the reviewer's cookie is read here, on the server: a reviewer is offered no open page the reviewer link
// does not open (the demos, by lib/reviewer.ts NEVER).
export const metadata: Metadata = { title: "In review", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";

const GROUPED_ABOVE = 8;

export default async function InReview() {
  const reviewer = (await reviewerOf((await cookies()).get(REVIEWER_COOKIE)?.value, process.env, new Date())) !== null;
  const live = PAGES.filter((p) => RELEASE[p.href] === "live" && (!reviewer || reviewerMay(p.href)));
  // session 30040 (row C990-37): once more than a few tools are open the list stands under the menu's own groups; about 35
  // stood in one column. A word for the owner ("Internal.") is not a visitor's
  const entry = (p: Page) => <li key={p.href}><Link href={p.href}>{p.label}</Link><span className="text-muted">: {p.line.replace(/^Internal\.\s*/, "")}</span></li>;
  const groups = GROUPS.map((g) => ({ label: g.label, pages: [...g.pages, ...(g.sub?.pages ?? [])].filter((p) => live.includes(p)) })).filter((g) => g.pages.length);
  return (
    <Brand>
    <div data-in-review="1" className="max-w-2xl">
      <h1 className="mb-2 font-serif text-3xl text-accent">In review</h1>
      <p className="mb-6 text-base">This tool is in review and will open when it is approved.</p>
      {/* session 241b: the list is a section of the shared frame (components/tool/ToolPage.tsx), with the brand's light
          rule above its title; the title and the sentence above keep their own lines, since the shared header's rule
          would stand right over that one. The words are as they were */}
      <ToolSection title="Open now">
      <ul className="space-y-2 text-sm">
        <li><Link href="/">Home</Link></li>
        {live.length > GROUPED_ABOVE ? null : live.map(entry)}
      </ul>
      {live.length > GROUPED_ABOVE ? groups.map((g) => (
        <div key={g.label} data-open-group={g.label}>
          <h3 className="mb-1 mt-5 font-serif text-lg">{g.label}</h3>
          <ul className="space-y-2 text-sm">{g.pages.map(entry)}</ul>
        </div>
      )) : null}
      </ToolSection>
    </div>
    </Brand>
  );
}
