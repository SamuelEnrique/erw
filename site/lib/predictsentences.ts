// Chain 1010, Part 2 (the sentences of /forecast, 29 December 2026): what the page says in the open about how far the
// ERW forecast can be trusted, each figure worked out here from the page's own files. Nothing is typed: a sentence
// whose figure a file does not give is not drawn.
//
//   FOR-03  after the lead: it reads no weather forecast, and the operator's own is usually closer (counted here)
//   FOR-10  under the peak table: the ten highest-demand days, where the forecast lost to the plain rule
//   FOR-11  under the band table: the band on the coldest twentieth of days (data/predict_band_cold.json)
//   FOR-13  beside the ledger's download: the days a forecast was issued on, and whether any was written afterwards
//   FOR-15  the line "with the weather known": what it shows
//   FOR-19  beside the price line: the hour it was made, and how many were made later than the hour the scores assume
//   FOR-20  under the wind scores: the wind line reads no weather
import bandColdFile from "@/data/predict_band_cold.json";
import { scoresByPlace, scoresOf, type ScoresFile } from "@/lib/predict";

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const isDay = (d: string | null | undefined): d is string => typeof d === "string" && /^\d{4}-\d{2}-\d{2}/.test(d);
/** "27 November 2026" of "2026-11-27" (or of a longer stamp that begins so). */
export const longDay = (d: string): string => `${Number(d.slice(8, 10))} ${MONTHS[Number(d.slice(5, 7)) - 1]} ${d.slice(0, 4)}`;
const monthYear = (d: string): string => `${MONTHS[Number(d.slice(5, 7)) - 1]} ${d.slice(0, 4)}`;
const one = (v: number) => v.toFixed(1);

// ---- FOR-03 ---------------------------------------------------------------------------------------------------------
export const NO_WEATHER_WORDS = "It reads no weather forecast, and its newest demand is two days old, so it misses cold fronts and heat waves.";
export const OPERATOR_CLOSER_WORDS = "The operator's own forecast reads the weather and is usually closer.";
export type Closer = { closer: number; of: number };
/** Of the places whose operator's forecast is set beside the ERW's and where the score file holds both over the last
 *  two years: in how many the operator's percent error is the lower. `aside`: the places not compared (FOR-01, FOR-02). */
export function operatorCloser(scores: ScoresFile | null, aside: Iterable<string> = []): Closer | null {
  const by = scoresByPlace(scores, "demand", "last_2_years");
  if (!by) return null;
  const skip = new Set(aside);
  let closer = 0, of = 0;
  for (const [place, m] of by) {
    const e = m.get("erw")?.mape, o = m.get("operator")?.mape;
    if (skip.has(place) || typeof e !== "number" || typeof o !== "number") continue;
    of++;
    if (o < e) closer++;
  }
  return of ? { closer, of } : null;
}
/** "Usually": in more than half of those places. */
export const usuallyCloser = (x: Closer | null): x is Closer => !!x && x.closer * 2 > x.of;
export const closerWhy = (x: Closer): string =>
  `Counted by the page from the score file: over the last two years the operator's percent error is lower than the ERW forecast's in ${x.closer} of the ${x.of} places where both are scored and the two are set side by side.`;

// ---- FOR-10 ---------------------------------------------------------------------------------------------------------
export type TopTen = { erw: number; plain: number; operator: number | null; hours: number | null };
/** The score file's cut of a place's ten highest-demand days: the ERW forecast, the plain rule (the same hour two days
 *  before) and, where it is set beside the ERW's, the operator's forecast: mean absolute percent error. */
export function topTen(scores: ScoresFile | null, place: string, withOperator = true): TopTen | null {
  const g = scoresOf(scores, place, "demand").get("top10");
  const e = g?.cells.get("|erw"), y = g?.cells.get("|yesterday"), o = g?.cells.get("|operator");
  if (typeof e?.mape !== "number" || typeof y?.mape !== "number") return null;
  return { erw: e.mape, plain: y.mape, operator: withOperator && typeof o?.mape === "number" ? o.mape : null, hours: e.hours };
}
/** The sentence, only where the forecast missed by more than the plain rule did, as the two are printed. */
export function topTenWords(x: TopTen | null): string | null {
  if (!x || !(x.erw > x.plain) || one(x.erw) === one(x.plain)) return null;
  return `On the ten highest-demand days this forecast missed by ${one(x.erw)} percent, more than repeating the hour two days before (${one(x.plain)})${x.operator !== null ? `; the operator's missed by ${one(x.operator)}` : ""}.`;
}

