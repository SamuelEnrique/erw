// Session 12213 (chain 800, the payload mend; Samuel's word of 4 December 2026: batteries are out of the review). The
// server's own wrapper for what only the internal view is drawn: the Grid tool's Batteries section, its battery prose,
// columns, hovers and table names, and its internal notes (the decisions blocks, the pointers to closed pages).
//
// Until this session those were wrapped in ReviewerSwitch and NotForReviewer (components/grid/ReviewerSafe.tsx), client
// components that hid them at render time. A server component that hands children to a client component serialises them
// into the page's payload (the self.__next_f.push chunks in the HTML), drawn or not, so every battery word still reached
// a reviewer's browser. This wrapper is a server component: it asks the request (lib/internalview.ts) and returns its
// children only for the internal view, and `otherwise` for every other request. What it does not return is never
// rendered and never serialised, so it is absent from the HTML and the payload a reviewer, or any browser without the
// internal cookie, receives.
//
// A server component never passes content into ReviewerSafe's wrappers (tests/test_session12213_grid_payload.py); those
// stay for client components alone, whose children live in their own scripts and not in the payload.
import type { ReactNode } from "react";
import { internalRequest } from "@/lib/internalview";

/** Draws its children for the internal view, and `otherwise` (nothing when it is left out) for any other request. */
export async function InternalOnly({ otherwise = null, children }: { otherwise?: ReactNode; children: ReactNode }) {
  return <>{(await internalRequest()) ? children : otherwise}</>;
}
