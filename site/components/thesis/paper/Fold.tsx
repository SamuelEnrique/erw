"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44004): a long list that shows its first rows on a phone and opens on a
// tap. On a wide screen every row stands (news.css draws the button only under 900 px), and every row is in the page.
import { useState, type ReactNode } from "react";

/** A phone shows the first five; where the list marks the rows it hides itself (data-deep), `rest` is how many. */
export function Fold({ children, n, what, className, rest, say }: { say?: string; children: ReactNode; n: number; what: string; className?: string; rest?: number }) {
  const [open, setOpen] = useState(false), more = rest ?? n - 5;
  const button = open || more < 1 ? null : <button type="button" className="more" onClick={() => setOpen(true)}>{say ? say : more === 1 ? `Show one more` : `Show the other ${more} ${what}`}</button>;
  // a button that opens notes inside the list stands before it; one that adds rows stands where they will come
  return (
    <>
      {say ? button : null}
      <div className={className} data-fold={open || more < 1 ? undefined : rest === undefined ? 1 : 2}>{children}</div>
      {say ? null : button}
    </>
  );
}