// ---- FOR-11 ---------------------------------------------------------------------------------------------------------
type BandPart = { days: number; hours: number; inside_pct: number; width_pct: number };
export type BandCold = {
  name: string; first_day: string; last_day: string; all: BandPart; cold: BandPart & { warmest_mean_f: number }; other_days: BandPart;
  temperature: { ranked_days: number; days: number }; readings?: { reading: string; inside_pct: number }[];
};
const ten = (v: number) => Math.round(v / 10) * 10;
/** The band's record on the coldest twentieth of days, from the small file the band script writes; null when the file
 *  does not show the band doing worse there. The two shares are printed to the nearest ten, the exact ones on hover. */
export function bandColdWords(f: BandCold | null = bandColdFile as BandCold): { words: string; why: string } | null {
  if (!f?.all || !f.cold || !f.other_days || !isDay(f.first_day) || !isDay(f.last_day)) return null;
  const all = f.all.inside_pct, cold = f.cold.inside_pct;
  if (typeof all !== "number" || typeof cold !== "number" || ten(cold) >= ten(all)) return null;
  const sameWidth = Math.abs(f.cold.width_pct - f.other_days.width_pct) < 0.5;
  const others = (f.readings ?? []).map((r) => r.inside_pct).filter((v) => typeof v === "number");
  return {
    words: `${sameWidth ? "The band is as wide on a calm day as before a cold front. " : ""}From ${monthYear(f.first_day)} to ${monthYear(f.last_day)} it held about ${ten(all)} percent of all hours in ${f.name}, but ${ten(cold)} percent on the coldest twentieth of days.`,
    why: `${f.name}, ${longDay(f.first_day)} to ${longDay(f.last_day)}: what happened fell inside the band on ${one(all)} percent of ${f.all.hours.toLocaleString("en-US")} hours, and on ${one(cold)} percent of the ${f.cold.hours.toLocaleString("en-US")} hours of the ${f.cold.days} coldest days (a day's mean temperature of ${one(f.cold.warmest_mean_f)} F or lower). The band was ${one(f.cold.width_pct)} percent of the forecast wide on those days and ${one(f.other_days.width_pct)} percent on the others. A day is ranked when all 24 hours of the region's temperature are held: ${f.temperature.ranked_days} of ${f.temperature.days} days.${others.length ? ` Read another way (the day's lowest hour, days with fewer hours of temperature, a twentieth of every day) the share is ${one(Math.min(...others))} to ${one(Math.max(...others))} percent.` : ""}`,
  };
}

// ---- FOR-13 and FOR-19: the ledgers -----------------------------------------------------------------------------------
type LedgerRow = { place: string; day: string; ts: string; made: string };
function ledgerRows(text: string | null, series: string): LedgerRow[] {
  if (!text) return [];
  const lines = text.split(/\r?\n/).filter((x) => x && !x.startsWith("#"));
  const head = (lines.shift() ?? "").split(",");
  const at = { s: head.indexOf("series"), p: head.indexOf("place"), d: head.indexOf("target_day"), t: head.indexOf("ts_utc"), m: head.indexOf("made_utc") };
  if (at.p < 0 || at.d < 0 || at.t < 0 || at.m < 0) return [];
  const out: LedgerRow[] = [];
  for (const line of lines) {
    const c = line.split(",");
    if ((at.s < 0 || c[at.s] === series) && isDay(c[at.d]) && isDay(c[at.t]) && isDay(c[at.m])) out.push({ place: c[at.p], day: c[at.d], ts: c[at.t], made: c[at.m] });
  }
  return out;
}
/** One forecast of the ledger: a place and the day it is for, when it was made and the first hour of its day. */
type Made = { place: string; day: string; made: string; begins: string };
function forecastsOf(text: string | null, series: string): Made[] {
  const by = new Map<string, Made>();
  for (const r of ledgerRows(text, series)) {
    const k = `${r.place}|${r.day}`, x = by.get(k);
    if (!x) by.set(k, { place: r.place, day: r.day, made: r.made, begins: r.ts });
    else { if (r.ts < x.begins) x.begins = r.ts; if (r.made < x.made) x.made = r.made; }
  }
  return [...by.values()];
}
const daysFromTo = (a: string, b: string) => Math.round((Date.parse(`${b}T00:00:00Z`) - Date.parse(`${a}T00:00:00Z`)) / 86_400_000) + 1;

export type Issued = { issued: number; days: number; first: string; last: string; forecasts: number; after: number };
/** FOR-13. A ledger as text: the days a forecast was issued for (any place), of the days from its first to its last,
 *  and how many of its forecasts were made when their own day had already begun. */
export function ledgerIssued(text: string | null, series: string): Issued | null {
  const f = forecastsOf(text, series);
  if (!f.length) return null;
  const days = [...new Set(f.map((x) => x.day))].sort();
  return { issued: days.length, days: daysFromTo(days[0], days[days.length - 1]), first: days[0], last: days[days.length - 1], forecasts: f.length, after: f.filter((x) => x.made >= x.begins).length };
}
export const ledgerIssuedWords = (x: Issued): string =>
  `Forecasts were issued on ${x.issued === x.days ? "each" : x.issued.toLocaleString("en-US")} of the ${x.days.toLocaleString("en-US")} days since ${longDay(x.first)}. ${x.after === 0 ? "None was written afterwards." : `${x.after.toLocaleString("en-US")} of ${x.forecasts.toLocaleString("en-US")} ${x.after === 1 ? "was" : "were"} written after the day had begun.`}`;
export const ledgerIssuedWhy = (x: Issued): string =>
  `Counted by the page from the ledger's rows: the days from ${longDay(x.first)} to ${longDay(x.last)}, the days a forecast is held for, and for each of the ${x.forecasts.toLocaleString("en-US")} forecasts (a place and a day) whether the hour it was made (made_utc) is before the first hour of its day.`;

/** The hour of the day before that the price's scores take the forecast as made at, read from the index's own rule
 *  ("scored as made at 14:00 UTC the day before"); null when the rule does not say. */
export function assumedPriceHour(madeRule: string | null | undefined): number | null {
  const m = /scored as made at (\d{1,2}):00 UTC the day before/.exec(madeRule ?? "");
  return m ? Number(m[1]) : null;
}
export type PriceMade = { forecasts: number; later: number; hour: number };
/** FOR-19. Of a place's live price forecasts in the ledger: how many were made later than the hour the scores assume. */
export function priceMadeLater(text: string | null, place: string, hour: number | null): PriceMade | null {
  if (hour === null) return null;
  const f = forecastsOf(text, "price").filter((x) => x.place === place);
  if (!f.length) return null;
  const assumed = (day: string) => `${new Date(Date.parse(`${day}T00:00:00Z`) - 86_400_000).toISOString().slice(0, 11)}${String(hour).padStart(2, "0")}:00:00Z`;
  return { forecasts: f.length, later: f.filter((x) => x.made > assumed(x.day)).length, hour };
}
/** "Made at 20:00 UTC on 25 December 2026." */
export const madeAtWords = (made: string | null | undefined): string | null => (isDay(made) && made.length >= 16 ? `Made at ${made.slice(11, 16)} UTC on ${longDay(made)}.` : null);
export const priceMadeWords = (x: PriceMade): string =>
  `So far ${x.later === x.forecasts ? "each" : x.later.toLocaleString("en-US")} of ${x.forecasts.toLocaleString("en-US")} live price forecasts ${x.later === 1 && x.forecasts !== 1 ? "was" : "were"} made later than the hour these scores assume.`;
export const priceMadeWhy = (x: PriceMade): string =>
  `Counted by the page from the price ledger's rows for this place: the scores are of a forecast made at ${String(x.hour).padStart(2, "0")}:00 UTC the day before the day forecast; a live forecast is counted when its made_utc is later than that.`;

// ---- FOR-15 ---------------------------------------------------------------------------------------------------------
export const WEATHER_KNOWN_SHOWS = "it shows how far this one method gets when the weather is known; a better use of the weather gets further";
const WEATHER_KNOWN_WAS = "it shows how much of the regression's error a perfect weather forecast could remove";
/** A file built before 29 December 2026 says the line shows what a perfect weather forecast could remove. It does not:
 *  it shows what this one regression does with the weather. The page says the second whatever the file's age. */
export const weatherKnownWhat = (what: string | null | undefined): string | undefined => (what ? what.replace(WEATHER_KNOWN_WAS, WEATHER_KNOWN_SHOWS) : undefined);

// ---- FOR-20 ---------------------------------------------------------------------------------------------------------
export const WIND_NO_WEATHER_WORDS = "The wind line reads no weather.";
/** True when the wind and solar file's own rule says so ("... no weather enters"). */
export const windReadsNoWeather = (madeRule: string | null | undefined): boolean => /no weather enters/.test(madeRule ?? "");
