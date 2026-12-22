// Energy Research Warehouse (ERW) site, chain 985 (session 33001): the figures the design directions share, read as the
// pages they stand for read them. Design only: nothing here is in the menu, and nothing lands without Samuel's pick.
import { MARKETS, latestPrices, newest } from "@/lib/data";
import { heldBy } from "@/components/Num";
import { DOCS } from "@/lib/markdown";
import { attempt } from "@/lib/supabase";
import { approvedFindings } from "@/lib/daily";
import { todayPacific } from "@/lib/dailyrules";
import { STARTERS } from "@/lib/chat/starters";
import { day, price } from "@/lib/format";
import home from "@/data/design985/home.json";
import markets from "@/data/markets.json";

export type PriceNow = { id: string; name: string; what: string; value: string; unit: string; when: string };
const minute = (t: string) => `${t.slice(0, 10)} ${t.slice(11, 16)} UTC`;

/** The latest prices a visitor may be shown: the grids with no license hold, then the three fuels. A held grid is left out. */
export async function pricesNow(): Promise<PriceNow[]> {
  const latest = await attempt(latestPrices);
  const out: PriceNow[] = [];
  for (const m of MARKETS) {
    const p = latest.ok ? latest.data.find((r) => r.entity === m.main) : undefined;
    if (!p || heldBy(`latest_prices|${p.entity}|${p.variable}|${p.ts_utc}`) !== null) continue;
    out.push({ id: m.iso, name: m.iso, what: "power, real time", value: price(p.value), unit: "USD per MWh", when: minute(p.ts_utc) });
  }
  const f = markets.fuels;
  for (const e of f.entities) {
    const r = await attempt(() => newest(f.table, e.entity, f.variable));
    if (r.ok && r.data) out.push({ id: e.entity, name: e.label, what: "daily spot", value: price(r.data.value), unit: r.data.unit === "USD/MMBtu" ? "USD per MMBtu" : "USD per barrel", when: day(r.data.ts_utc) });
  }
  return out;
}

const mean = (a: number[]) => a.reduce((x, y) => x + y, 0) / a.length;

export async function facts() {
  const [prices, demand] = await Promise.all([pricesNow(), attempt(() => newest("eia930_all_demand", "eia930:US48", "demand_mw"))]);
  const y = home.years.ercot;
  const per = mean(y.price.filter((v): v is number => v !== null));
  const today = todayPacific();
  const done = approvedFindings().filter((f) => f.date <= today);
  return {
    prices,
    demand: demand.ok && demand.data ? { mw: Math.round(demand.data.value).toLocaleString("en-US"), when: minute(demand.data.ts_utc) } : null,
    datacenter: { per: per.toFixed(2), from: y.from, to: y.to },
    findings: done.length,
    finding: done[0] ? { date: done[0].date, title: done[0].title, sentence: (done[0] as { sentence?: string }).sentence ?? null } : null,
    questions: STARTERS,
    warehouse: DOCS.warehouse_status as { generated: string; all: { tables: number; rows: number }; public: { tables: number; rows: number } } | null,
  };
}
export type Facts = Awaited<ReturnType<typeof facts>>;
export const n0 = (v: number) => Math.round(v).toLocaleString("en-US");
