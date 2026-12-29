import { stampedHoursWords } from "@/lib/stampedhours";

// Chain 1010 (LIB-17): one sentence under the views of a region whose hours stand an hour off in EIA's files
// (California, the Mid-Atlantic). The words and their days are lib/stampedhours.ts; every other region draws nothing.
export function StampedHours({ code }: { code: string }) {
  const words = stampedHoursWords(code);
  return words ? <p className="mt-6 max-w-[68ch] text-sm" data-stamped-hours={code}>{words}</p> : null;
}
