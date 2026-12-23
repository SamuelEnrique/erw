"use client";
// Session 67: is this browser in the internal view of the release gate (lib/release.ts)? /internal/unlock sets a
// readable cookie beside the httpOnly one the proxy checks; this reads it after the page loads, so the page a server
// renders (and caches) is never the internal view, and an internal browser redraws its links and menu once.
// Session 12210 (chain 800, hostile read item 10, Samuel's word of 4 December 2026): the page a server renders is now the
// reviewer's view (components/Reviewer.tsx: useReviewer() is true until /api/reviewer answers otherwise); every caller
// writes useReviewer() && !internal, so the internal view still replaces it at the first render after hydration.
import { useSyncExternalStore, type ReactNode } from "react";
import { VIEW } from "@/lib/release";

const subscribe = () => () => {};
const read = () => document.cookie.split(";").some((c) => c.trim() === `${VIEW}=internal`);

export function useInternal(): boolean {
  return useSyncExternalStore(subscribe, read, () => false);
}

/** Session 30045 (row C990-38): words for the people who build the site, not for its visitors: which session or ruling made a
 *  choice. Drawn in the internal view alone; the choice, its default and its source are everybody's. */
export function InternalOnly({ children }: { children: ReactNode }) {
  return useInternal() ? <>{children}</> : null;
}
