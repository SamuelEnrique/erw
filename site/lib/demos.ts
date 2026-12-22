// Energy Research Warehouse (ERW) site, session 11803 (chain 790, part E): the ten-second demos of three tools. A demo is a
// scripted recording of the real page (motion/demos), kept in site/data/demos/ and not under public/, so that a film has its
// page's status (lib/release.ts; open to visitors since 30 November 2026, session 11808). Read on the server.
import fs from "node:fs";
import path from "node:path";

export type Demo = { id: "battery" | "network" | "datacenter"; title: string; line: string; finding: string; href: string };

export const DEMOS: Demo[] = [
  { id: "battery", title: "What a battery earns", line: "Change an assumption and the answer changes: how long the battery lasts, then how it is scheduled.", finding: "In Texas, from November 2025 to October 2026, a 100 MW battery of 4 hours would have earned USD 80.40 per kW with every price known ahead; one of 2 hours USD 57.90, and USD 50.45 on a day-ahead schedule.", href: "/cost-of-power/battery" },
  { id: "network", title: "The power grid as a network", line: "Who sends power to whom, hour by hour: California's evening on the map, then Texas during Uri in three dimensions.", finding: "On 26 November 2026 at 18:00, California's neighbors covered 28.52 percent of its demand. At 07:00 on 15 February 2021, during Winter Storm Uri, Texas's covered 1.59 percent.", href: "/network" },
  { id: "datacenter", title: "What a datacenter pays", line: "Describe a load and what it pays changes: when it turns off, then its size; then the hubs of two grids side by side.", finding: "In North Texas, from November 2025 to October 2026, a steady 100 MW load would have paid USD 34.07 per MWh for its energy; off in the 100 most expensive hours of the year, USD 31.80.", href: "/cost-of-power" },
];
export const demoOf = (id: string): Demo | null => DEMOS.find((d) => d.id === id) ?? null;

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
