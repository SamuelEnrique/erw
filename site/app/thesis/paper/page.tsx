// Chain 1012 (session 44118, 30 December 2026): the address of the Thesis Builder's new front page, the newspaper look of
// chain 1002. It leads to /thesis?look=paper, where the internal view draws it; /thesis itself is drawn as before. The
// address is under /thesis, which is in review: a visitor and a reviewer meet what /thesis shows them.
import type { Metadata } from "next";
import { redirect } from "next/navigation";

export const metadata: Metadata = { title: "Thesis Builder, the paper look", robots: { index: false, follow: false } };
export const dynamic = "force-dynamic";

export default function ThesisPaper() {
  redirect("/thesis?look=paper");
}
