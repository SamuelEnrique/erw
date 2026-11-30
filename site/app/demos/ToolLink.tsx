"use client";
import type { ReactNode } from "react";
import { useInternal } from "@/components/Internal";
import { SiteLink as Link } from "@/components/SiteLink";

/** The way from a demo into its tool. The four demo pages are open to visitors and the tools are not (session 11808, the
 * owner's instruction of 30 November 2026): a visitor is shown the words that stand for it, or nothing, and no link. */
export function ToolLink({ href, children, visitor = null }: { href: string; children: ReactNode; visitor?: ReactNode }) {
  if (!useInternal()) return <>{visitor}</>;
  return <Link href={href}>{children}</Link>;
}
