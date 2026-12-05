import type { Metadata } from "next";
import { Brand } from "@/components/Brand";
import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { notFound } from "next/navigation";
import { DOCS, render } from "@/lib/markdown";
import { Codebook } from "@/components/Codebook";
import { noteTitle } from "@/lib/notetitle";  // session 13508 (first-visit /data FD33): the note's own title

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
  return (
    <Brand>
      <p className="mb-4 text-sm">
        <Link href="/data#methods">Data and methods</Link>
      </p>
      <article className="prose-erw" dangerouslySetInnerHTML={{ __html: render(md, `docs/methods/${slug}.md`) }} />
      {/* chain 630: the variables of the public tables this note documents, under what the page showed before */}
      <Codebook slug={slug} />
    </Brand>
  );
}
