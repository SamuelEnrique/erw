"use client";
// Session 12210 (chain 800, hostile read G1 to G5; Samuel's word of 4 December 2026: batteries are out of the review, and
// no battery tool, section or prose is shown to a reviewer). The Grid tool's views are drawn on the server and cached
// the same for every visitor, so a server component cannot tell a reviewer's browser from another. This wrapper can:
// it reads useReviewer (components/Reviewer.tsx), which answers true while the server draws the page and until
// /api/reviewer has answered, so what it hides is absent from the HTML every browser first receives, and a visitor's
// browser draws it once the answer is no. The internal view sees everything, as the network component does.
// Session 12213 (chain 800, the payload mend): for client components only (app/network/MapDecisions.tsx, MapPrice.tsx).
// Children a server component hands to these wrappers are serialised into the page's payload (the self.__next_f.push
// chunks in the HTML) even when they are not drawn, so a server component uses components/grid/InternalOnly.tsx, which
// decides on the server and leaves out of the payload what it does not draw (tests/test_session12213_grid_payload.py).
import type { ReactNode } from "react";
import { useInternal } from "@/components/Internal";
import { useReviewer } from "@/components/Reviewer";

/** True when the page must be drawn for a reviewer: a reviewer's browser, or any browser before /api/reviewer answers. */
export function useReviewerView(): boolean {
  const internal = useInternal();
  return useReviewer() && !internal;
}

/** Draws `reviewer` for a reviewer (nothing when it is left out) and the children for everyone else. */
export function ReviewerSwitch({ reviewer = null, children }: { reviewer?: ReactNode; children: ReactNode }) {
  return <>{useReviewerView() ? reviewer : children}</>;
}

/** Draws its children for everyone but a reviewer. */
export function NotForReviewer({ children }: { children: ReactNode }) {
  return <ReviewerSwitch>{children}</ReviewerSwitch>;
}
