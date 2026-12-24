import type { ReactNode } from "react";
import { isLive } from "@/lib/release";

// Session 30032 (chain 970, row C990-5): the last words of a page's source line. Seven pages wrote "This page is in
// review" out by hand, so a page opened to visitors would still have said it. The words now follow the page's own line
// in lib/release.ts: said while it is in review, gone the day it is live. That a page reads its own copy of a table
// stays true either way and stays said.
export function InReview({ page, copy, children }: { page: string; copy?: string; children?: ReactNode }) {
  const live = isLive(page);
  if (live && !copy) return null;
  return <> This page {live ? "" : "is in review"}{copy ? <>{live ? "" : " and "}reads the site&apos;s own copy of {copy}</> : null}{children}.</>;
}
