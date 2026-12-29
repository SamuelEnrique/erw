import { SiteLink as Link } from "@/components/SiteLink";  // session 67: every link passes the release gate
import { Cite } from "@/components/Cite";
import { Section } from "@/components/Section";
import rulesJson from "@/data/severance_rules.json";
import type { PriceBook, PricePoint } from "@/lib/lease";
import { gasMonthMeans, monthMeans } from "@/lib/leaseprices";
import type { Rules } from "@/lib/severance";
import { attempt } from "@/lib/supabase";
import { LeaseTool } from "./LeaseTool";

// Session 45: severance v0.2, the lease tool. The reader's lease file is parsed and taxed in the browser (LeaseTool,
// lib/lease.ts, lib/severance.ts) and never sent to the server; the server sends only the rules and the monthly means of
// the warehouse's EIA daily spot prices, the default prices. An estimate for education and planning, not tax advice.
// Session 46: every link on this page is prefetch={false}, and the shared ones (components/SiteLink) turn prefetch off
// here, so no request fires after a file is loaded.
// Session 239: the lease tab of /severance (lib/tabs.ts). What /severance/lease drew is drawn here, block for block, with
// its promise; the page (app/severance/page.tsx) carries the brand, the sheet and the tabs, and /severance/lease
// redirects to the tab. No link prefetches on /severance (components/SiteLink.tsx, NO_PREFETCH), and the tabs are
// plain anchors, so no request follows a file being loaded.

const rules = rulesJson as unknown as Rules;
const T = "eia_fuel_spot_prices";

export async function LeaseView() {
  const [wti, hh] = await Promise.all([
    attempt(() => monthMeans("eia:wti_cushing", "WTI Cushing", "per barrel", "")),
    attempt(gasMonthMeans),
  ]);
  const prices: PriceBook = { oil: wti.ok ? wti.data : {}, gas: hh.ok ? hh.data : {} };
  const span = (b: Record<string, PricePoint>) => {
    const ks = Object.keys(b).sort();
    return ks.length ? `${ks[0]} to ${ks[ks.length - 1]}` : "none held (enter prices in the file)";
  };
  return (
    <>
      <p className="mb-1 text-sm"><Link href="/severance" prefetch={false}>Severance tax calculator</Link> / the lease tool</p>
      <h1 className="mb-1 text-3xl">Severance tax for a lease: every well, every month</h1>
      <div className="mb-5 max-w-3xl text-sm">
        <p className="mb-2">
          Drop a CSV of your wells&apos; monthly production, or paste the rows. For each well and month the tool computes the state production tax at
          the base rate and with the reduced rates you tick, and flags each rule whose thresholds the well&apos;s own numbers meet, with the statute or
          agency page that states it. Texas, Louisiana and New Mexico, on the same cited rules as the <Link href="/severance" prefetch={false}>calculator</Link>.
        </p>
        <p className="mb-2">
          A Louisiana month is taxed at the rates of its own period: the gas rate and the horizontal well shares of its fiscal year (July to June),
          from July 2022 to June 2027, and the inactive and orphan well rates on each side of 1 October 2024. A Louisiana gas month outside those
          years shows no dollars. Texas&apos;s certified prices are read month by month too. Every New Mexico month is taxed on the one table the rules
          file holds, for September 2026 to August 2027: a month outside it may have owed at another rate.
        </p>
        <p className="mb-2 border-l-2 border-accent pl-2">
          <strong>Your file stays on your computer.</strong> It is read and computed in this browser tab. Nothing in it is sent to this site&apos;s server
          or anywhere else, and nothing is stored: close the tab and it is gone. The results download is made in the browser too.
        </p>
        <p className="border-l-2 border-accent pl-2 text-muted">
          <strong>An estimate for education and planning, not tax advice.</strong> A &quot;may qualify&quot; flag means the numbers in your file meet the
          rule&apos;s thresholds; the state still has to certify or designate the well, and some tests (payout, pressure, the Railroad Commission&apos;s
          designation) are not in the file. <Link href="/data/methods/severance" prefetch={false}>Method</Link>.
        </p>
      </div>
      <Section title="Your lease">
        <LeaseTool rules={rules} prices={prices} />
        <Cite tables={[T]} note={`Default prices only: monthly means of EIA daily spot prices, WTI Cushing (oil, condensate; ${span(prices.oil)}) and Henry Hub (gas; ${span(prices.gas)}). The tax rules are site/data/severance_rules.json, each with its statute or agency citation`} />
        <p className="text-xs text-muted">Rules version {rules.version}.</p>
      </Section>
    </>
  );
}
