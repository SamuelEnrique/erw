import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { NoData } from "@/components/NoData";
import { Tip } from "@/components/tool/ToolPage";
import { BeforeAfter } from "@/components/about/BeforeAfter";
import { Fold } from "@/components/look";
import { OpenFoldOnHash } from "@/components/tool/OpenFoldOnHash";
import { LineageMap } from "@/components/about/LineageMap";
import { counts, lineage } from "@/lib/about";
import { catalogue } from "@/lib/data";
import { DOCS } from "@/lib/markdown";
import { WarehouseCounts } from "@/components/look";   // session 14000: the whole warehouse's counts lead
import { GLOSSARY, glossaryId } from "@/lib/glossary";
import { PAGES } from "@/lib/pages";
import { attempt } from "@/lib/supabase";

export const revalidate = 3600;
export const metadata: Metadata = { title: { absolute: "About the Energy Research Warehouse" } };

// Chain 805 (session 12405, part C 1): the About page rewritten in the order Samuel set, "an about me page but for the
// ERW": what the ERW is, in his line of 16 November word for word; the data architecture (his words of 23 November), as
// the sources standardized into one shape and the context layer every tool draws on, shown by live counts, one before
// and after and a lineage map, all computed (lib/about.ts, components/about/); how data gets in; where the design comes
// from; who is behind it. Internal methods and "not held" notes stay off the page (his ruling of 6 October 2026); no
// battery tool is named. The page as it stood until here is kept, unrouted, in app/_retired/about-original.

const STEPS = [
  { n: 1, title: "Read", line: "The ERW reads the publisher's own file and keeps a copy exactly as received." },
  { n: 2, title: "Reshape", line: "Its rows become one of three shapes, in UTC and standard units." },
  { n: 3, title: "Check", line: "Every table is checked by code. One that fails is not published." },
  { n: 4, title: "Record", line: "Each table names its source report, the time it was read and its license." },
  { n: 5, title: "Serve", line: "The table is loaded for the tools and kept for a numbered release." },
];

