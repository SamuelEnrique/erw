// Chain 850: the entry point of the mended post film (render_film.mjs bundles this, not src/index.ts).
import { registerRoot } from "remotion";
import { PostFilmRoot } from "./PostFilmRoot";

registerRoot(PostFilmRoot);
