// Energy Research Warehouse (ERW) site, session 12600 (chain 810): Research's findings, one a day. Server only.
//
// data/findings/daily/findings.json is written by docs/reviews/scv-2026-12-04/research-queue/build_queue.py: every
// figure from a warehouse table, computed two ways. A finding reaches a reader only once the owner has approved it
// (his standing rule): its "approved" is false until he says yes in docs/reviews/scv-2026-12-04/research-queue.md,
// and then that one word of the file is changed. The page is given the approved findings and nothing else; the ones
// that wait are served by /internal/research/queue to the internal view alone.
import "server-only";
import findings from "@/data/findings/daily/findings.json";
import type { Finding } from "@/components/research/motion/types";
import { BATTERY, byNewest } from "./dailyrules";

const ALL = findings as unknown as Finding[];

/** No finding about a battery or storage is ever handed on, approved or not (the owner's ruling of 4 December 2026). */
const allowed = (f: Finding) => !BATTERY.test(`${f.id} ${f.title} ${f.topic} ${f.sentence}`);

/** The findings a reader may see, newest first. */
export function approvedFindings(): Finding[] {
  return byNewest(ALL.filter((f) => f.approved === true && allowed(f)));
}

/** The findings that wait for the owner's yes or no, in the order of their days. Internal view only. */
export function awaitingFindings(): Finding[] {
  return byNewest(ALL.filter((f) => f.approved !== true && allowed(f))).reverse();
}
