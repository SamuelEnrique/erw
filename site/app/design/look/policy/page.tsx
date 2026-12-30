// chain 1002 (session 44022): /policy as it is, in the newspaper look (components/news/Look.tsx); a preview for Samuel's pick, in review
import type { Metadata } from "next";
import { untilLive } from "@/lib/release";  // session 30064, entered by chain 1012: the keep-away tag follows this page's own line, which is review
import { Look } from "@/components/news/Look";
import Tool from "@/app/policy/page";

export const metadata: Metadata = untilLive("/design/look/policy", { title: "Look: Policy", robots: { index: false, follow: false } });
// the real page opens on the one view whose license is held; this preview opens on the next one, which may be shown (session 44046)
export const dynamic = "force-dynamic";
export default function Page({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) { return <Look at="policy"><Tool searchParams={searchParams.then((q) => (q.view ? q : { ...q, view: "week" }))} /></Look>; }
