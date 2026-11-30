import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";
import { demoOf } from "@/lib/demos";
import { DemoVideo } from "../DemoVideo";

// Session 11803 (chain 790, part E): one demo, as wide as the window, for a phone that read its QR code. In review.
export const dynamic = "force-dynamic";
export async function generateMetadata({ params }: { params: Promise<{ id: string }> }): Promise<Metadata> {
  return { title: demoOf((await params).id)?.title ?? "Demos" };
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
        <p className="mt-2 text-base"><Link href={d.href}>Open the tool</Link>, or see <Link href="/demos">all three demos</Link>.</p>
      </div>
    </Brand>
  );
}
