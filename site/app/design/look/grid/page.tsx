// chain 1002 (session 44022): /grid as it is, in the newspaper look (components/news/Look.tsx); a preview for Samuel's pick, in review
import type { Metadata } from "next";
import { Look } from "@/components/news/Look";
import Tool from "@/app/grid/page";

export const metadata: Metadata = { title: "Look: The grid", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";
export default function Page({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) { return <Look at="grid"><Tool searchParams={searchParams} /></Look>; }
