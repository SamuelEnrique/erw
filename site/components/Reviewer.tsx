"use client";
// Session 12201 (chain 800, part B): is this browser a reviewer's (lib/reviewer.ts)? The reviewer's cookie is httpOnly,
// so the page asks /api/reviewer once a document and keeps the answer.
//
// Session 12210 (chain 800, hostile read item 10, Samuel's word of 4 December 2026: "reviewer status decided on the
// server, so no battery, storage, seller or game name is in the HTML a reviewer receives"): the default is inverted.
// Until 12210 the answer was false on the server and until /api/reviewer answered, so the HTML every browser received
// (the server renders a page once and caches it) carried the visitor's menu, with "Batteries", "Home battery game" and
// "The EV game" in it, and a reviewer's browser redrew it only once scripts ran (rows R1-menu and D4). The answer now
// has three values: "unknown" on the server and until the answer comes, "reviewer", and "visitor". useReviewer() is
// true unless the answer is "visitor", so the HTML a server renders is the reviewer's view, the narrowest, and the
// fuller views are added in the browser: the visitor's once /api/reviewer answers "not a reviewer", the internal view
// at once (components/Internal.tsx reads its readable cookie; every caller writes useReviewer() && !internal). A
// failed answer leaves "unknown": the reviewer's view, never a wider one.
import { useSyncExternalStore } from "react";

export type ReviewerState = "unknown" | "reviewer" | "visitor";

let state: ReviewerState = "unknown";
let asked = false;
const listeners = new Set<() => void>();

function ask() {
  if (asked || typeof window === "undefined") return;
  asked = true;
  fetch("/api/reviewer", { credentials: "same-origin", cache: "no-store" })
    .then((r) => (r.ok ? r.json() : null))
    .then((j: { reviewer?: boolean } | null) => {
      if (!j || typeof j.reviewer !== "boolean") return;  // no answer: "unknown" stays, the reviewer's view
      state = j.reviewer ? "reviewer" : "visitor";
      listeners.forEach((f) => f());
    })
    .catch(() => { /* no answer: "unknown" stays, the reviewer's view */ });
}

const subscribe = (f: () => void) => {
  listeners.add(f);
  ask();
  return () => { listeners.delete(f); };
};

/** The answer as it stands: "unknown" on the server and until /api/reviewer answers. GateRestore acts on "reviewer"
 * alone, since what it does to the page cannot be undone when the answer turns out "visitor". */
export function useReviewerState(): ReviewerState {
  return useSyncExternalStore(subscribe, () => state, () => "unknown");
}

/** True on the server, while the answer is unknown, and for a reviewer; false only once /api/reviewer has answered
 * that this browser is not a reviewer's. */
export function useReviewer(): boolean {
  return useReviewerState() !== "visitor";
}
