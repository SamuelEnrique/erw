// Energy Research Warehouse (ERW) site, chain 800, session 13062 (the laptop's audit row LA48). The Network view's
// historical stories (warehouse/derived/network_stories.py writes public/network/story_<event>.json), read on the
// server for the two routes that answer them: /grid/story/<event> (the reviewer's form, app/grid/story) and
// /internal/full/grid/story/<event> (the internal view's, the file whole).
import "server-only";
import fs from "node:fs";
import path from "node:path";

const EVENT = /^[a-z0-9_]{1,40}$/;
const dir = () => path.join(process.cwd(), "public", "network");

/** The events whose file is on the server: story_<event>.json. */
export function storyEvents(): string[] {
  try {
    return fs.readdirSync(dir()).map((f) => /^story_([a-z0-9_]+)\.json$/.exec(f)?.[1]).filter((e): e is string => !!e && EVENT.test(e)).sort();
  } catch { return []; }
}

/** One story's file, or null when the event is not one held. */
export function storyBody(event: string): Uint8Array<ArrayBuffer> | null {
  if (!EVENT.test(event) || !storyEvents().includes(event)) return null;
  try { return new Uint8Array(fs.readFileSync(path.join(dir(), `story_${event}.json`))); } catch { return null; }
}
