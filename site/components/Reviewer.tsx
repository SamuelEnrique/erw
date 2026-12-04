"use client";
// Session 12201 (chain 800, part B): is this browser a reviewer's (lib/reviewer.ts)? The reviewer's cookie is httpOnly,
// so the page asks /api/reviewer once a document and keeps the answer. Until it answers, and for every other browser,
// the answer is false: the page a server renders (and caches) is always the visitor's view, and a reviewer's browser
// redraws its menu and links once, as the internal view's does (components/Internal.tsx).
import { useSyncExternalStore } from "react";

let known = false;
let asked = false;
const listeners = new Set<() => void>();

function ask() {
  if (asked || typeof window === "undefined") return;
  asked = true;
  fetch("/api/reviewer", { credentials: "same-origin", cache: "no-store" })
    .then((r) => (r.ok ? r.json() : { reviewer: false }))
    .then((j: { reviewer?: boolean }) => {
      known = j.reviewer === true;
      if (known) listeners.forEach((f) => f());
    })
    .catch(() => { /* no answer: the visitor's view */ });
}

const subscribe = (f: () => void) => {
  listeners.add(f);
  ask();
  return () => { listeners.delete(f); };
};

export function useReviewer(): boolean {
  return useSyncExternalStore(subscribe, () => known, () => false);
}
