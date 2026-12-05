// Session 12213 (chain 800, the payload mend; Samuel's word of 4 December 2026: batteries are out of the review, and no
// battery, storage, seller or game name is in what a reviewer's browser receives). Does this request carry the internal
// view's cookie? The test is the proxy's own (lib/release.ts: COOKIE, compared with cookieOpens in constant time against
// INTERNAL_COSTS_TOKEN), read on the server from the request. The reviewer's cookie (lib/reviewer.ts) and the readable
// erw_view cookie (components/Internal.tsx) open nothing here.
//
// Only a page that is drawn for each request may call this: it reads the request's cookies, so a page drawn once and
// cached would become drawn for each request. The Grid tool (/grid) is drawn for each request already, since it reads
// its address's query (grid, view, region and the rest), so reading the cookie there costs no cache. The data reads under
// it keep their own cache (lib/supabase.ts: next.revalidate on every fetch).
import "server-only";
import { cache } from "react";
import { cookies } from "next/headers";
import { COOKIE, cookieOpens } from "@/lib/release";

/** True only when the request holds the internal view's httpOnly cookie and it matches INTERNAL_COSTS_TOKEN. Asked once a request. */
export const internalRequest = cache(async (): Promise<boolean> => {
  const have = (await cookies()).get(COOKIE)?.value;
  return cookieOpens(have, process.env.INTERNAL_COSTS_TOKEN);
});
