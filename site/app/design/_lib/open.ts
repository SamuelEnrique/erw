// Chain 985 (session 33064): the pages of the site's own menu less those the launch audit of 22 December 2026 marks "Not for 4 January" (docs/reviews/launch-audit-2026-12-22.md, "The three sorts").
import { GROUPS } from "@/lib/pages";
const NOT = ["/thesis", "/datacenters", "/deals", "/start", "/equities", "/contracts", "/shoulder", "/attention", "/digest", "/roundup", "/data/standard", "/data/licenses", "/subscribe", "/home/v2", "/severance/finder"];
const held = (h: string) => NOT.some((n) => h === n || h.startsWith(`${n}/`) || h.startsWith(`${n}?`)) || h.includes("view=allgrids");
export const OPEN = GROUPS.flatMap((g) => [...g.pages, ...(g.sub?.pages ?? [])].filter((p) => !held(p.href)).map((p) => ({ href: p.href, label: p.label, line: p.line, group: g.label }))).filter((p, i, a) => a.findIndex((q) => q.href === p.href) === i);
