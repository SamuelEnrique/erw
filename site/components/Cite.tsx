import type { ReactNode } from "react";
import { SiteLink as Link } from "@/components/SiteLink";  // session 46: no prefetch on /severance/lease
import { Tip } from "@/components/tool/ToolPage";
import { catalogue } from "@/lib/data";
import { attempt } from "@/lib/supabase";
import { TIER_LABEL, TIER_TITLE, isModelExtracted } from "@/lib/tiers";

// Supabase tables that are not ERW tables (they have no row in the coverage table)
const LIVE_ONLY: Record<string, string> = {
  latest_prices: "warehouse/connectors/latest_prices.py, every 15 minutes",
  catalogue: "warehouse/metadata/coverage.csv",
};

// The citation under every chart and table: the ERW tables it reads and, from the
// catalogue, the source report behind each. Session 28: a table whose provenance tier is
// model_extracted carries a short label, so a reader can tell a model's reading from a source. Session 71: while /data is
// in review (lib/release.ts) a visitor sees each table name as plain text, with no "in review" label.
// Session 13070 (chain 800, laptop audit LA8): `tip`, when given, puts a method sentence in a hover tip after the source
// line (components/tool/ToolPage.tsx Tip), in place of grey words printed after it; no page without it changes.
/** Session 30035 (row C990-42): a table of several grids names every grid's report ("ercot:NP4-190-CD;spp:DA-LMP-SL"); a
 *  page of one grid passes its prefix and names that grid's own. A list with none of the grid's reports is left whole. */
const reportsOf = (reports: string, grid?: string) => {
  const mine = grid ? reports.split(";").filter((x) => x.trim().startsWith(`${grid}:`)) : [];
  return mine.length ? mine.join(";") : reports;
};

export async function Cite({ tables, note, tip, grid }: { tables: string[]; note?: string; tip?: { id: string; label: string; words: ReactNode }; grid?: string }) {
  const cat = await attempt(catalogue);
  const byName = new Map(cat.ok ? cat.data.map((r) => [r.table_name, r]) : []);
  const uniq = Array.from(new Set(tables));
  return (
    <p className="mt-2 text-xs text-muted">
      Source:{" "}
      {uniq.map((t, i) => {
        const r = byName.get(t);
        return (
          <span key={t}>
            {i > 0 ? "; " : ""}
            {LIVE_ONLY[t] ? (
              <>
                Supabase table <code className="font-mono">{t}</code> ({LIVE_ONLY[t]})
              </>
            ) : (
              <>
                ERW table{" "}
                <Link href={`/data#${t}`} className="font-mono" gate="plain">
                  {t}
                </Link>
                {isModelExtracted(r?.tier) ? (
                  <Link href="/data/standard" title={TIER_TITLE.model_extracted} className="ml-1 border border-rule px-1 font-sans not-italic" gate="plain">
                    {TIER_LABEL.model_extracted}
                  </Link>
                ) : null}
                {r?.source_report ? (
                  <>
                    {" "}
                    (source report <code className="font-mono">{reportsOf(r.source_report, grid)}</code>)
                  </>
                ) : null}
              </>
            )}
          </span>
        );
      })}
      {note ? <>. {note}</> : null}.
      {tip ? <Tip label={tip.label} id={tip.id}>{tip.words}</Tip> : null}
    </p>
  );
}
