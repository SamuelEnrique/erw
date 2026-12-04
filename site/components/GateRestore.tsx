"use client";
// Session 67: in the internal view of the release gate, the links that rendered markdown drew as greyed text
// (lib/markdown.ts, gateLinks) are links again. A visitor's page is untouched.
// Session 12201 (chain 800, part B): for a reviewer (lib/reviewer.ts), such a link to a listed page is a link again, and
// any other loses its "in review" label and its grey and stays text.
import { usePathname } from "next/navigation";
import { useEffect } from "react";
import { useInternal } from "@/components/Internal";
import { useReviewer, useReviewerState } from "@/components/Reviewer";
import { NEVER, reviewerMay } from "@/lib/reviewer";

export function GateRestore() {
  const internal = useInternal();
  // session 12210 (chain 800, hostile read item 10, Samuel's word of 4 December 2026): useReviewer() is now true on the
  // server and until /api/reviewer answers (components/Reviewer.tsx). The mark on <html> follows it, so the held grids'
  // choices stay hidden until the answer comes; the links below are rewritten only for a browser known to be a
  // reviewer's, since a list item removed cannot be put back when the answer is "visitor"
  const reviewer = useReviewer() && !internal;
  const knownReviewer = useReviewerState() === "reviewer" && !internal;
  const path = usePathname();
  // session 12206 (chain 800): a reviewer's page carries data-reviewer on <html>, so app/globals.css hides the held grids'
  // choices (the Grid tool's picker, the Datacenters page's grid list): PJM stays internal, and MISO, NYISO and ISO-NE too
  useEffect(() => {
    if (reviewer) document.documentElement.dataset.reviewer = "1";
    else delete document.documentElement.dataset.reviewer;
  }, [reviewer]);
  useEffect(() => {
    if (!internal && !knownReviewer) return;
    // session 12213 (chain 800): a link to a page NEVER shuts is drawn by the server without its address or its words
    // (lib/markdown.ts, HELD_SPAN), the same for every reader. For a reviewer a list item that is only that span goes,
    // and a list left empty with it; in a sentence the neutral words stay, as plain text. Nothing is restored: the
    // address is not in the page
    if (knownReviewer) {
      document.querySelectorAll<HTMLElement>("span[data-gate-held]").forEach((s) => {
        const li = s.closest("li");
        if (li && li.textContent?.trim() === s.textContent?.trim()) {
          const list = li.parentElement;
          li.remove();
          if (list && list.children.length === 0) list.remove();
          return;
        }
        s.classList.remove("gate-review");
        s.classList.add("gate-plain");
      });
    }
    document.querySelectorAll<HTMLElement>("span[data-gate-href]").forEach((s) => {
      s.querySelector(".gate-label")?.remove();
      if (knownReviewer && !reviewerMay(s.dataset.gateHref!)) {
        // session 12206: a battery, storage or game page is not even named to a reviewer: a list item that is that one
        // link goes, and a list left empty goes with it; in a sentence the words stay, as plain text
        const li = s.closest("li");
        if (NEVER.test(s.dataset.gateHref!) && li && li.textContent?.trim() === s.textContent?.trim()) {
          const list = li.parentElement;
          li.remove();
          if (list && list.children.length === 0) list.remove();
          return;
        }
        s.classList.remove("gate-review");
        s.classList.add("gate-plain");
        return;
      }
      const a = document.createElement("a");
      a.href = s.dataset.gateHref!;
      a.innerHTML = s.innerHTML;
      s.replaceWith(a);
    });
  }, [internal, knownReviewer, path]);
  return null;
}
