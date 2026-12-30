// chain 1002 (session 44022): /storage as it is, in the newspaper look (components/news/Look.tsx); a preview for Samuel's pick, in review
import type { Metadata } from "next";
import { untilLive } from "@/lib/release";  // session 30064, entered by chain 1012: the keep-away tag follows this page's own line, which is review
import { Look } from "@/components/news/Look";
import Tool from "@/app/storage/page";

export const metadata: Metadata = untilLive("/design/look/storage", { title: "Look: Storage", robots: { index: false, follow: false } });
export const dynamic = "force-dynamic";
export default function Page({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) { return <Look at="storage"><Tool searchParams={searchParams} /></Look>; }
