import type { Metadata } from "next";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { notFound } from "next/navigation";
import { DOCS, analysisWeeks } from "@/lib/markdown";
import { ChartOfWeekView } from "../view";
import { Brand } from "@/components/Brand";   // session 238: the page takes the brand
import { ToolPage } from "@/components/tool/ToolPage";
import { weekForReader, weekShown } from "@/lib/researchhide";   // chain 805 (L1)
import { internalView } from "@/lib/researchviewer";

export const revalidate = 3600;
export const dynamicParams = false;

export function generateStaticParams() {
  return analysisWeeks().map((week) => ({ week }));
}

export async function generateMetadata({ params }: PageProps<"/research/[week]">): Promise<Metadata> {
  return { title: `ERW's Chart of the Week, ${(await params).week}` };
}

export default async function AnalysisWeek({ params }: PageProps<"/research/[week]">) {
  const { week } = await params;
  // Chain 805 (session 12410, window 3's hostile read, row L1): only the internal view reads a battery week's chart and
  // the note naming the model and its cost; any other reader (a reviewer) is answered not found for a battery week, and
  // reads another week without the note and without a battery measure among those that also moved (lib/researchhide.ts)
  const inside = await internalView();
  const held = DOCS.analysis.weeks[week];
  if (!held || (!inside && !weekShown(held))) notFound();
  const c = inside ? held : weekForReader(held);
  return (
    <Brand>
      <ToolPage>
      <div data-chart-tokens="1">
      <p className="mb-4 flex gap-4 text-sm">
        <Link href="/research">Research</Link>
        <Link href={`/roundup/${week}`}>ERW&apos;s Roundup, {week}</Link>
      </p>
      <h1 className="mb-4 text-3xl">ERW&apos;s Chart of the Week, {week}</h1>
      <ChartOfWeekView c={c} />
      </div>
      </ToolPage>
    </Brand>
  );
}
