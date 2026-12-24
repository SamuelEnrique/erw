// Session 30075 (chain 970): /sitemap.xml, naming the open pages only (lib/openpages.ts).
import type { MetadataRoute } from "next";
import { openPages, siteAddress } from "@/lib/openpages";

export default function sitemap(): MetadataRoute.Sitemap {
  return openPages().map((p) => ({ url: `${siteAddress()}${p === "/" ? "" : p}` }));
}
