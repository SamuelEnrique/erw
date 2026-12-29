import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { Section } from "@/components/Section";
import site from "@/data/site.json";
import { DOCS } from "@/lib/markdown";
import { publicText } from "@/lib/publicwords";  // session 30058: an import-free module (test 408)
import { sourceLicense } from "./sourceLicense";
import { registryListed } from "@/lib/toolheld";  // chain 800: its own module (test 408: /terms reads no live set); session 13516 (LB35): the one rule with /data
import { fullView } from "@/lib/fullview";   // chain 800, session 13012 (P8): the internal view's form alone (lib/fullpaths.ts)
import { repoHref } from "@/lib/repolinks";
import { NEVER } from "@/lib/reviewer";  // an import-free module (test 408)

// Chain 805, session 13512 (laptop audit LB7): a report's link to a method note the site shuts to a reviewer (NEVER on
// /data/methods/<slug>) is not drawn; the report is printed as words.
function shutNote(url: string): boolean {
  const m = /\/docs\/methods\/([^/#?]+)\.md/.exec(url);
  return !!m && NEVER.test(`/data/methods/${m[1]}`);
}

export const metadata: Metadata = { title: "Terms" };

// Session 21, ruling 11: data licensing per source (warehouse/metadata/sources.csv), what the site stores
// about subscribers, that Ask questions are logged without identity, and what the site is and is not.
// Session 177: the daily count of questions per address (in place since session 128) is said, and a section on the
// usage counts and cookies points to /privacy.
export default function Terms() {
  const news = DOCS.sources.filter((s) => s.report.startsWith("news stories"));
  // session 12410 (window 1's reviewer walk): the battery tool's own source (erw:battery_stack) is not listed (lib/about.ts)
  // chain 805, session 13512 (laptop audit LB7, LB10): nor a battery, storage or shoulder-hours source, nor the seller's
  // (lib/toolheld.ts heldRegistryRow); session 13516 (LB35): nor the ERW's own model usage, by the one rule /data reads
  // (lib/toolheld.ts registryListed), so that the two pages count the same rows
  const data = DOCS.sources.filter(registryListed).sort((a, b) => a.publisher.localeCompare(b.publisher) || a.source.localeCompare(b.source))
    .map((s) => ({ ...s, report: publicText(s.report) }));  // session 30058: no session number in a report's words
  // session 12410 (window 3's hostile read P3): the license printed is the publisher's verdict where it asks for permission
  const verdicts = DOCS.license_verdicts ?? [];
  // chain 800, session 13012 (Samuel's word of 5 December 2026, P8: no repository link in a reviewer's view): the page is
  // built without the repository's links (a derived table's report goes to its method note on this site, or is unlinked)
  // and without the line naming the repository; the internal view's form keeps both (lib/fullpaths.ts)
  const full = fullView();
  const reportHref = (u: string | null | undefined) => (u ? (full ? u : repoHref(u)) : null);
  return (
    <Brand>
    <article className="max-w-4xl">
      <h1 className="mb-4 font-serif text-3xl text-accent">Terms</h1>
      {/* chain 805 (session 12405, part C 3): five lines in summary, each the restatement of a sentence below (named beside
          it); the terms that follow are unchanged. For Samuel's read: docs/reviews/scv-2026-12-04/window2.md */}
      <section aria-label="In summary" className="mb-8 border-l-2 border-accent bg-paper px-4 py-3" data-terms-summary="5">
        <h2 className="mb-2 text-sm font-semibold">In summary</h2>
        <ol className="max-w-[68ch] list-decimal space-y-1 pl-5 font-serif text-lg leading-snug">
          {/* the paragraph under the title */}
          <li>The ERW is a Stanford student research project, and nothing on this site is investment advice.</li>
          {/* the same paragraph */}
          <li>Some tables are shown as their sources publish them, some are computed by the ERW, and some text is written by a model; any of it may contain errors or gaps, and none comes with a warranty.</li>
          {/* Data licensing, per source */}
          <li>A table is shown only when all of its sources allow republication; the others stay in the warehouse.</li>
          {/* Subscribers; Questions sent from Research */}
          <li>An email address left here is used only for what it was left for, and no visitor is shown it.</li>
          {/* Questions asked on Ask; Usage counts and cookies */}
          <li>Questions on Ask are logged without identity, and the site sets no tracking cookies.</li>
        </ol>
      </section>
      {/* session 12410 (window 3's hostile read P11): not every table is shown as its source publishes it; the words of
          /about (app/about/page.tsx, data-about-kinds) say which kinds there are */}
      <p className="mb-6 max-w-[68ch] text-sm" data-terms-kinds="1">
        The ERW is a Stanford student research project. Nothing on this site is investment advice. A table taken from a
        source is shown as its source publishes it; other tables are computed by the ERW from other tables, or hold
        fields a model read from filings or news, and each table says which. The answers on Ask and the reports of
        Thesis Builder are written by a Claude model. All of it may contain errors or gaps, and comes with no warranty.
      </p>

      <Section title="Data licensing, per source" id="licensing">
        <p className="mb-3 max-w-[68ch] text-sm">
          Every table carries a license from its sources: <strong>public</strong> when all of its sources allow republication, <strong>internal</strong>{" "}
          when any source allows internal use only. Internal tables stay in the warehouse and never appear on this site; a table the ERW derives
          from others takes the most restrictive license among them. A source is marked <strong>license needed</strong> when
          its publisher&apos;s own terms ask for written permission that is not yet recorded
          (<code className="font-mono">warehouse/metadata/license_verdicts.csv</code>): the site does not show its figures
          until that permission is recorded. The {data.length} data sources this site lists from the registry
          (<code className="font-mono">warehouse/metadata/sources.csv</code>), the ERW&apos;s own derived tables among
          them; the news outlets are counted below.
        </p>
        {/* session 30039 (row C990-29): the whole list stood open between the terms and the privacy part */}
        <details data-terms-sources={data.length}>
        <summary className="cursor-pointer text-sm underline decoration-rule underline-offset-2">Every source: its publisher, its report and its license ({data.length})</summary>
        <div className="mt-2 overflow-x-auto">
          <table className="w-full border-collapse text-sm">
            <thead>
              <tr className="border-b border-rule text-left text-xs text-muted">
                <th className="py-1 pr-3 font-normal">Publisher</th>
                <th className="py-1 pr-3 font-normal">Report</th>
                <th className="py-1 pr-3 font-normal">License</th>
              </tr>
            </thead>
            <tbody>
              {data.map((s) => (
                <tr key={s.source} className="border-b border-rule/60 align-top">
                  <td className="py-1 pr-3">{s.publisher}</td>
                  <td className="py-1 pr-3">{s.report_url && !shutNote(s.report_url) ? (reportHref(s.report_url) ? <Link gate="plain" prefetch={false} href={reportHref(s.report_url)!}>{s.report}</Link> : s.report) : s.report}</td>
                  <td className="py-1 pr-3">{sourceLicense(s, verdicts)}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        </details>
        <p className="mt-3 max-w-[68ch] text-sm">
          News: {news.length} outlets. Their titles and summaries are kept only for scoring and linking and are licensed internal: this site shows
          the ERW&apos;s own headlines and reasons, and links to each story at its outlet.
        </p>
        {/* chain 1010 (LIB-14, the owner's sentence, for his ruling): the licenses above are the sources'; the ERW's own
            work has none yet (the repository holds no license file; the package's metadata says it is not yet chosen) */}
        <p className="mt-3 max-w-[68ch] text-sm" data-terms-own-license="1">
          ERW&apos;s own code and the tables ERW computes have no license yet. You may read and check them. To reuse them, write to us.
        </p>
      </Section>

      <Section title="Subscribers" id="subscribers">
        <p className="max-w-[68ch] text-sm">
          The <Link href="/subscribe">email sign-up</Link> stores the address, which emails were chosen (the daily digest, the Energy Roundup,
          or both), the topics chosen for the top stories, the time it was added, and the times it was confirmed or unsubscribed, in the
          ERW&apos;s Supabase database. The public site can add an address but cannot read one back; only the warehouse&apos;s own service key can.
          Nothing is sent to an address until it confirms through the signed link in its confirmation email (double opt-in), and every email
          carries a signed one-click unsubscribe link; an address that unsubscribes is kept on a suppression list so that it is never emailed
          again, and is removed on request.
        </p>
      </Section>

      <Section title="Questions asked on Ask" id="ask">
        <p className="max-w-[68ch] text-sm">
          Each question asked on <Link href="/ask">Ask</Link> is logged without identity: the time, the question and whether it was answered. The
          requester&apos;s IP address is held in the server&apos;s memory only to enforce the limit of questions per hour, and is never logged or stored.
          To count the questions one address asks in a day, the database keeps a keyed code of the address for that day only: it cannot be
          turned back into an address without the server&apos;s secret, and is another value the next day.
          Questions are answered by a Claude model from Anthropic, which receives the question and the warehouse&apos;s data.
        </p>
      </Section>

      {/* session 351 (the owner's ruling of 20 October 2026): the email a reader leaves with a question on Research, and who answers it */}
      <Section title="Questions sent from Research" id="research">
        <p className="max-w-[68ch] text-sm" data-terms-research="1">
          A question sent with the form on <Link href="/research">Research</Link> stores the question, the tables it names, the email address left for
          the answer and the time it was sent, as one row of the ERW&apos;s Supabase database. The address is used to send the answer and for nothing
          else, and no visitor is shown it. Samuel Enrique, who runs the ERW, reads each question and answers it by email within a week; an answer is
          not a promise of an analysis.
        </p>
      </Section>

      {/* session 12410 (window 3's hostile read P9): the services the code calls besides the database, each as the code
          shows it: Resend (app/api/subscribe/route.ts, warehouse/news/email_digest.py), GitHub (.github/workflows/,
          thesis.yml dispatched by migration 024), Anthropic (lib/chat/ask.ts, warehouse/thesis/build.py, warehouse/news/) */}
      <Section title="Other parties" id="others">
        <ul className="max-w-[68ch] list-disc space-y-1 pl-5 text-sm" data-terms-others="3">
          <li>Resend sends the site&apos;s emails, the sign-up confirmation, the daily digest and the Energy Roundup, so it receives each subscriber&apos;s address.</li>
          <li>GitHub holds the ERW&apos;s code and runs scheduled jobs, the daily data run among them, and each report asked for on Thesis Builder.</li>
          <li>Anthropic&apos;s Claude API answers the questions on Ask, writes the Thesis Builder reports and scores the news, and receives the text of each.</li>
        </ul>
      </Section>

      <Section title="Usage counts and cookies" id="usage">
        <p className="max-w-[68ch] text-sm">
          This site sets no tracking cookies. It counts how its tools are used with no cookie and no personal data: the page&apos;s path, the
          tool, one of four events (a tool opened, an input changed, a scenario compared, a download), the day, and a code that stands for
          one browser for that one day and cannot be matched with any other day. The IP address, the user agent, the referring page and
          what you type are never recorded, and a browser that sends Do Not Track or Global Privacy Control is not counted. The two
          cookies the site can set are for people reviewing it, after they open the internal view. All of it, exactly:{" "}
          <Link href="/privacy">Privacy</Link>.
        </p>
      </Section>

      {full ? (
        <p className="mt-6 max-w-[68ch] text-sm text-muted">
          Code, data standard and session logs: <a href={site.repository}>{site.repository.replace("https://", "")}</a>.
        </p>
      ) : null}
    </article>
    </Brand>
  );
}
