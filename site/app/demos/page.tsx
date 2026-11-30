import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { DEMOS } from "@/lib/demos";
import { DemoVideo } from "./DemoVideo";

// Session 11803 (chain 790, part E): one page that plays the three demos side by side, each muted and looping, each opening
// its tool. In review like every page and in no menu. No number here: a figure is in the recording, the page's own on the
// day it was taken (docs/reviews/demos-2026-11-29.md lists each with its table and source).
export const metadata: Metadata = { title: "Demos" };
export const dynamic = "force-dynamic";

export default function Demos() {
  return (
    <Brand>
      <div>
        <h1 className="mb-1 text-3xl">Demos</h1>
        <p className="mb-6 max-w-3xl text-base">Three tools, ten seconds each, recorded from the real pages.</p>
        <div className="grid gap-6 lg:grid-cols-3">
          {DEMOS.map((d) => (
            <section key={d.id} aria-labelledby={`demo-${d.id}`}>
              <DemoVideo demo={d} />
              <h2 id={`demo-${d.id}`} className="mt-3 text-xl"><Link href={d.href}>{d.title}</Link></h2>
              <p className="text-sm">{d.line}</p>
              <p className="mt-1 text-sm"><Link href={`/demos/${d.id}`}>This demo alone</Link></p>
            </section>
          ))}
        </div>
      </div>
    </Brand>
  );
}
