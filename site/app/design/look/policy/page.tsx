// chain 1002 (session 44022): /policy as it is, in the newspaper look (components/news/Look.tsx); a preview for Samuel's pick, in review
import type { Metadata } from "next";
import { Look } from "@/components/news/Look";
import Tool from "@/app/policy/page";

export const metadata: Metadata = { title: "Look: Policy", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";
export default function Page({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) { return <Look at="policy"><Tool searchParams={searchParams} /></Look>; }
