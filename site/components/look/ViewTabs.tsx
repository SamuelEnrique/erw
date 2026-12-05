"use client";
// Chain 820 (session 12801, the personal laptop): the look parts (docs/reviews/scv-2026-12-04/look-parts.md).
// ViewTabs: a tool's views as plain text tabs, the current one in ink with a cardinal underline, the others in the
// captions grey. No box, no band, no pill. A tab with an address is a link through the release gate (SiteLink) and the
// current one carries aria-current="page"; a tab without one is a button that calls onSelect and carries aria-pressed.
// Session 12814: a tab a reviewer may not open (a held grid) is named in reviewerHides and is not drawn for a reviewer,
// as the Datacenters tabs do (app/cost-of-power/Tabs.tsx). The reviewer's view hides held grids' segments by CSS keyed
// on nav[data-segments] (app/globals.css); these tabs do not carry that mark, so a page that moves a picker of grids to
// ViewTabs names the held grids here, or they show to a reviewer. Like every reviewer check it is decided in the
// browser: the HTML a server sends first is the visitor's.
import { SiteLink } from "@/components/SiteLink";
import { useInternal } from "@/components/Internal";
import { useReviewer } from "@/components/Reviewer";

/** Chain 800 (the Grid's look B, session 13041): `title`, when given, is the tab's hover (a grid's full name, as the
 *  boxed picker it replaces carried); no tab without it changes. */
export type ViewTab = { key: string; label: string; href?: string; title?: string };

export type ViewTabsProps = {
  /** the views, in the order they are read */
  tabs: ViewTab[];
  /** the key of the view shown now */
  current: string;
  /** the name a screen reader gives the row ("Datacenters views") */
  label: string;
  /** for tabs without an address: called with the chosen key */
  onSelect?: (key: string) => void;
  /** keys a reviewer may not open (held grids: "pjm", "miso", "nyiso", "isone"): not drawn in a reviewer's view */
  reviewerHides?: string[];
};

/** The tabs drawn: all of them, less those a reviewer may not open when the browser is a reviewer's. */
export function visibleTabs(tabs: ViewTab[], hides: string[] | undefined, reviewer: boolean): ViewTab[] {
  return reviewer && hides?.length ? tabs.filter((t) => !hides.includes(t.key)) : tabs;
}

// no-underline! as well: `.brand-a li a` (app/tokens.css, imported outside the layers like globals.css) underlines a
// link in a list item, and each tab is one
const BASE = "inline-flex min-h-[44px] items-center border-b-2 px-0 text-sm no-underline!";
// session 12821, from window 3's pictures: every tab drew cardinal. `a { color: var(--color-accent) }` in
// app/globals.css stands outside the cascade layers, so it wins over every color class a link carries (its own comment
// says so); the tabs' colors carry Tailwind's important mark, the one thing that wins over it.
const ON = "border-accent text-ink! font-medium";
const OFF = "border-transparent text-muted! hover:text-ink!";
// session 12821: the brand's rule for a button that is not pressed (`.brand-a button[type="button"]:not([aria-pressed="true"])`,
// app/tokens.css) sets an ink color, a grey edge and a fog hover, and outranks a class: a tab drawn as a button would
// carry a grey underline. Its own look wins with Tailwind's important mark.
const OFF_BUTTON = "border-transparent! text-muted! hover:text-ink! hover:bg-transparent!";

export function ViewTabs({ tabs, current, label, onSelect, reviewerHides }: ViewTabsProps) {
  const internal = useInternal();
  const reviewer = useReviewer() && !internal;
  const shown = visibleTabs(tabs, reviewerHides, reviewer);
  return (
    <nav aria-label={label} data-look="view-tabs" className="border-b border-rule">
      <ul className="-mb-px flex flex-wrap gap-x-6">
        {shown.map((t) => {
          const on = t.key === current;
          const cls = `${BASE} ${on ? ON : OFF}`;
          return (
            <li key={t.key}>
              {t.href !== undefined
                ? <SiteLink href={t.href} aria-current={on ? "page" : undefined} title={t.title} data-view={t.key} className={cls}>{t.label}</SiteLink>
                : <button type="button" aria-pressed={on} data-view={t.key} className={`${cls} cursor-pointer bg-transparent ${on ? "" : OFF_BUTTON}`} onClick={onSelect ? () => onSelect(t.key) : undefined}>{t.label}</button>}
            </li>
          );
        })}
      </ul>
    </nav>
  );
}
