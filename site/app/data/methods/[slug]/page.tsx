import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { notFound } from "next/navigation";
import { DOCS, render } from "@/lib/markdown";
import { Codebook } from "@/components/Codebook";
import { noteTitle } from "@/lib/notetitle";  // session 13508 (first-visit /data FD33): the note's own title
import { fullView } from "@/lib/fullview";            // chain 800, session 13012 (P8): the internal view's form alone (lib/fullpaths.ts)
import { withoutRepoLinks } from "@/lib/repolinks";

export const dynamicParams = false;

export function generateStaticParams() {
  return Object.keys(DOCS.methods).map((slug) => ({ slug }));
}

export async function generateMetadata({ params }: PageProps<"/data/methods/[slug]">): Promise<Metadata> {
  const slug = (await params).slug;
  return { title: noteTitle(DOCS.methods[slug] ?? "").replace(/`/g, "") || slug };
}

export default async function Method({ params }: PageProps<"/data/methods/[slug]">) {
  const { slug } = await params;
  const md = DOCS.methods[slug];
  if (!md) notFound();
  // chain 800, session 13012 (Samuel's word of 5 December 2026, P8): the note as a reviewer reads it has no link into the
  // repository (a method note's link goes to its page here, another file is its words alone) and no address of it; the
  // internal view's form, drawn at /internal/full/data/methods/<slug> for the internal cookie, keeps them
  const full = fullView();
  return (
    <Brand>
      <p className="mb-4 text-sm">
        <Link href="/data#methods">Data and methods</Link>
      </p>
      <article className="prose-erw" dangerouslySetInnerHTML={{ __html: withoutRepoLinks(render(md, `docs/methods/${slug}.md`), full) }} />
      {/* chain 630: the variables of the public tables this note documents, under what the page showed before */}
      <Codebook slug={slug} full={full} />
    </Brand>
  );
}
