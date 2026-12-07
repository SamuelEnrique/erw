// Energy Research Warehouse (ERW) site, chain 800, session 14100 (helper, wip/c800-s141-gen): "What a generator earns"
// drawn to HTML without a build, as a visitor and as the internal view, to hold that the section on negative prices and
// the credit election (GeneratorElection.tsx) reaches the internal view alone. The page is drawn from its committed
// files (scripts/tsx-register.mjs); the request's cookies are the loader's stand-in for next/headers
// (scripts/alias-loader.mjs, globalThis.__erwCookies). Nothing is asked of a server.
//   node --import ./scripts/tsx-register.mjs scripts/test-generator-election-render.mjs     exits 1 if any check fails
import { register } from "node:module";
import { renderToStaticMarkup } from "react-dom/server";

// the page's fonts are Next's own; a stand-in, as scripts/test-seller-read.mjs draws the page
register(`data:text/javascript,${encodeURIComponent(`
export async function resolve(specifier, context, next) {
  if (specifier === "next/font/google") return { url: "erw-font-stub:google", shortCircuit: true };
  return next(specifier, context);
}
export async function load(url, context, next) {
  if (url === "erw-font-stub:google") return { format: "module", shortCircuit: true, source:
    "const f = () => ({ className: '', variable: '', style: { fontFamily: 'stand-in' } }); export const IBM_Plex_Mono = f, IBM_Plex_Sans = f, Source_Serif_4 = f;" };
  return next(url, context);
}`)}`);

const { default: Seller } = await import("../app/cost-of-power/seller/page.tsx");
const { GeneratorElection } = await import("../app/cost-of-power/seller/GeneratorElection.tsx");
const { HYBRID } = await import("../app/cost-of-power/seller/model.ts");
const { digest, COOKIE } = await import("../lib/release.ts");
const F = await import("../lib/seller/finance.ts");
const M = await import("../lib/merchant.ts");

let failed = 0;
function check(ok, what, detail = "") {
  if (!ok) failed++;
  console.log(`${ok ? "ok  " : "FAIL"} ${what}${detail ? `: ${detail}` : ""}`);
}
const draw = async (query) => renderToStaticMarkup(await Seller({ searchParams: Promise.resolve(Object.fromEntries(new URLSearchParams(query))) }));
// ("45Y" is not a mark: the page's own production credit field cites sections 45 and 45Y in its source line)
const MARKS = ["data-gen-election", "credit election", "data-gen=", "Negative prices and the credit election", "data-gen-breakeven", "project company alone"];

// 1. a visitor: no cookie
globalThis.__erwCookies = {};
process.env.INTERNAL_COSTS_TOKEN = "erw-test-token";
for (const q of ["", "iso=caiso&asset=solar", "iso=ercot&asset=wind&gq=0.9"]) {
  const html = await draw(q);
  check(html.length > 10000 && MARKS.every((m) => !html.includes(m)), `a visitor's page holds none of the section (${q || "the defaults"})`, `${html.length} characters; marks found: ${MARKS.filter((m) => html.includes(m)).join(", ") || "none"}`);
}
// 2. a wrong cookie (a reviewer's, or a stale one) opens nothing
globalThis.__erwCookies = { [COOKIE]: await digest("another-token") };
check(!(await draw("")).includes("data-gen-election"), "a cookie that is not the token's digest draws none of it");
// 3. the internal view
globalThis.__erwCookies = { [COOKIE]: await digest("erw-test-token") };
{
  const html = await draw("");
  check(html.includes('data-gen-election="ercot|solar"') && html.includes('data-gen="be|taxpayer"'), "the internal view draws the section at the defaults (ERCOT solar)");
  check(!html.includes("Credit sold at"), "no column for a credit sold without gq");
  const sold = await draw("gq=0.9");
  check(sold.includes("Credit sold at 0.90") && sold.includes('data-gen="itc30|transfer|npv"'), "gq=0.9 adds the column of a credit sold");
  const peaker = await draw("asset=peaker");
  check(!peaker.includes("data-gen-election"), "a gas peaker: no section (solar and wind only)");
  const spp = await draw("iso=spp&asset=solar");
  check(spp.includes('data-gen-election="none"'), "a grid without the fleet's hours: one line, no figures");
}
// 4. the component on its own, at ERCOT and CAISO solar's defaults: the figures section 14 of the note states
const a = F.defaultsOf({ ...M.DEFAULTS.solar, deg: F.SOLAR_DEG });
const raw = (html, key) => { const m = html.match(new RegExp(`data-gen="${key.replace(/[|]/g, "\\|")}" data-raw="([^"]*)"`)); return m ? Number(m[1]) : null; };
{
  const html = renderToStaticMarkup(GeneratorElection({ grid: HYBRID.grids.ercot, fuel: "solar", a, mw: 100, transferPrice: null }));
  check(raw(html, "be|taxpayer")?.toFixed(2) === "27.22" && raw(html, "none|taxpayer|npv")?.toFixed(2) === "-511.99" && raw(html, "itc30|taxpayer|npv")?.toFixed(2) === "-131.45",
    "ERCOT solar: the breakeven 27.22, NPV -511.99 with no credit and -131.45 with 30 percent", `${raw(html, "be|taxpayer")}`);
  const c = renderToStaticMarkup(GeneratorElection({ grid: HYBRID.grids.caiso, fuel: "solar", a, mw: 100, transferPrice: null }));
  check(raw(c, "below_share")?.toFixed(1) === "28.7" && raw(c, "stop_gain")?.toFixed(1) === "12.9" && raw(c, "stop|hours") === 1031, "CAISO solar: 28.7 percent sold below zero, 12.9 percent to gain, 1,031 hours stopped");
}
console.log(failed ? `${failed} failed` : "all passed");
process.exit(failed ? 1 : 0);
