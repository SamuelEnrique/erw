// Energy Research Warehouse (ERW) site, chain 805 (session 12410, window 3's hostile read, rows R1 and L1): is the reader
// of /research or /research/<week> the internal view? Read on the server from the cookie /internal/unlock sets, compared
// as the proxy compares it (lib/release.ts cookieOpens). Only the internal view reads the battery cards, the battery
// templates and the week's model-and-cost note; a reviewer, and any other reader, reads the page with them left out
// (lib/researchhide.ts). Reading the cookie makes the two pages render on each request; their files are traced with
// them (data/findings/ and the content bundle), and the catalogue's read keeps its hour in the fetch cache.
import "server-only";
import { cookies } from "next/headers";
import { COOKIE, cookieOpens } from "@/lib/release";

export async function internalView(): Promise<boolean> {
  return cookieOpens((await cookies()).get(COOKIE)?.value, process.env.INTERNAL_COSTS_TOKEN);
}
