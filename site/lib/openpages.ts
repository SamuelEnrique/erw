// Energy Research Warehouse (ERW) site, session 30075 (chain 970; Samuel's yes of 22 December 2026, docs/reviews/rulings-2026-12-22.md): what
// robots.txt and the site map name: the open pages and no other. Both read the one release list (lib/release.ts), so a page's line set to
// "live" puts it in both, and a page in review is named in neither.
import type { Group } from "./pages";
import { RELEASE, isLive } from "./release";

/** The site's address: the production domain as Vercel gives it to a build, else today's. */
export const siteAddress = (): string => `https://${process.env.VERCEL_PROJECT_PRODUCTION_URL || "erw-flame.vercel.app"}`;

/** The addresses of the release list that are open, in the list's order. */
export const openPages = (): string[] => Object.keys(RELEASE).filter((p) => RELEASE[p] === "live");

/** Whether the site is open: from the day the first page beyond the demos is. From that day a visitor may download a public table (Samuel's
 *  yes of 22 December 2026, session 30076); until then the download answers the internal view alone. A held table is refused by name always. */
export const siteOpen = (): boolean => openPages().some((p) => p !== "/demos" && !p.startsWith("/demos/"));

/** robots.txt's rules: each open page, with its query and what stands open under it; nothing else. A line in review under an open page is
 *  shut again by its own line: the longest rule that fits an address decides (RFC 9309). The files a page is drawn with stay readable. */
export function robotsRules(): { allow: string[]; disallow: string[] } {
  const open = openPages();
  const allow = open.flatMap((p) => (p === "/" ? ["/$", "/?"] : [`${p}$`, `${p}?`, ...(isLive(`${p}/any`) ? [`${p}/`] : [])]));
  const shut = Object.keys(RELEASE).filter((p) => RELEASE[p] !== "live" && open.some((o) => o !== "/" && p.startsWith(`${o}/`)));
  return { allow: allow.length ? [...allow, "/_next/"] : [], disallow: ["/", ...shut] };
}

/** Session 30077 (Samuel's yes of 22 December 2026 to the launch audit's question 9): once the site is open, the menu and Home's text name a
 *  page only while its line is live, and it returns to both as it opens. Until the site is open everything is named, as before. */
export const named = (href: string): boolean => !siteOpen() || isLive(href);

/** The menu a visitor sees: each group with its named pages; a group or a sub-group left with none is out. */
export function namedMenus(groups: Group[]): Group[] {
  return groups
    .map((g) => {
      const { sub, ...rest } = g;
      const under = sub ? { ...sub, pages: sub.pages.filter((p) => named(p.href)) } : undefined;
      return { ...rest, pages: g.pages.filter((p) => named(p.href)), ...(under?.pages.length ? { sub: under } : {}) };
    })
    .filter((g) => g.pages.length || g.sub);
}

/** A sentence of the parts whose page is named: "the lead: one, two and three.", or null when none is. */
export function namedLine(lead: string, parts: [string, string][]): string | null {
  const own = parts.filter(([href]) => named(href)).map(([, words]) => words);
  if (!own.length) return null;
  return `${lead}: ${own.length < 2 ? own[0] : `${own.slice(0, -1).join(", ")}${own.length > 2 ? "," : ""} and ${own[own.length - 1]}`}.`;
}
