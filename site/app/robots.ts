// Session 30075 (chain 970): /robots.txt, naming the open pages only (lib/openpages.ts).
import type { MetadataRoute } from "next";
import { robotsRules, siteAddress } from "@/lib/openpages";

export default function robots(): MetadataRoute.Robots {
  return { rules: { userAgent: "*", ...robotsRules() }, sitemap: `${siteAddress()}/sitemap.xml` };
}
