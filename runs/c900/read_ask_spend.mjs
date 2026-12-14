// Chain 900, part B: /internal/ask's spend lines on the local build, internal view; a read of the database, no model.
import { walk } from "../c860/walklib.mjs";
process.exit(await walk(process.argv[2], process.argv[3], async (h) => {
  await h.go("/internal/ask", 3000);
  const t = await h.text("internal-ask");
  h.say(String(t).replace(/\s+/g, " ").slice(0, 1500));
}));
