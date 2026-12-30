// chain 1002 (session 44020): /play/ev as it is, in the newspaper look (components/news/Look.tsx); a preview for Samuel's pick, in review
import type { Metadata } from "next";
import { untilLive } from "@/lib/release";  // session 30064, entered by chain 1012: the keep-away tag follows this page's own line, which is review
import { Look } from "@/components/news/Look";
import EvPage from "@/app/play/ev/page";

export const metadata: Metadata = untilLive("/design/look/ev", { title: "Look: should your family get an EV?", robots: { index: false, follow: false } });
export default function Page() { return <Look at="ev"><EvPage /></Look>; }
