// Chain 970: every link and download of every page of our own site, followed once. node link_scan.mjs <base> <out.json>. Reads only; no other host is asked.
import fs from "node:fs"; import path from "node:path"; import { pathToFileURL } from "node:url";
const [base, out] = process.argv.slice(2); const site = path.resolve("site");
const j = JSON.parse(fs.readFileSync("runs/c970/pagelist.json", "utf8")); const pages = [...new Set([...j.pages, ...j.internal])];
const { unlockPost } = await import(pathToFileURL(path.join(site, "scripts", "browser.mjs")).href);
const tok = process.env.INTERNAL_TOKEN || (fs.readFileSync(site + "/.env.local", "utf8").match(/^INTERNAL[A-Z_]*=["']?([^"'\r\n]+)/m) ?? [])[1];
const u = await unlockPost(base, tok); const cookie = (u.headers.getSetCookie?.() ?? []).map((c) => c.split(";")[0]).join("; "); if (!cookie) { console.error("no internal cookie"); process.exit(2); }
const ids = new Map(), links = new Map(), body = new Map(); let i = 0;
const strip = (h) => h.replace(/<script[\s\S]*?<\/script>|<template[\s\S]*?<\/template>/g, " ");
await Promise.all(Array.from({ length: 6 }, async () => { while (i < pages.length) { const p = pages[i++]; const r = await fetch(base + p, { headers: { cookie }, signal: AbortSignal.timeout(60000) }).catch(() => null); if (!r) continue;
  const h = strip(await r.text()); ids.set(p, new Set([...h.matchAll(/\s(?:id|name)="([^"]+)"/g)].map((m) => m[1])));
  for (const m of h.matchAll(/<a\b[^>]*\shref="([^"]+)"/g)) { const a = m[1].replace(/&amp;/g, "&"); let x; try { x = new URL(a, base + p); } catch { x = null; } if (!x) { links.set(a, new Set([p])); continue; }
    if (x.origin !== new URL(base).origin || /^(mailto|tel|data|blob):/.test(a)) continue; const k = x.pathname + x.search + x.hash; (links.get(k) ?? links.set(k, new Set()).get(k)).add(p); } } }));
const targets = [...new Set([...links.keys()].map((k) => k.split("#")[0]))]; const st = new Map(); let n = 0; const MAX = 2500;
// one address a pattern when only the query differs beyond six variants: the pages are the same code
const seen = {}, todo = targets.filter((t) => { const k = t.split("?")[0]; seen[k] = (seen[k] ?? 0) + 1; return seen[k] <= 6; }).slice(0, MAX);
await Promise.all(Array.from({ length: 6 }, async () => { while (n < todo.length) { const t = todo[n++]; try { const r = await fetch(base + t, { headers: { cookie }, redirect: "follow", signal: AbortSignal.timeout(60000) }); st.set(t, r.status);
  if ((r.headers.get("content-type") ?? "").includes("text/html")) { const h = strip(await r.text()); body.set(t, { ids: new Set([...h.matchAll(/\s(?:id|name)="([^"]+)"/g)].map((m) => m[1])), nf: /could not be found|page not found/i.test(h) }); } else await r.body?.cancel(); } catch (e) { st.set(t, String(e).slice(0, 60)); } } }));
const bad = []; for (const [k, from] of links) { const [t, hash] = k.split("#"); if (!st.has(t)) continue; const s = st.get(t); if (s !== 200) bad.push([s, k, [...from].slice(0, 3)]); else if (body.get(t)?.nf) bad.push(["says not found", k, [...from].slice(0, 3)]); else if (hash && body.has(t) && !body.get(t).ids.has(decodeURIComponent(hash))) bad.push(["no such place", k, [...from].slice(0, 3)]); }
fs.writeFileSync(out, JSON.stringify(bad, null, 1)); console.log(pages.length, "pages;", links.size, "different links;", todo.length, "of", targets.length, "addresses followed;", bad.length, "dead ends");
const g = {}; for (const [s, k, f] of bad) { const q = s + " | " + k.replace(/\?.*?(#|$)/, "?..$1"); (g[q] ??= { n: 0, k, f }).n++; } for (const [q, v] of Object.entries(g)) console.log(`x${v.n} ${q}  e.g. ${v.k}  from ${v.f.join(" ")}`);
