// chain 1002 (session 44022): /play/battery as it is, in the newspaper look (components/news/Look.tsx); a preview for Samuel's pick, in review
import type { Metadata } from "next";
import { Look } from "@/components/news/Look";
import Tool from "@/app/play/battery/page";

export const metadata: Metadata = { title: "Look: The home battery game", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";
export default function Page({ searchParams }: { searchParams: Promise<Record<string, string | string[] | undefined>> }) { return <Look at="home-battery"><Tool searchParams={searchParams} /></Look>; }
