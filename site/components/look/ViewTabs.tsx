// Chain 820 (session 12801, the personal laptop): the look parts (docs/reviews/scv-2026-12-04/look-parts.md).
// ViewTabs: a tool's views as plain text tabs, the current one in ink with a cardinal underline, the others in the
// captions grey. No box, no band, no pill. A tab with an address is a link through the release gate (SiteLink) and the
// current one carries aria-current="page"; a tab without one is a button that calls onSelect and carries aria-pressed.
import { SiteLink } from "@/components/SiteLink";

export type ViewTab = { key: string; label: string; href?: string };

export type ViewTabsProps = {
  /** the views, in the order they are read */
  tabs: ViewTab[];
  /** the key of the view shown now */
  current: string;
  /** the name a screen reader gives the row ("Datacenters views") */
  label: string;
  /** for tabs without an address: called with the chosen key */
  onSelect?: (key: string) => void;
};

const BASE = "inline-flex min-h-[44px] items-center border-b-2 px-0 text-sm no-underline";
const ON = "border-accent text-ink font-medium";
const OFF = "border-transparent text-muted hover:text-ink";

export function ViewTabs({ tabs, current, label, onSelect }: ViewTabsProps) {
  return (
    <nav aria-label={label} data-look="view-tabs" className="border-b border-rule">
      <ul className="-mb-px flex flex-wrap gap-x-6">
        {tabs.map((t) => {
          const on = t.key === current;
          const cls = `${BASE} ${on ? ON : OFF}`;
          return (
            <li key={t.key}>
              {t.href !== undefined
                ? <SiteLink href={t.href} aria-current={on ? "page" : undefined} data-view={t.key} className={cls}>{t.label}</SiteLink>
                : <button type="button" aria-pressed={on} data-view={t.key} className={`${cls} cursor-pointer bg-transparent`} onClick={onSelect ? () => onSelect(t.key) : undefined}>{t.label}</button>}
            </li>
          );
        })}
      </ul>
    </nav>
  );
}
