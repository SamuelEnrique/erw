// chain 1002 (session 44020): /play/ev as it is, in the newspaper look (components/news/Look.tsx); a preview for Samuel's pick, in review
import type { Metadata } from "next";
import { Look } from "@/components/news/Look";
import EvPage from "@/app/play/ev/page";

export const metadata: Metadata = { title: "Look: should your family get an EV?", robots: { index: false, follow: false } };
export default function Page() { return <Look at="ev"><EvPage /></Look>; }
