// Energy Research Warehouse (ERW) site, session 328 (roadmap v3 of 13 October 2026: every other page finished to the
// five tools' standard, lighter): the downloads of a page's public tables. Each ERW table the page reads, as the live
// set's CSV (/api/download, session 21) with a Python and a Stata reader of that same CSV (?as=py, ?as=do), and since session
// 535 an R reader in base R (?as=r): a reader
// fetches the file, keeps its "#" provenance lines and loads the rows as they are, so every number the page shows from
// that table is in what it loads. A table held for a license, or not in the live set, says so, as /data says it; a
// name that is not a public ERW table is left out. A failed catalogue read sends the reader to /data.
import { SiteLink as Link } from "@/components/SiteLink";
import { catalogue } from "@/lib/data";
import { licenseNeeded } from "@/lib/license";
import { attempt } from "@/lib/supabase";
import type { ReactNode } from "react";
import site from "@/data/site.json";

// Session 11410 (the grid views' second audit, finding 1): a page whose tables are in neither the live set nor Redivis
// (/congestion and /conditions: first written after Redivis version 1 was prepared, so warehouse/redivis/release_v1.py
// holds them out) passes `missing`, its own words for where its figures can be had, in place of the line that sends a
// reader to Redivis or to /data, neither of which holds them. Once a table is in the catalogue the list below is drawn.
export async function TableDownloads({ tables, missing }: { tables: string[]; missing?: ReactNode }) {
  const cat = await attempt(catalogue);
  const live = new Map(cat.ok ? cat.data.map((r) => [r.table_name, r.in_live_set]) : []);
  const shown = Array.from(new Set(tables)).filter((t) => live.has(t));
  const own = Boolean(missing) && !shown.length;
  return (
    <p className="mt-3 text-xs leading-relaxed text-muted" data-downloads={cat.ok ? shown.length : "unread"}>
      Download the tables:{" "}
      {own ? (
        <span data-not-held="nowhere">{missing}</span>
      ) : <>
      {!cat.ok ? (
        <>every public table is on <Link href="/data">Data and methods</Link></>
      ) : !shown.length ? (
        // session 333: a page none of whose tables is in the site's live catalogue (held for review, or public in the
        // warehouse and not loaded: /supply's) is not sent to /data, which lists none of them either
        <span data-not-held="catalogue">this page&apos;s tables are not in the site&apos;s live set; every table is on <a href={site.redivis.url}>Redivis</a> (version 1 pending release)</span>
      ) : (
        shown.map((t, i) => (
          <span key={t} data-download-table={t}>
            {i ? "; " : ""}
            <code className="font-mono">{t}</code>{" "}
            {licenseNeeded(t) ? (
              <span data-not-held="license">held: license needed</span>
            ) : live.get(t) === "yes" ? (
              <>
                <a href={`/api/download?table=${t}`} download data-download="csv">CSV</a>,{" "}
                <a href={`/api/download?table=${t}&as=py`} download data-download="python">Python</a>,{" "}
                <a href={`/api/download?table=${t}&as=do`} download data-download="stata">Stata</a>,{" "}
                <a href={`/api/download?table=${t}&as=r`} download data-download="r">R</a>
              </>
            ) : (
              <a href={site.redivis.url} data-not-held="live-set" title="Not in the site's live set: on Redivis, version 1 pending release">on Redivis</a>
            )}
          </span>
        ))
      )}
      </>}
      .
    </p>
  );
}
