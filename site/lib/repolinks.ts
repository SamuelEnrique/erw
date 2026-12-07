// Energy Research Warehouse (ERW) site, chain 800, session 13012 (Samuel's word of 5 December 2026, item P8: "no repository
// link in a reviewer's view"; hostile read row P8: /terms carried the public GitHub repository's link). The design is
// written in lib/fullpaths.ts: a reviewer's page is built without the repository's links and addresses, and the internal
// view's keeps them.
//
// A link into the repository, as a reviewer's page draws it: the site's own page for the file where it has one a reviewer
// may open (a method note, docs/methods/<x>.md, is /data/methods/<x>), else the link's words alone, unlinked. An address
// of the repository written as text (a codebook's source_url, the license record's line) becomes the file's path in the
// repository, which names the file and links nowhere. Pure: no fs, no cookies, so the node and Python tests read it.
//
// Chain 805, session 14503 (window 1's reviewer link audit of 6 December 2026, faults F6 and F7: on /terms four reports
// linked /data/methods/forecast and /data/methods/thesis_builder, which answer 404): a method note has a page only when
// the build bundled it. site/scripts/build-content.mjs leaves the internal notes out (INTERNAL_METHODS), and
// app/data/methods/[slug]/page.tsx serves exactly the keys of the bundle's methods (generateStaticParams, dynamicParams
// false), so a note that is not a key has no page, whatever lib/reviewer.ts allows. sitePageOf asks the same list, and
// every caller (repoHref on /terms and in the regions section, withoutRepoLinks on a method note) draws the words alone.
import docs from "@/content/docs.json";
import site from "@/data/site.json";
import { reviewerMay } from "@/lib/reviewer";

/** The method notes the site serves: the keys of the content bundle's methods, the one list /data/methods/[slug] builds
 *  its pages from. */
const SERVED_METHODS: Record<string, unknown> = (docs as unknown as { methods?: Record<string, unknown> }).methods ?? {};

/** Does /data/methods/<slug> exist on this build? */
export function methodServed(slug: string): boolean {
  return Object.prototype.hasOwnProperty.call(SERVED_METHODS, slug);
}

export const REPO = site.repository;
const NAME = REPO.replace(/\/+$/, "").split("/").pop() ?? "erw";
/** An address of the repository, with or without its scheme, its file path (after blob/main/, tree/main/ or raw/main/)
 *  in group 1. Any owner: the check is the repository's name on github.com. */
const REPO_URL = new RegExp(`(?:git\\+)?(?:https?://)?github\\.com/[A-Za-z0-9_.-]+/${NAME}(?![A-Za-z0-9_-])(?:\\.git)?(?:/(?:blob|tree|raw)/main/([^\\s"'<>)#?]*))?[^\\s"'<>)]*`, "g");

/** Is this an address of the repository? */
export function isRepoUrl(url: string): boolean {
  REPO_URL.lastIndex = 0;
  return REPO_URL.test(url);
}

/** The site's page for a repository file, when there is one a reviewer may open; else null. A method note the build
 *  did not bundle has no page (session 14503): null, and the caller draws the link's words alone. */
export function sitePageOf(file: string): string | null {
  const [f, hash] = file.split("#");
  let page: string | null = null;
  const m = /^docs\/methods\/([\w-]+)\.md$/.exec(f);
  if (m && methodServed(m[1])) page = `/data/methods/${m[1]}`;
  if (f === "docs/datastandard.md") page = "/data/standard";
  return page && reviewerMay(page) ? `${page}${hash ? `#${hash}` : ""}` : null;
}

function fileOf(url: string): string {
  REPO_URL.lastIndex = 0;
  const m = REPO_URL.exec(url);
  return m?.[1] ? decodeURIComponent(m[1]) : "";
}

/** Where a link goes on a reviewer's page: unchanged unless it is the repository's; the repository's file's site page, or
 *  null (draw the words alone). */
export function repoHref(href: string): string | null {
  if (!isRepoUrl(href)) return href;
  return sitePageOf(fileOf(href));
}

/** A text with every address of the repository written as the file's path ("docs/methods/x.md"), or as "the ERW's code"
 *  for the repository itself. */
export function withoutRepoText(text: string): string {
  REPO_URL.lastIndex = 0;
  return text.replace(REPO_URL, (u, file: string | undefined) => (file ? decodeURIComponent(file) : "the ERW's code"));
}

/** A rendered HTML (a method note) as a reviewer's page draws it: each link into the repository goes to the file's site
 *  page or is its words alone, in a span that keeps the file's path (data-repo-file); then any address left in its
 *  text is the file's path. */
export function withoutRepoLinks(html: string, keep = false): string {
  if (keep) return html;   // the internal view's form (lib/fullview.ts): the links stay
  const linked = html.replace(/<a\s([^>]*?)href="([^"]*)"([^>]*)>([\s\S]*?)<\/a>/g, (whole, pre: string, href: string, post: string, words: string) => {
    const raw = href.replace(/&amp;/g, "&");
    if (!isRepoUrl(raw)) return whole;
    const page = repoHref(raw);
    const inner = withoutRepoText(words);
    if (page) return `<a ${pre}href="${page}"${post}>${inner}</a>`;
    return `<span data-repo-file="${fileOf(raw).replace(/"/g, "&quot;")}">${inner}</span>`;
  });
  return withoutRepoText(linked);
}
