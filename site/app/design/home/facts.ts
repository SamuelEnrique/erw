// Chain 1017 (session 49600): everything the home page preview says, worked out here. No number of the page is typed.
// The lead and the map are the week the front design's files hold (../front/facts.ts, from site/data/design1001 and design985);
// the tiles are read from the live set on each render (page.tsx); the cards are the day's chart (docs/digest/charts) and the
// findings Samuel has approved (lib/daily.ts), and nothing else.
import "server-only";
import { heldBy } from "@/components/Num";
import { approvedFindings } from "@/lib/daily";
import { DOCS, digestChartDays } from "@/lib/markdown";
import { day, hours, lead, links, map, nameOf, regions, span, the, week } from "../front/facts";
import { DRAWN, type Pic, type SourceInfo } from "./pic";

const Cap = (s: string) => s[0].toUpperCase() + s.slice(1);

// ---- the lead: one fact, twelve words at most
const share = lead.past ? lead.past.share : lead.taker.share * 100;
const whom = the(lead.taker.name);
/** The fact in its parts, a line each, so that its number can count up: "New England", "imported", 18, "of its power". */
export const fact = { who: Cap(whom), verb: "imported", n: Math.round(share), after: `of ${whom.endsWith("s") ? "their" : "its"} power` };
export const FACT_MAX = 12;
/** When, in the fact's own words: "last week" while today is in the Sunday-to-Saturday week after the fact's week, and nothing once
 *  the file is older than that (the player's clock names the days either way). today: a day as YYYY-MM-DD. */
export function factWhen(today: string): string {
  const days = Math.round((Date.parse(`${today}T00:00:00Z`) - Date.parse(`${week.to}T00:00:00Z`)) / 864e5);
  return days >= 1 && days <= 7 ? "last week" : "";
}
export const factWords = `${fact.who} ${fact.verb} ${fact.n}% ${fact.after} last week`.trim().split(/\s+/).length;
if (factWords > FACT_MAX) throw new Error(`home: the lead fact has ${factWords} words, over ${FACT_MAX}`);
/** The week the fact and the map are of: "20 to 26 December". */
export const weekWords = span(week.from, week.to);
export const factSource: SourceInfo = {
  name: "U.S. Energy Information Administration, Form EIA-930, hourly and daily reports of the grid operators",
  tables: lead.past ? ["eia930_daily_interchange", "eia930_daily_demand", "eia930_all_interchange"] : ["eia930_all_interchange", "eia930_ba_demand_hourly"],
  read: `${weekWords} ${week.to.slice(0, 4)}`,
  note: `${Cap(whom)}'s net imports over the seven days, what came in less what went out, as a share of what was used there. On the map the region's hatching is as heavy as that share, hour by hour: the tone says how much came in, not where it was used.`,
};

// ---- the map: the week's hourly exchanges between EIA's regions
export const mapData = {
  outline: map.outline, states: map.states,
  regions: regions.map((r) => ({ id: r.id, name: r.name, x: r.x, y: r.y, ground: r.ground })),
  links: links.map((l) => ({ a: l.a, b: l.b, aName: nameOf(l.a), bName: nameOf(l.b), abroad: l.abroad, from: l.from, to: l.to, mw: l.mw })),
  hours, home: lead.taker.id, homeName: lead.taker.name,
  // what the fact's region used, hour by hour: the map inks the part of the region that is the part of this that came in
  demand: regions.find((r) => r.id === lead.taker.id)?.demand ?? [],
};

// ---- the cards
export type Card = { id: string; kind: "chart" | "finding"; date: string; sentence: string; pic: Pic; href: string; source: SourceInfo };

/** Never a card: a finding that rests on SPP's curtailed wind (the year-end page's items 159 and 114, withdrawn; Samuel's ruling
 *  of 17 December 2026 keeps that table in the internal view), and a sentence that gives a price of a grid whose prices are held. */
const BARRED_TABLE = /spp[a-z0-9_]*curtail|curtail[a-z0-9_]*spp/i;
const HELD_GRID = /\b(NYISO|ISO-NE|ISONE|MISO|PJM|New York ISO|ISO New England)\b/i, PRICE = /price|USD|\$|per MWh|a MWh/i;
const barred = (tables: string[], words: string) => tables.some((t) => BARRED_TABLE.test(t)) || (/\bSPP\b/.test(words) && /curtail/i.test(words)) || (HELD_GRID.test(words) && PRICE.test(words));

const ISO_DAY = /(\d{4})-(\d{2})-(\d{2})/g;
const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
/** The first sentence of a daily chart's fact, its dates as a reader writes them: "the week of 14 to 20 December". */
function firstSentence(factText: string): string {
  const one = factText.split(/(?<=[a-z0-9)])\. (?=[A-Z])/)[0].replace(/\.$/, "");
  return `${plain(one.replace(/(\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2})/g, (_, a: string, b: string) => span(a, b)).replace(ISO_DAY, (t) => day(t)))}.`;
}

