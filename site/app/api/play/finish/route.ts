// Energy Research Warehouse (ERW) site: POST /api/play/finish, the end of a home battery game (session 38).
// Body: {"level": "YYYY-MM-DD", "actions": [1, 0, -1, ...], "settings": {...}, "difficulty": "normal"} (session 50:
// settings and difficulty are optional and default to the v1 game; session 66: "addons": ["solar"], optional, Hard only). The server scores the actions on the level's real prices
// (lib/game.ts) and writes the play to game_plays for later research: a random session id, the level, the actions and
// the score. No IP, no nickname, nothing that joins it to a leaderboard row. Answers with the score and the
// perfect-foresight score. Header x-erw-check: 1 marks the ERW's own scripted checks.
import { NextResponse } from "next/server";
import { playClosed } from "@/lib/playgate";   // chain 800, session 13061 (row LA10)
import { allow, clientIp, fail, scorePlay, type PlayBody } from "@/lib/game";
import { insertRow } from "@/lib/supabase";
import { limited, sameOrigin } from "@/lib/guard";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function POST(req: Request) {
  if (!sameOrigin(req)) return fail("this route answers this site's own pages", 403);   // session 177 (lib/guard.ts)
  // chain 800, session 13061 (the laptop's audit row LA10): 404 while the game is in review, but for the internal view (after the origin check:
  // another site's page is refused with 403 as before, scripts/check-security.mjs)
  const closed = await playClosed(req);
  if (closed) return closed;
  if (!allow(clientIp(req)) || !(await limited(req, "play", 30, 3600)).ok) return fail("limit reached: 30 game requests per hour; try again later", 429);
  let body: PlayBody;  // session 66: with the add-ons (Hard only), which the preset carries
  try {
    const raw = await req.text();
    if (raw.length > 20_000) return fail("the request is too large", 413);   // session 177: a day of actions is under 1 kB
    body = JSON.parse(raw);
    if (typeof body !== "object" || body === null || Array.isArray(body)) throw new Error("not an object");
  } catch {
    return fail("send JSON: {\"level\": \"YYYY-MM-DD\", \"actions\": [...]}");
  }
  const s = await scorePlay(body);
  if (typeof s === "string") return fail(s);
  try {
    await insertRow("game_plays", {
      session_id: crypto.randomUUID(), level_date: s.level.date, actions: s.actions, score: s.score,
      check: req.headers.get("x-erw-check") === "1",
      preset: s.preset, difficulty: s.difficulty, settings: s.settings,  // session 50
    });
  } catch (e) {
    console.error(`[erw] play/finish: ${(e as Error).message}`);
    return NextResponse.json({ score: s.score, optimal: s.optimal, cash: s.cash, wear: s.wear, bonus: s.bonus, solar: s.solar, penalty: s.penalty, preset: s.preset, stored: false });
  }
  return NextResponse.json({ score: s.score, optimal: s.optimal, cash: s.cash, wear: s.wear, bonus: s.bonus, solar: s.solar, penalty: s.penalty, preset: s.preset, stored: true });
}
