# site/: agent notes

The Energy Research Warehouse (ERW) public site: Next.js 16 (App Router), TypeScript, Tailwind 4. The repository's `CLAUDE.md` governs; in particular no em dashes in any file, and real data only.

- This Next.js version has breaking changes from older versions: read the guide in `node_modules/next/dist/docs/` before writing code, and heed deprecation notices.
- `next dev`, when it detects an AI coding agent, rewrites this file with its own managed block, which contains em dashes. Do not commit that change. Run the site with `npm run build` and `npm start` instead (see `README.md`).
- Data: `lib/supabase.ts` is the only reader of Supabase, with `SUPABASE_URL` and `SUPABASE_ANON_KEY`. Never the service key.
- Design tokens: `app/tokens.css` only.

<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->
