"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44004): a long list that shows its first five rows on a phone and opens on a
// tap. On a wide screen every row stands (news.css draws the button only under 900 px), and every row is in the page.
import { useState, type ReactNode } from "react";

export function Fold({ children, n, what, className }: { children: ReactNode; n: number; what: string; className?: string }) {
  const [open, setOpen] = useState(false);
  return (
    <>
      <div className={className} data-fold={open || n <= 5 ? undefined : 1}>{children}</div>
      {open || n <= 5 ? null : <button type="button" className="more" onClick={() => setOpen(true)}>Show the other {n - 5} {what}</button>}
    </>
  );
}
