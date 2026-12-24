// chain 1002 (session 44022): /cost-of-power/seller as it is, in the newspaper look (components/news/Look.tsx); a preview for Samuel's pick, in review
import type { Metadata } from "next";
import { Look } from "@/components/news/Look";
import Tool from "@/app/cost-of-power/seller/page";

export const metadata: Metadata = { title: "Look: What a generator earns", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";
export default function Page({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) { return <Look at="generators"><Tool searchParams={searchParams} /></Look>; }
