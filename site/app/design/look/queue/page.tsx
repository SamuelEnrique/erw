// chain 1002 (session 44022): /queues as it is, in the newspaper look (components/news/Look.tsx); a preview for Samuel's pick, in review
import type { Metadata } from "next";
import { Look } from "@/components/news/Look";
import Tool from "@/app/queues/page";

export const metadata: Metadata = { title: "Look: The interconnection queue", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";
export default function Page({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) { return <Look at="queue"><Tool searchParams={searchParams} /></Look>; }
