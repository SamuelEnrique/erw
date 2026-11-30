// Energy Research Warehouse (ERW) site, session 11803 (chain 790, part E): the ten-second demos of three tools. A demo is a
// scripted recording of the real page (motion/demos), kept in site/data/demos/ and not under public/, so that a visitor
// reaches it only through /demos, which is in review like every page (lib/release.ts). Read on the server.
import fs from "node:fs";
import path from "node:path";

export type Demo = { id: "battery" | "network" | "datacenter"; title: string; line: string; href: string };

export const DEMOS: Demo[] = [
  { id: "battery", title: "What a battery earns", line: "What a grid battery earned by year, whether it is worth building, and what moves the answer most.", href: "/cost-of-power/battery" },
  { id: "network", title: "The power grid as a network", line: "Who sends power to whom, hour by hour: the map, a day played, and one grid opened.", href: "/network" },
  { id: "datacenter", title: "What a datacenter pays", line: "A load described, what it pays grid by grid, and the rules a large load meets.", href: "/cost-of-power" },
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
