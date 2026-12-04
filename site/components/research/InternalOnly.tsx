"use client";
// Energy Research Warehouse (ERW) site, session 12600 (chain 810): a part of /research drawn in the internal view only.
// The request form, the requests, the Digest's chart of the day, the week's chart by the rule, the scanner's group and
// the chart archive stay on the page as they were (nothing the page had is dropped), for the internal view: a
// reviewer's page is today's finding, the days before it and the library. The page a server builds is the reader's;
// an internal browser draws these once it has read its own cookie (components/Internal.tsx).
import type { ReactNode } from "react";
import { useInternal } from "@/components/Internal";

export function InternalOnly({ children }: { children: ReactNode }) {
  return useInternal() ? <div data-internal-only="1">{children}</div> : null;
}
