import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { shownDemos, toolsWords } from "@/lib/demos";
import { statusOf, untilLive } from "@/lib/release";
import { DemoVideo } from "./DemoVideo";
import { ToolLink } from "./ToolLink";

// Session 11803 (chain 790, part E): one page that plays the three demos side by side, each muted and looping, each opening
// its tool for a signed-in reader. Open to visitors since 30 November 2026 (the owner's instruction, session 11808), in no menu,
// and with no link into a tool for them. A figure is in the recording, the page's own on the day it was taken
// (docs/reviews/demos-2026-11-29.md lists each with its table and source); since session 30104 the line under a film
// says what its figures leave unsaid, with the few numbers that takes (lib/demos.ts, `note`).
export const metadata: Metadata = untilLive("/demos", { title: "Demos", robots: { index: false, follow: false } });
export const dynamic = "force-dynamic";

export default function Demos() {
  // chain 1010, SIT-11: only the films whose own page is open (lib/demos.ts, shownDemos). A film has its page's status, so
  // a film whose page were put back in review would leave an empty player here. All three are open, and all three are drawn.
  const demos = shownDemos(statusOf);
  return (
    <Brand>
      <div>
        <h1 className="mb-1 text-3xl">Demos</h1>
        <p className="mb-6 max-w-3xl text-base">{demos.length ? `${toolsWords(demos.length)}, ten seconds each, recorded from the real pages.` : "No demo is open."}</p>
        <div className="grid gap-6 lg:grid-cols-3">
          {demos.map((d) => (
            <section key={d.id} aria-labelledby={`demo-${d.id}`}>
              <DemoVideo demo={d} />
              <h2 id={`demo-${d.id}`} className="mt-3 text-xl"><ToolLink href={d.href} visitor={d.title}>{d.title}</ToolLink></h2>
              <p className="text-sm">{d.line}</p>
              <p className="mt-1 text-sm"><Link href={`/demos/${d.id}`}>This demo alone</Link></p>
            </section>
          ))}
        </div>
      </div>
    </Brand>
  );
}
