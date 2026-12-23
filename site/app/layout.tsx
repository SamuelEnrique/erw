import type { Metadata } from "next";
import { Inter } from "next/font/google";
import { SiteLink as Link } from "@/components/SiteLink";  // session 46: no prefetch on /severance/lease
import { Wordmark } from "@/components/Wordmark";
import { Nav } from "@/components/Nav";
import { GateRestore } from "@/components/GateRestore";
import { Usage } from "@/components/Usage";  // session 177: the usage counts, with no cookie (docs/methods/usage_counts.md)
import { MarkCard } from "@/components/MarkCard";  // session 30043: a chart whose marks speak through a <title> answers a finger
import { ScrollRegions } from "@/components/ScrollRegions";  // session 412: a scrolling table is one stop of the keyboard (WCAG 2.1.1)
import { TipPlace } from "@/components/largeload/TipPlace";  // session 7600: an open hover's box is kept inside the window
import "./globals.css";

const body = Inter({ variable: "--font-body", subsets: ["latin"] });

export const metadata: Metadata = {
  title: { default: "ERW", template: "%s | ERW" }, // session 21: the full name only on the home page and /about
  description:
    "The live, citable record of the US energy system: prices, flows, projects, deals and policy across power, gas, oil, nuclear, renewables, storage and transmission.",
};


export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" className={`${body.variable} antialiased`}>
      <body className="min-h-screen bg-paper text-ink flex flex-col">
        <header className="border-b border-rule">
          {/* session 268: the first stop of the keyboard, hidden until it has the focus (WCAG 2.4.1); session 270 moved it
              inside the header, the page's chrome, where it stood outside it on every page */}
          <a href="#content" className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-2 focus:z-50 focus:bg-paper focus:px-3 focus:py-2 focus:text-ink focus:underline">Skip to content</a>
          <div className="mx-auto max-w-6xl px-4 py-3 flex flex-wrap items-baseline gap-x-6 gap-y-2">
            {/* session 411: not prefetched. A prefetch of the home page carries React's preload of its chart of the day (a
                156 KB picture), so every page that shows this link fetched that picture too (Lighthouse, internal view) */}
            <Link href="/" prefetch={false} className="self-center no-underline" aria-label="ERW, home">
              <Wordmark />
            </Link>
            <Nav />
          </div>
        </header>
        <main id="content" tabIndex={-1} className="mx-auto w-full max-w-6xl flex-1 px-4 py-6 focus:outline-none">{children}</main>
        <GateRestore />
        <Usage />
        <ScrollRegions />
        <MarkCard />
        <TipPlace />
        <footer className="border-t border-rule">
          <div className="mx-auto max-w-6xl px-4 py-4 text-xs text-muted">
            Every number on this site is read from the ERW tables and names the table it came from. Public tables only.{" "}
            <Link href="/data" gate="quiet">Data and methods</Link>. <Link href="/terms">Terms</Link>. <Link href="/privacy">Privacy</Link>.{/* session 72: while /data is in review, greyed with no label; session 177: /privacy beside Terms */}
          </div>
        </footer>
      </body>
    </html>
  );
}
