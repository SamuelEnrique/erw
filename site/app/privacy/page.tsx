import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { Section } from "@/components/Section";

import { EXPIRES, LABELS, REVIEWER_COOKIE } from "@/lib/reviewer";

export const metadata: Metadata = { title: "Privacy" };

// Chain 800, hostile read P1 and P2, Samuel's word of 4 December 2026: the page said two cookies exist and that nobody
// can be followed from day to day, while a reviewer link (/r/<token>, site/proxy.ts) sets a third cookie, erw_reviewer,
// and each visit made with it is counted under the link's label (site/app/api/usage/route.ts); the daily totals are kept
// 730 days (erw_private.usage_rollover, migration 028). The cookie's name, its last day and the labels are read from
// site/lib/reviewer.ts, never typed; tests/test_session12210_words.py holds the two years to the migration.
const REVIEWER_END = new Date(EXPIRES).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
const FIRST_LABEL = LABELS[0], LAST_LABEL = LABELS[LABELS.length - 1];

// Session 177: what the site records about a visit and what it does not. Every sentence here is checked against the
// code by tests/test_session177.py (the cookie names, the storage keys, the four events); the derivation of the daily
// hash is the method note docs/methods/usage_counts.md.
export default function Privacy() {
  return (
    <Brand>
    <article className="max-w-3xl" data-privacy="1">
      <h1 className="mb-2 text-3xl">Privacy</h1>
      <p className="mb-6 text-sm">
        This site sets no tracking cookies, runs no advertising or analytics service, and keeps no profile of anyone. It counts how its
        tools are used, in a way that cannot follow a person; the one exception is a visit made with a reviewer link, below. This page says exactly what is recorded.
        It last changed on <span data-privacy-changed="2026-12-22">22 December 2026</span>.
      </p>

      <Section title="Usage counts" id="usage">
        <p className="mb-3 text-sm">When a page of this site is used, the site records one line with five things and nothing else:</p>
        <ul className="mb-3 list-disc space-y-1 pl-5 text-sm">
          <li>the page&apos;s path (for example <code className="font-mono">/storage</code>), without anything after a question mark;</li>
          <li>the name of the tool on that page;</li>
          <li>one of four events: a tool was opened, an input was changed, a scenario was compared, a file was downloaded;</li>
          <li>the day (UTC);</li>
          <li>a code that stands for one browser for that one day.</li>
        </ul>
        <p className="mb-3 text-sm">
          The code is made from the visitor&apos;s IP address and the browser&apos;s user agent, scrambled twice: once by this site&apos;s server under a secret
          it alone holds, and again by the database under a random value drawn new each day. Neither the address nor the user agent is
          stored or logged by the site. When the day is over the site keeps only the day&apos;s totals (how many events, from how many browsers)
          and deletes that day&apos;s codes and its random value, so the code of one day cannot be matched with the code of another, and nobody
          can be followed from day to day by it. The day&apos;s totals are kept for two years (730 days). The database&apos;s provider keeps its own backups for a few days, which hold a copy of what the
          tables held when a backup ran.
        </p>
        <p className="mb-3 text-sm" data-privacy-reviewer="counts">
          One exception: a visit made with a reviewer link (see Cookies) is counted under that link&apos;s label, {FIRST_LABEL} to {LAST_LABEL},
          with the name of the tool, never under a name, an address or a device. Those totals are kept for two years like the others, so the
          visits made with one reviewer link can be followed from day to day, and the site&apos;s owner, who gave each link to one person,
          knows whose link each label is.
        </p>
        <p className="mb-3 text-sm">
          Never recorded: the IP address, the user agent, the page you came from, anything after a question mark in an address, what you
          type or choose in a tool, and any identifier kept in your browser other than a reviewer link&apos;s label. An input counts as changed; its name and its value are not sent.
        </p>
        <p className="mb-3 text-sm">
          If your browser sends Do Not Track or Global Privacy Control, nothing is counted at all. On the pages that say nothing you type
          is sent, only the opening of the page is counted: nothing is sent after it, whatever you do there.
        </p>
        <p className="text-sm text-muted">How the daily code is made, step by step: <Link href="/data/methods/usage_counts" gate="quiet">the usage counts method note</Link>.</p>
      </Section>

      <Section title="Cookies and browser storage" id="cookies">
        <p className="mb-3 text-sm">
          A visitor gets no cookie from this site. Three cookies exist. Two, <code className="font-mono">erw_internal</code> and{" "}
          <code className="font-mono">erw_view</code>, are set only in the browser of a person reviewing the site, after that person
          opens the internal view with a token. They last 90 days, show the pages still in review, and are not used to count or follow anyone.
        </p>
        <p className="mb-3 text-sm" data-privacy-reviewer="cookie">
          The third, <code className="font-mono">{REVIEWER_COOKIE}</code>, is set only when someone opens a reviewer link (an address
          beginning <code className="font-mono">/r/</code>) that the site&apos;s owner gave them. It holds a code that stands for the link, not
          the link itself, cannot be read by a script in the page. Every reviewer link ended on {REVIEWER_END}, and the cookies with them; a new
          one would be described here first. It was used for three things: to open the
          pages listed for review and nothing else, to count that reviewer&apos;s visits under the link&apos;s label (see Usage counts), and to
          count that reviewer&apos;s questions on Ask and reports on Thesis Builder against the limits each link has. No name is stored with it.
        </p>
        <p className="text-sm">
          The battery game keeps two things in your browser&apos;s own storage, on your device: that you have seen the tutorial, and the battery
          settings you last chose. They are never sent to the site. No other page stores anything in your browser.
        </p>
      </Section>

      <Section title="Limits on requests" id="limits">
        <p className="text-sm">
          To keep one address from flooding the question tools, the sign-up form, the game and the downloads, the site counts requests per
          address. The address itself is held only in the server&apos;s memory for the hour of the limit. What the database holds is a keyed
          code of the address for the current day, with a count: it cannot be turned back into an address without the server&apos;s secret, it is another value the next day,
          and it is deleted once it is a day old, the next time the site counts a request.
        </p>
      </Section>

      <Section title="What else the site stores" id="else">
        <ul className="list-disc space-y-1 pl-5 text-sm">
          <li><strong>Email sign-up.</strong> The address you give, what you chose to receive, and the times it was added, confirmed or unsubscribed. See <Link href="/terms">Terms</Link>.</li>
          <li><strong>Questions asked on Ask.</strong> The time, the question and whether it was answered, with nothing that identifies who asked. The question is sent to a Claude model from Anthropic to be answered.</li>
          <li><strong>The battery game.</strong> Each finished play (the day played, the moves, the score) under a random number made for that one play, and, if you choose to post a score, the nickname you type. No address and no account.</li>
          <li><strong>Thesis Builder.</strong> Each thesis you start, the report written for it and the times, stored with the run; with a review link, the link&apos;s label. The thesis is sent to a Claude model from Anthropic, on GitHub&apos;s servers, to write the report.</li>
          <li><strong>Ask for an analysis.</strong> Your question and the email address you give, stored with the request so that a person can answer you by email.</li>
        </ul>
      </Section>

      <Section title="Other parties" id="others">
        <p className="text-sm">
          The site is served by Vercel and its database is at Supabase; like any host they handle each request, IP address included, and
          keep their own operational logs under their own terms. The charts load one script file, the ECharts library, from the public
          library host cdnjs (Cloudflare), which therefore receives a request from your browser. Sign-up emails are sent through Resend. Thesis Builder&apos;s runs are
          carried out by GitHub Actions, and the thesis goes to Anthropic&apos;s Claude. Fonts are served by this site itself.
          There is no advertising network, no social media widget and no third-party analytics on any page.
        </p>
      </Section>
    </article>
    </Brand>
  );
}
