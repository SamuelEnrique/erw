"use client";
// Energy Research Warehouse (ERW) site, session 13508 (chain 805, first-visit /data FD1): the Download cell of a table in
// the live set. The download route answers only the internal view's cookie (app/api/download/route.ts, until the owner
// rules whether a download is public), so the link is drawn for the internal view alone, as app/demos/ToolLink.tsx does;
// anyone else reads the plain words, and the page a reviewer is sent holds no link that answers 403.
import { useInternal } from "@/components/Internal";

export function DownloadCell({ href }: { href: string }) {
  if (!useInternal()) return <span>On this site</span>;
  return <a href={href}>Download CSV</a>;
}