export default async function About() {
  const cat = await attempt(catalogue);
  const c = cat.ok ? counts(cat.data, DOCS.sources) : null;
  const map = cat.ok ? lineage(PAGES, cat.data) : null;
  const n = (x: number) => x.toLocaleString("en-US");
  return (
    <Brand>
      {/* chain 800 (session 13050, look B, Samuel's choice of 5 December 2026): the bordered frame goes, so the page is not
          boxes within a box; data-about stays */}
      <article className="py-6 text-ink" data-about="1">
        {/* session 14000 (look B, the mockup "About"): the title in ink at 38 px with the views at its right (About, Data
            and methods, Terms), and Samuel's line under it in the body face at 17 px, as the mockup sets its lead
            sentence, in place of a second serif headline */}
        <header className="border-b border-rule pb-5">
          <div className="flex flex-wrap items-baseline justify-between gap-x-8 gap-y-3">
            <h1 className="m-0 font-serif text-[32px] font-semibold leading-tight text-ink sm:text-[38px]">About the ERW</h1>
            <nav aria-label="Views" className="flex flex-wrap items-baseline gap-x-6 gap-y-1 text-[15px]" data-about-views="1">
              <span aria-current="page" className="border-b-2 border-accent pb-0.5 font-semibold text-ink">About</span>
              <Link href="/data">Data and methods</Link>
              <Link href="/terms">Terms</Link>
            </nav>
          </div>
          <p className="mb-0 mt-3 max-w-[68ch] text-[17px] leading-normal" data-about-line="1">
            The Energy Research Warehouse is a new live, harmonized reservoir of energy data built at Stanford&apos;s GSE,
            Doerr, and Engineering schools.
          </p>
        </header>

        <section className="mt-8" aria-labelledby="architecture">
          <h2 id="architecture" className="font-serif text-2xl">The data architecture</h2>
          <p className="mt-2 max-w-[68ch] leading-relaxed">
            Two things. Every source is standardized and consolidated into one shape. And one context layer: the tools
            below read the same tables, never a copy of their own.
          </p>

          {/* session 14000 (Samuel's word of 5 December 2026): the whole warehouse leads, as STATUS.md has it (tables, rows,
              and how many of each are public; components/look/WarehouseCounts.tsx), then the site's own counts below */}
          {/* the site's four counts (session 13050's line) are the part's second line, the same expressions; data-about-counts stays */}
          <div className="mt-5" data-about-counts="1">
            <WarehouseCounts status={DOCS.warehouse_status} site={c ? { tables: c.tables, rows: c.rows, publishers: c.publishers, reports: c.reports } : null} />
          </div>
          {!c ? <NoData what="the live catalogue" reason={cat.ok ? "" : cat.reason} /> : null}
          {/* session 13050 (look B) drew the four counts as one line in ink here; session 14000 moved it into the part above */}
          {c ? (
            <p className="mt-2 text-xs">
              Counted from the site&apos;s catalogue{c.newest ? `; last updated ${new Date(c.newest).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" })}` : ""}.
              <Tip label="the counts" id="about-counts">A table is counted when some of its rows may be republished; rows a publisher has not cleared are held, and a table whose every row is held is not counted. Rows counts every row of those tables, held rows and rows older than the site shows included. Publishers and reports are the outside ones these tables are read from, each publisher once; the ERW's own derivations and research, the grids whose rows are held and news outlets are left out.</Tip>
            </p>
          ) : null}

          <h3 className="mt-8 font-serif text-xl">One shape</h3>
          <p className="mb-4 mt-1 max-w-[68ch] leading-relaxed">
            The real-time price at a trading hub, as three grids publish it and as one table holds it.
          </p>
          <BeforeAfter />

          <h3 className="mt-8 font-serif text-xl">One context layer</h3>
          <p className="mb-4 mt-1 max-w-[68ch] leading-relaxed">
            Choose a tool to see the tables it reads, or a table to see every tool that reads it.
          </p>
          {/* session 14000 (a cold read: the map's two tools read against "five tools" on /start): how the other three read */}
          <p className="mb-4 mt-[-8px] max-w-[68ch] text-sm leading-relaxed text-muted" data-about-other-tools="1">
            Two tools name the tables they read, shown here. Ask queries the public tables a question needs, each Research finding
            names its own table, and Thesis Builder charts EIA series from the warehouse.
          </p>
          {map ? <LineageMap data={map} /> : <NoData what="the lineage map" reason={cat.ok ? "" : cat.reason} />}
        </section>

        <section className="mt-10" aria-labelledby="gets-in">
          <h2 id="gets-in" className="font-serif text-2xl">How data gets in</h2>
          {/* session 13050 (look B): one numbered list in ink, the verb in weight, in place of five columns each under a
              cardinal rule; the words are window 2's */}
          {/* session 14000 (look B, the mockup "About"): the five steps ruled between rows under one ink rule, the
              numbered verb in a column of its own and the line beside it, the same words */}
          <ol className="m-0 mt-3 max-w-[68ch] list-none border-t border-ink p-0 text-sm leading-normal" data-about-steps={STEPS.length}>
            {STEPS.map((s) => (
              <li key={s.n} className="flex gap-4 border-b border-rule py-2.5" data-about-step={s.n}>
                <span className="w-24 shrink-0 font-semibold">{s.n}. {s.title}</span><span>{s.line}</span>
              </li>
            ))}
          </ol>
          {c ? (
            <p className="mt-4 max-w-[68ch] text-sm leading-relaxed" data-about-kinds="1">
              Of the {n(c.tables)} tables, {n(c.derived)} are computed by the ERW from other tables and {n(c.modelRead)} hold
              fields a model read from filings or news. Each table says which.
            </p>
          ) : null}
          <p className="mt-4 max-w-[68ch] text-sm leading-relaxed">
            A row is shown only when its publisher allows republication.
            <Tip label="licenses" id="about-license">A table computed from other tables takes the most restrictive license among them. The license of every table and every source is listed on the data page and in the terms.</Tip>
            {" "}<Link href="/data">Every table and source</Link>.
          </p>
        </section>

        {/* session 14000 (look B, the mockup "About"): who builds it and where its design comes from, one section under
            the mockup's heading, the names first; the words of both as they were. The old anchor #origin still lands
            here */}
        <section className="mt-10" aria-labelledby="who" id="origin">
          <h2 id="who" className="font-serif text-2xl">Who builds it</h2>
          <p className="mt-2 max-w-[68ch] leading-relaxed" data-about-who="1">
            Samuel Enrique Camacho, with Ben Domingue and Khalid Osman.
          </p>
          <p className="mt-2 max-w-[68ch] leading-relaxed">
            The ERW is built on the design of the{" "}
            <a href="https://github.com/ben-domingue/irw">Item Response Warehouse</a>, made at Stanford&apos;s Graduate
            School of Education. Its owner allowed the ERW to copy its infrastructure and documents.
          </p>
        </section>

        {/* the acronyms every page's Term links to (components/Term.tsx: /about#<id>), and the anchor the digests' and
            the Roundup's "How this is made" link names (warehouse/news): both kept, so no link elsewhere breaks */}
        {/* session 14000 (look B, the mockup "About"): the glossary folds under the mockup's row "Words this site uses",
            closed; a link to /about#<word> or #glossary opens it (components/tool/OpenFoldOnHash.tsx). The
            Digest's anchor stays open below it */}
        <section className="mt-10" aria-label="Words used on this site">
          <OpenFoldOnHash />
          <Fold label="Words this site uses" id="glossary-fold">
            <span id="glossary" />
            <dl className="mt-1 grid max-w-[76ch] grid-cols-[auto_1fr] gap-x-4 gap-y-1 text-sm">
              {Object.entries(GLOSSARY).map(([t, d]) => (
                <div key={t} id={glossaryId(t)} className="contents">
                  <dt className="font-mono">{t}</dt>
                  <dd>{d}</dd>
                </div>
              ))}
            </dl>
          </Fold>
          <p id="digest" className="mt-4 text-sm">
            How the Digest and the Roundup are made: <Link href="/data/methods/periodicals">their method</Link>.
          </p>
        </section>
      </article>
    </Brand>
  );
}
