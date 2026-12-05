"use client";
// Energy Research Warehouse (ERW) site, chain 805 (session 12405): the About page's lineage map. Tools on the left,
// tables on the right; choosing a tool marks the tables it reads and lists their sources and freshness; choosing a
// table marks every tool that reads it. Built from lib/about.ts (lib/pages.ts and the live catalogue), never by hand.
import { useState } from "react";
import { SiteLink as Link } from "@/components/SiteLink";
import type { Lineage } from "@/lib/about";

const day = (iso: string | null) => (iso ? new Date(iso).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" }) : "not stated");

export function LineageMap({ data }: { data: Lineage }) {
  const [tool, setTool] = useState<string | null>(data.tools[0]?.href ?? null);
  const [table, setTable] = useState<string | null>(null);
  const t = data.tools.find((x) => x.href === tool) ?? null;
  const tb = data.tables.find((x) => x.name === table) ?? null;
  const marked = new Set(tb ? tb.tools : []);
  const lit = new Set(t && !tb ? t.tables : tb ? [tb.name] : []);
  const btn = "w-full border px-2 py-1.5 text-left text-sm min-h-9";
  return (
    <div data-lineage={`${data.tools.length}x${data.tables.length}`}>
      <div className="grid gap-4 md:grid-cols-[minmax(0,15rem)_minmax(0,1fr)]">
        <div>
          <h3 className="mb-2 text-xs font-semibold">Tools</h3>
          <ul className="grid gap-1">
            {data.tools.map((x) => {
              const on = tb ? marked.has(x.href) : x.href === tool;
              return (
                <li key={x.href}>
                  <button type="button" aria-pressed={on} onClick={() => { setTool(x.href); setTable(null); }} data-lineage-tool={x.href}
                    className={`${btn} ${on ? "border-accent bg-accent text-white" : "border-rule bg-white text-ink hover:border-accent"}`}>
                    {x.label} <span className={on ? "text-white" : "text-muted"}>({x.tables.length})</span>
                  </button>
                </li>
              );
            })}
          </ul>
        </div>
        <div className="min-w-0">
          <h3 className="mb-2 text-xs font-semibold">Tables these tools read ({data.tables.length})</h3>
          <ul className="flex flex-wrap gap-1">
            {data.tables.map((x) => {
              const on = lit.has(x.name);
              return (
                <li key={x.name}>
                  {/* chain 800 (session 13050, look B): the table names unboxed; the ones marked in cardinal (a control in
                      its active state), on fog and underlined, not edged */}
                  <button type="button" aria-pressed={on} onClick={() => setTable(x.name === table ? null : x.name)} data-lineage-table={x.name}
                    className={`min-h-6 px-1.5 py-1 font-mono text-xs underline-offset-2 ${on ? "bg-paper text-accent underline" : "text-ink hover:underline"}`}>
                    {x.name}
                  </button>
                </li>
              );
            })}
          </ul>
          <div className="mt-4 border-t border-rule pt-3 text-sm" aria-live="polite" data-lineage-detail={tb ? tb.name : t?.href ?? ""}>
            {tb ? (
              <>
                <p className="font-semibold"><span className="font-mono">{tb.name}</span>{tb.derived ? ", computed from other ERW tables" : ""}</p>
                <p className="mt-1">{tb.derived ? "" : `Source: ${tb.source || "not stated"}. `}Last read {day(tb.lastRun)}{tb.rows ? `, ${tb.rows.toLocaleString("en-US")} rows` : ""}.</p>
                <p className="mt-1">Read by {tb.tools.length} {tb.tools.length === 1 ? "tool" : "tools"}: {tb.tools.map((h, i) => (
                  <span key={h}>{i ? ", " : ""}<Link href={h}>{data.tools.find((x) => x.href === h)?.label ?? h}</Link></span>
                ))}.</p>
              </>
            ) : t ? (
              <>
                <p className="font-semibold"><Link href={t.href}>{t.label}</Link> reads {t.tables.length} {t.tables.length === 1 ? "table" : "tables"}</p>
                <ul className="mt-1">
                  {t.tables.map((n) => {
                    const r = data.tables.find((x) => x.name === n)!;
                    return <li key={n} className="py-0.5"><span className="font-mono text-xs">{n}</span>: {r.derived ? "computed from other ERW tables" : r.source || "source not stated"}, last read {day(r.lastRun)}</li>;
                  })}
                </ul>
              </>
            ) : null}
          </div>
        </div>
      </div>
    </div>
  );
}
