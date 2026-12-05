// Energy Research Warehouse (ERW) site, chain 800, session 13012 (G1 and P8; the design is written in lib/fullpaths.ts). Is
// this render the internal view's form of a cached page? A cached page (app/data/page.tsx, app/terms/page.tsx,
// app/data/methods/[slug]/page.tsx, app/grid/caiso/alerts/page.tsx) cannot read the request's cookie without becoming
// drawn for each request, so it reads this mark instead: false when the page is built as itself (the reviewer's form,
// the only one its cache holds), true only when app/internal/full/[...path]/page.tsx, having checked the internal cookie,
// marks the render before it draws the page. The mark lives for one request (React's cache), so no other request sees it.
import "server-only";
import { cache } from "react";

const box = cache((): { full: boolean } => ({ full: false }));

/** Mark this request's render as the internal view's (app/internal/full/[...path]/page.tsx alone calls it, after the
 *  internal cookie is checked). */
export function markFullView(): void {
  box().full = true;
}

/** True only in a render marked by markFullView: the internal view's form of a cached page. */
export function fullView(): boolean {
  return box().full;
}
