import { demoFile, recordedOf, type Demo } from "@/lib/demos";
import { Film } from "./Film";

/** One demo, playing by itself, muted and looping; its place says so plainly while the recording does not exist. */
export function DemoVideo({ demo }: { demo: Demo }) {
  if (!demoFile(demo.id)) {
    return (
      <p className="flex aspect-[4/5] w-full items-center justify-center border border-rule bg-panel px-4 text-center text-sm text-muted" data-demo-missing={demo.id}>
        Not recorded yet.
      </p>
    );
  }
  const r = recordedOf(demo.id);
  return (
    <div>
      <p className="mb-1 text-xs uppercase tracking-wide text-muted">A recording of the page</p>
      <div className="border border-rule" data-demo={demo.id}><Film id={demo.id} title={demo.title} /></div>
      {r ? <p className="mt-1 text-xs text-muted">Recorded from the page on {r.recorded}; its figures are that day&apos;s.</p> : null}
    </div>
  );
}
