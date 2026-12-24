// chain 1002 (session 44022): /cost-of-power as it is, in the newspaper look (components/news/Look.tsx); a preview for Samuel's pick, in review
import type { Metadata } from "next";
import { Look } from "@/components/news/Look";
import Tool from "@/app/cost-of-power/page";

export const metadata: Metadata = { title: "Look: What a datacenter pays", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";
export default function Page({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) { return <Look at="datacenters"><Tool searchParams={searchParams} /></Look>; }
