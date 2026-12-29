// Energy Research Warehouse (ERW) site, session 11803 (chain 790, part E): the ten-second demos of three tools. A demo is a
// scripted recording of the real page (motion/demos), kept in site/data/demos/ and not under public/, so that a film has its
// page's status (lib/release.ts; open to visitors since 30 November 2026, session 11808). Read on the server.
import fs from "node:fs";
import path from "node:path";

/** `note` (session 30104, rows C1003-71 to 73): what a film's figures leave unsaid, printed under it. A film is a recording and
 * is not redrawn, so the line says it; tests/test_session30104_films.py counts each figure again. */
export type Demo = { id: "battery" | "network" | "datacenter"; title: string; line: string; note: string; href: string };

export const DEMOS: Demo[] = [
  { id: "battery", title: "What a battery earns", line: "Change an assumption and the answer changes: how long the battery lasts, then how it is scheduled.",
    note: "A model, not a real battery; the first two results know every price ahead. Debt is 20 percent of cost. Over 20 years at these revenues, all three lose money.", href: "/cost-of-power/battery" },
  { id: "network", title: "The power grid as a network", line: "Who sends power to whom, hour by hour: California's evening on the map, then Texas during Uri in three dimensions.",
    note: "California's net imports here use some neighbors' reports. The California operator's own report to EIA is higher: 6,931 MW at 17:00 and 7,434 MW at 18:00 (31.46 percent of demand).", href: "/network" },
  // chain 1010, SIT-11 (for the owner's ruling on his question 5 of 21 December 2026): the film shows wholesale energy
  // alone, with no delivery, transmission or fees, so its line says "its wholesale energy cost", not "what it pays"
  { id: "datacenter", title: "What a datacenter pays", line: "Describe a load and its wholesale energy cost changes: when it turns off, then its size; then the hubs of two grids side by side.",
    note: "The load follows a rule using day-ahead prices; it caught 38 of the 100 dearest hours. Avoiding all 100 would give USD 30.10. The foreseen figure turns off 125 hours.", href: "/cost-of-power" },
];
export const demoOf = (id: string): Demo | null => DEMOS.find((d) => d.id === id) ?? null;
/** Chain 1010, SIT-11: the films /demos draws. A film has its page's status (lib/release.ts: /demos/media/<id> reads as
 * /demos/<id>). Were one film's page put back in review, a visitor's player on /demos would ask for a film the curtain
 * refuses and stand empty, so /demos draws only the films whose own page is open. `status` is lib/release.ts's
 * statusOf, passed in so that this file imports nothing more. With all three pages open, all three are drawn. An
 * internal reader opens a shut film at its own address, /demos/<id>. */
export const shownDemos = (status: (path: string) => string): Demo[] => DEMOS.filter((d) => status(`/demos/${d.id}`) === "live");
const NUMBER_WORDS = ["No", "One", "Two", "Three"];
/** The count of /demos's first line, of the films it draws: "Three tools", "Two tools", "One tool". */
export const toolsWords = (n: number): string => `${NUMBER_WORDS[n] ?? String(n)} tool${n === 1 ? "" : "s"}`;
/** The words of one film's link back to /demos, in the same count: "All three demos", "Both demos", "The demos page". */
export const allDemosWords = (n: number): string => (n >= 3 ? `All ${(NUMBER_WORDS[n] ?? String(n)).toLowerCase()} demos` : n === 2 ? "Both demos" : "The demos page");

const DIR = path.join(process.cwd(), "data", "demos");
/** The recording's file, or null while it is not made. Only a name of the list is ever read. */
export function demoFile(id: string): string | null {
  const d = demoOf(id);
  if (!d) return null;
  const f = path.join(DIR, `${d.id}.mp4`);
  return fs.existsSync(f) ? f : null;
}
/** The recording itself. */
export function demoBytes(id: string): Buffer | null {
  const f = demoFile(id);
  return f ? fs.readFileSync(f) : null;
}
export type Recorded = { recorded: string; frames: number; page: string };
/** What the recording's own note says (site/data/demos/recorded.json): the day it was taken. */
export function recordedOf(id: string): Recorded | null {
  try {
    const all = JSON.parse(fs.readFileSync(path.join(DIR, "recorded.json"), "utf-8")) as Record<string, Recorded>;
    return all[id] ?? null;
  } catch {
    return null;
  }
}
