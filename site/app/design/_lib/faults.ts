// Chain 985 (session 33048): the thirty faults in a reader's words. The title, the dates and what the ERW does are the register's (known_data_faults); the area and
// the answer are read off its publisher, id and status, never written by hand.
import type { Fault } from "./learn";
export type Answer = "use" | "care";
/** screened, corrected or worked around: the ERW's tables do not rest on the faulty value. Held as published: the figure stands as its publisher has it. */
export const answer = (f: Fault): Answer => (f[5] === "held_as_published" ? "care" : "use");
export const WHAT: Record<string, string> = { screened: "Faulty values left out", corrected: "Corrected here", worked_around: "Read from another source", held_as_published: "Held as published" };
const AREA: [RegExp, string][] = [[/ciso|caiso/, "California"], [/erco|uri/, "Texas"], [/pjm/, "The Mid-Atlantic"], [/spp/, "The Plains"], [/nyiso|iso_real/, "The Northeast"]];
export const area = (f: Fault) => AREA.find(([r]) => r.test(f[0]))?.[1] ?? "Every region";
export const AREAS = ["California", "Texas", "The Plains", "The Mid-Atlantic", "The Northeast", "Every region"];
export const who = (f: Fault) => (f[2].startsWith("U.S. Energy") ? "EIA" : f[2].startsWith("California") ? "CAISO" : f[2].startsWith("Electric Rel") ? "ERCOT" : f[2].startsWith("Federal") ? "FERC" : f[2].startsWith("ISO New") ? "ISO-NE and NYISO" : "Berkeley Lab");
