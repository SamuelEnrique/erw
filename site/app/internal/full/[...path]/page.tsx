// Energy Research Warehouse (ERW) site, chain 800, session 13012 (G1 and P8; the design is written in lib/fullpaths.ts). The
// internal view's form of a cached page a reviewer may open: /data, /terms, /data/methods/<note> and /grid/caiso/alerts,
// each built as itself for the reviewer (no repository link or address, lib/repolinks.ts) and drawn here, on each request,
// with them. The proxy rewrites a request holding a valid internal cookie here (lib/fullpaths.ts fullViewOf); the
// address in the browser stays the page's own. The page answers 404 unless the request holds the internal cookie (the
// proxy never runs under /internal, so the page checks it itself, as lib/internalview.ts reads it), and next.config.ts
// gives every /internal address no store, no index and no referrer.
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { internalRequest } from "@/lib/internalview";
import { markFullView } from "@/lib/fullview";
import Data, { metadata as dataMeta } from "@/app/data/page";
import Terms, { metadata as termsMeta } from "@/app/terms/page";
import Alerts, { metadata as alertsMeta } from "@/app/grid/caiso/alerts/page";
import Method, { generateMetadata as methodMeta } from "@/app/data/methods/[slug]/page";

export const dynamic = "force-dynamic";

const NOTE = /^data\/methods\/([A-Za-z0-9_-]+)$/;

export async function generateMetadata({ params }: { params: Promise<{ path: string[] }> }): Promise<Metadata> {
  if (!(await internalRequest())) return { robots: { index: false, follow: false } };
  const p = (await params).path.join("/");
  const note = NOTE.exec(p);
  const meta = p === "data" ? dataMeta : p === "terms" ? termsMeta : p === "grid/caiso/alerts" ? alertsMeta
    : note ? await methodMeta({ params: Promise.resolve({ slug: note[1] }), searchParams: Promise.resolve({}) } as PageProps<"/data/methods/[slug]">) : {};
  return { ...meta, robots: { index: false, follow: false } };
}

export default async function FullView({ params }: { params: Promise<{ path: string[] }> }) {
  if (!(await internalRequest())) notFound();
  const p = (await params).path.join("/");
  markFullView();   // before the page is drawn: the page reads it (lib/fullview.ts)
  if (p === "data") return <Data />;
  if (p === "terms") return <Terms />;
  if (p === "grid/caiso/alerts") return <Alerts />;
  const note = NOTE.exec(p);
  if (note) return <Method params={Promise.resolve({ slug: note[1] })} searchParams={Promise.resolve({})} />;
  notFound();
}
