// Chain 800, session 14000 (Samuel's word of 5 December 2026, 17:45 PST): the counts on /start, /about and /data, one part.
// They lead with the whole warehouse as STATUS.md has it today: its tables and rows, and how many of each are public,
// read from the generated file at build (scripts/build-content.mjs warehouseStatus; warehouse/metadata/build_status.py
// writes STATUS.md from coverage.csv), never typed. Then, smaller, what the site's tools read: the tables with public rows
// on the live catalogue and their rows (lib/about.ts counts, unchanged). Samuel pitched "200M+ rows": the first figure is
// the warehouse's own count, so the page never contradicts it. A file not read says so; no figure is invented.
import type { ReactNode } from "react";

// Chain 1010, LIB-07: "Public" is the tables whose verdict is public (STATUS.md counts it so since that item). The tables
// flagged public that wait for a publisher are `waiting` (absent in a status file written before), and the part says how
// many there are, counted by the status file's builder, never typed.
export type WarehouseStatus = { generated: string; all: { tables: number; rows: number }; public: { tables: number; rows: number };
  waiting?: { tables: number; rows: number; unread: number } };

export type WarehouseCountsProps = {
  /** DOCS.warehouse_status: null or absent when STATUS.md could not be read */
  status: WarehouseStatus | null | undefined;
  /** what the site's tools read (lib/about.ts counts): null when the live catalogue was not read */
  site: { tables: number; rows: number; publishers?: number; reports?: number } | null;
  /** the link to every table and source, under the counts */
  more?: ReactNode;
  /** "lg" on /start and /about, where the counts lead; "sm" on /data, beside its table list */
  size?: "lg" | "sm";
};

const n = (x: number) => x.toLocaleString("en-US");

export function WarehouseCounts({ status, site, more, size = "lg" }: WarehouseCountsProps) {
  const big = size === "lg" ? "text-[34px] sm:text-[44px]" : "text-[26px] sm:text-[30px]";
  return (
    <div data-look="warehouse-counts" data-warehouse-counts="1">
      {status ? (
        <dl className="m-0 flex flex-wrap items-end gap-x-10 gap-y-3">
          <div className="flex flex-col" data-warehouse-count="rows">
            <dt className="text-xs text-muted">Rows in the warehouse</dt>
            <dd className={`m-0 font-serif ${big} font-semibold leading-none text-accent tabular-nums`}>{n(status.all.rows)}</dd>
          </div>
          <div className="flex flex-col" data-warehouse-count="tables">
            <dt className="text-xs text-muted">Tables</dt>
            <dd className="m-0 font-mono text-[22px] leading-tight text-ink tabular-nums">{n(status.all.tables)}</dd>
          </div>
          <div className="flex flex-col" data-warehouse-count="public">
            <dt className="text-xs text-muted">Public</dt>
            <dd className="m-0 font-mono text-[22px] leading-tight text-ink tabular-nums">{n(status.public.tables)} <span className="font-sans text-sm text-muted">tables,</span> {n(status.public.rows)} <span className="font-sans text-sm text-muted">rows</span></dd>
          </div>
        </dl>
      ) : (
        <p className="m-0 text-sm" data-warehouse-count="none">The warehouse&apos;s status file was not read for this build, so its counts are not shown.</p>
      )}
      {status?.waiting && status.waiting.tables > 0 ? (
        <p className="mb-0 mt-2 max-w-[68ch] text-sm text-ink" data-warehouse-count="waiting">
          <span className="tabular-nums">{n(status.waiting.tables)}</span> more wait for a publisher&apos;s permission and are not shown{status.waiting.unread > 0
            ? <> (<span className="tabular-nums">{n(status.waiting.unread)}</span> of them for the publisher&apos;s terms to be read)</> : null}.
        </p>
      ) : null}
      <p className="mb-0 mt-3 max-w-[68ch] text-sm text-ink" data-site-counts="1">
        {site ? (
          <>The site&apos;s tools read <span className="tabular-nums" data-site-count="tables">{n(site.tables)}</span> tables with public rows,{" "}
            <span className="tabular-nums" data-site-count="rows">{n(site.rows)}</span> rows{site.publishers !== undefined && site.reports !== undefined ? <>, from{" "}
            <span className="tabular-nums" data-site-count="publishers">{n(site.publishers)}</span> publishers and{" "}
            <span className="tabular-nums" data-site-count="reports">{n(site.reports)}</span> source reports</> : null}.</>
        ) : <>The site&apos;s live catalogue was not read just now, so what its tools read is not counted.</>}
        {more ? <> {more}</> : null}
      </p>
      {status ? (
        <p className="mb-0 mt-1 max-w-[68ch] text-xs text-muted" data-source="1">
          Source: the warehouse&apos;s status file (STATUS.md), generated {status.generated} from its coverage list; the site&apos;s
          counts from its live catalogue.
        </p>
      ) : null}
    </div>
  );
}
