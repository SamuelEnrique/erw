import { demoFile, recordedOf, type Demo } from "@/lib/demos";

/** One demo, playing by itself, muted and looping; its place says so plainly while the recording does not exist.
 * The element is written as markup: React's server rendering leaves the `muted` attribute out, and a browser refuses to
 * play a video by itself that is not muted. No value of a reader's is in the markup (the id is one of three). */
export function DemoVideo({ demo }: { demo: Demo }) {
  if (!demoFile(demo.id)) {
    return (
      <p className="flex aspect-square w-full items-center justify-center border border-rule bg-panel px-4 text-center text-sm text-muted" data-demo-missing={demo.id}>
        Not recorded yet.
      </p>
    );
  }
  const r = recordedOf(demo.id);
  const html = `<video src="/demos/media/${demo.id}" autoplay muted loop playsinline preload="auto" width="1080" height="1080" style="display:block;width:100%;height:auto" aria-label="${demo.title}: a ten-second recording of the page, no sound"></video>`;
  return (
    <div>
      <div className="border border-rule" data-demo={demo.id} dangerouslySetInnerHTML={{ __html: html }} />
      {r ? <p className="mt-1 text-xs text-muted">Recorded from the page on {r.recorded}; its figures are that day&apos;s.</p> : null}
    </div>
  );
}
