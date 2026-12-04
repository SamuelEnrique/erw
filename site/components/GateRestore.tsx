"use client";
// Session 67: in the internal view of the release gate, the links that rendered markdown drew as greyed text
// (lib/markdown.ts, gateLinks) are links again. A visitor's page is untouched.
// Session 12201 (chain 800, part B): for a reviewer (lib/reviewer.ts), such a link to a listed page is a link again, and
// any other loses its "in review" label and its grey and stays text.
import { usePathname } from "next/navigation";
import { useEffect } from "react";
import { useInternal } from "@/components/Internal";
import { useReviewer } from "@/components/Reviewer";
import { NEVER, reviewerMay } from "@/lib/reviewer";

export function GateRestore() {
  const internal = useInternal();
  const reviewer = useReviewer() && !internal;
  const path = usePathname();
  // session 12206 (chain 800): a reviewer's page carries data-reviewer on <html>, so app/globals.css hides the held grids'
  // choices (the Grid tool's picker, the Datacenters page's grid list): PJM stays internal, and MISO, NYISO and ISO-NE too
  useEffect(() => {
    if (reviewer) document.documentElement.dataset.reviewer = "1";
    else delete document.documentElement.dataset.reviewer;
  }, [reviewer]);
  useEffect(() => {
    if (!internal && !reviewer) return;
    document.querySelectorAll<HTMLElement>("span[data-gate-href]").forEach((s) => {
      s.querySelector(".gate-label")?.remove();
      if (reviewer && !reviewerMay(s.dataset.gateHref!)) {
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
  }, [internal, reviewer, path]);
  return null;
}
