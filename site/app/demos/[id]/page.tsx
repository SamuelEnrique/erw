import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { allDemosWords, demoOf, shownDemos } from "@/lib/demos";
import { statusOf, untilLive } from "@/lib/release";
import { DemoVideo } from "../DemoVideo";
import { ToolLink } from "../ToolLink";

// Session 11803 (chain 790, part E): one demo, as wide as the window, for a phone that read its QR code. Open to visitors since
// 30 November 2026 (the owner's instruction, session 11808), with no link into the tool for them.
export const dynamic = "force-dynamic";
export async function generateMetadata({ params }: { params: Promise<{ id: string }> }): Promise<Metadata> {
  const { id } = await params;
  return untilLive(`/demos/${id}`, { title: demoOf(id)?.title ?? "Demos", robots: { index: false, follow: false } });
}

export default async function OneDemo({ params }: { params: Promise<{ id: string }> }) {
  const d = demoOf((await params).id);
  if (!d) notFound();
  return (
    <Brand>
      <div className="mx-auto max-w-3xl">
        <h1 className="mb-2 text-2xl">{d.title}</h1>
        <DemoVideo demo={d} />
        <p className="mt-3 text-base">{d.line}</p>
        <p className="mt-2 text-base"><ToolLink href={d.href}>Open the tool</ToolLink> <Link href="/demos">{allDemosWords(shownDemos(statusOf).length)}</Link></p>
      </div>
    </Brand>
  );
}
