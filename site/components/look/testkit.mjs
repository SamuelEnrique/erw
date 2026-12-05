// Chain 820 (session 12801, the personal laptop): what the look parts' tests share. Each part is drawn to static markup
// with react-dom/server, as the server draws it first (no effect, no click); these helpers read that markup.
// Run from site/:  node --import ./scripts/tsx-register.mjs --test components/look/*.test.mjs
import { createRequire } from "node:module";
import path from "node:path";
import { fileURLToPath } from "node:url";
import assert from "node:assert/strict";

const site = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..", "..");
const req = createRequire(path.join(site, "package.json"));
export const React = req("react");
const { renderToStaticMarkup } = req("react-dom/server");
export const h = React.createElement;
export const render = (el) => renderToStaticMarkup(el);

const ent = (s) => s.replace(/&#x27;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">");
/** the visible words of the markup */
export const words = (html) => ent(html.replace(/<(script|style)[^>]*>[\s\S]*?<\/\1>/g, "").replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim();
/** every element whose tag is `tag`, with its attribute text and its inner markup (one level of nesting is enough for these parts) */
export const tags = (html, tag) => [...html.matchAll(new RegExp(`<${tag}(\\s[^>]*)?>`, "g"))].map((m) => m[1] ?? "");
export const attr = (a, name) => (a.match(new RegExp(`\\s${name}="([^"]*)"`)) ?? [])[1];
export const inner = (html, tag) => [...html.matchAll(new RegExp(`<${tag}(?:\\s[^>]*)?>([\\s\\S]*?)</${tag}>`, "g"))].map((m) => m[1]);

/** no em dash and no en dash, in the markup or in the source file */
// the em dash and the en dash, by code point, so this file holds neither
const LONG_DASH = new RegExp(`[${String.fromCharCode(0x2014, 0x2013)}]`);
export function noDashes(text, where) {
  assert.ok(!LONG_DASH.test(text), `${where}: an em or en dash`);
}

/** No box: no rounded corner, no shadow, no gradient, no capitals by style, no letter-spacing. */
export function noMachineLook(html, where) {
  for (const bad of ["rounded", "shadow", "gradient", "uppercase", "tracking-"]) assert.ok(!new RegExp(`class="[^"]*\\b${bad}`).test(html), `${where}: class ${bad}`);
}

// words a label may carry in capitals other than its first: names and acronyms
const PROPER = new Set(["ERCOT", "CAISO", "SPP", "PJM", "MISO", "ISO-NE", "NYISO", "EIA", "ERW", "USD", "MW", "MWh", "GW", "GWh", "USD/MWh", "A", "B", "North", "South", "West", "Houston", "Lower", "US", "GPU", "GPU-hour", "I", "Grid", "Datacenters", "Ask", "Research", "Thesis", "Builder", "About", "Data"]);
/** sentence case: the first letter a capital (or a figure), and no other word begun with a capital unless it is a name */
export function sentenceCase(s, where) {
  const t = s.trim();
  assert.ok(/^[A-Z0-9]/.test(t), `${where}: "${t}" does not begin with a capital`);
  const rest = t.split(/\s+/).slice(1).map((w) => w.replace(/^[("']+|[),.:;!?'"]+$/g, ""));
  for (const w of rest) if (/^[A-Z][a-z]/.test(w) && !PROPER.has(w)) assert.fail(`${where}: "${t}" is not sentence case (${w})`);
}