/** A price as the approved findings write one, the record's own digits: "87.2" with "USD/bbl" is "USD 87.20 a barrel". */
const PER: Record<string, string> = { "USD/bbl": "a barrel", "USD/MMBtu": "per MMBtu", "USD/MWh": "per MWh", "USD/gal": "a gallon" };
const dollars = (v: string) => `USD ${/\.\d$/.test(v) ? `${v}0` : v}`;
/** The watch list words its fact as a label: "Brent spot price, weekly mean: 87.2 USD/bbl in the week of 14 to 20 December, down 6.29
 *  from 93.49 the week before". The same figures in the same order as a sentence: "The Brent spot price averaged USD 87.20 a barrel in the
 *  week of 14 to 20 December, down USD 6.29 from USD 93.49 the week before". A fact worded any other way is left as the record has it. */
function plain(one: string): string {
  const m = /^([A-Z][^,:]+), (?:weekly|monthly|daily) mean: ([\d,]+(?:\.\d+)?) (USD\/[A-Za-z]+) in (.+?), (down|up) ([\d,]+(?:\.\d+)?) from ([\d,]+(?:\.\d+)?) the (week|month|day) before$/.exec(one);
  if (!m || !PER[m[3]]) return one;
  return `The ${m[1]} averaged ${dollars(m[2])} ${PER[m[3]]} in ${m[4]}, ${m[5]} ${dollars(m[6])} from ${dollars(m[7])} the ${m[8]} before`;
}

/** The day's chart: the newest record the chart-maker left whose table is not held and not barred. */
function dayChart(): Card | null {
  const all = DOCS.digest_charts ?? {};
  for (const d of digestChartDays()) {
    const c = all[d] as unknown as { date: string; fact: string; table: string; source?: string; key?: string; series_key?: string; proof?: boolean; rendered_at?: string;
      points?: { x: string[]; series: { name: string; values: (number | null)[] }[]; decimals?: number } };
    if (!c || c.proof || !c.points?.series?.[0] || barred([c.table], c.fact) || heldBy(`digest_chart|${c.date}|${c.table}|${c.key ?? ""}`) !== null) continue;
    const s = c.points.series[0], points = c.points.x.flatMap((x, i) => (s.values[i] === null || s.values[i] === undefined ? [] : [{ label: `${MON[Number(x.slice(5, 7)) - 1]} ${x.slice(0, 4)}`, value: s.values[i] as number }]));
    if (points.length < 8) continue;
    return { id: `chart-${c.date}`, kind: "chart", date: c.date, sentence: firstSentence(c.fact), pic: { type: "line", fmt: { decimals: c.points.decimals ?? 1 }, points }, href: `/design/home/chart-${c.date}`,
      source: { name: c.source || "The warehouse's daily scan of its own tables", tables: [c.table], read: day((c.rendered_at ?? c.date).slice(0, 10)) } };
  }
  return null;
}

/** The longest sentence a card may carry: the page's whole budget is 300 words. */
export const SENTENCE_MAX = 26;
export const CARDS_MAX = 7;
/** The page's thread is electricity, the fact's own subject: a finding about it (its title, topic or sentence says so) comes before
 *  one about oil, coal or gas as fuels. An editor's rule, not a ranking of worth; the day's chart is the day's, whatever it is of. */
const THREAD = /electric|grid region|generat|MWh|datacenter/i;
/** The cards, the day's chart first, then approved findings: those on the page's thread newest first, then the others newest first.
 *  Only approved findings are ever read (lib/daily.ts). */
export const cards: Card[] = (() => {
  const first = dayChart(), out: Card[] = first ? [first] : [];
  const fit = approvedFindings().filter((f) => !(f.approved !== true || !DRAWN.has(f.chart.type) || barred(f.table, `${f.title} ${f.sentence}`) || f.sentence.trim().split(/\s+/).length > SENTENCE_MAX));
  const on = (f: (typeof fit)[number]) => THREAD.test(`${f.title} ${f.topic} ${f.sentence}`);
  for (const f of [...fit.filter(on), ...fit.filter((f) => !on(f))]) {
    if (out.length >= CARDS_MAX) break;
    out.push({ id: f.id, kind: "finding", date: f.date, sentence: f.sentence, pic: f.chart, href: `/design/home/${f.id}`, source: { name: f.publisher, tables: f.table, read: day(f.read), note: f.source.replace(/^Source:\s*/, "") } });
  }
  return out;
})();

export { day };
