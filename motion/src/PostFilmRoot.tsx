// Chain 850 (10 December 2026): the composition of the mended post film, "PostFilm". Its size and length come from the
// spec it is given. A separate root, so src/Root.tsx and the compositions it registers are unchanged.
import React from "react";
import { Composition } from "remotion";
import { PostFilm } from "./PostFilm";

const placeholder = {
  id: "placeholder", kind: "bars" as const, width: 1080, height: 1080, frames: 300, title: "A spec is passed at render time", titleLines: 1,
  source: "", yMax: 1, yTicks: [{ v: 0, label: "0" }], rows: [{ label: "0", value: 0, display: "0" }],
  ticker: { prefix: "", decimals: 0, suffix: "", words: "", series: 0 },
};

export const PostFilmRoot: React.FC = () => (
  <Composition
    id="PostFilm"
    component={PostFilm}
    durationInFrames={300}
    fps={30}
    width={1080}
    height={1080}
    defaultProps={{ spec: placeholder }}
    calculateMetadata={({ props }) => ({ durationInFrames: props.spec.frames, width: props.spec.width, height: props.spec.height })}
  />
);
