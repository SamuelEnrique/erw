"use client";
// Session 67: in the internal view of the release gate, the links that rendered markdown drew as greyed text
// (lib/markdown.ts, gateLinks) are links again. A visitor's page is untouched.
// Session 12201 (chain 800, part B): for a reviewer (lib/reviewer.ts), such a link to a listed page is a link again, and
// any other loses its "in review" label and its grey and stays text.
import { usePathname } from "next/navigation";
import { useEffect } from "react";
import { useInternal } from "@/components/Internal";
import { useReviewer } from "@/components/Reviewer";
import { reviewerMay } from "@/lib/reviewer";

export function GateRestore() {
  const internal = useInternal();
  const reviewer = useReviewer() && !internal;
  const path = usePathname();
  useEffect(() => {
    if (!internal && !reviewer) return;
    document.querySelectorAll<HTMLElement>("span[data-gate-href]").forEach((s) => {
      s.querySelector(".gate-label")?.remove();
      if (reviewer && !reviewerMay(s.dataset.gateHref!)) {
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
