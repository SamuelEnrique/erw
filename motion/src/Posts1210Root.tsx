// Chain 835 (10 December 2026): the composition of the posts of 10 December, "Posts1210". Its size and length come from
// the spec it is given. A separate root, so src/Root.tsx and the compositions it registers are unchanged.
import React from "react";
import { Composition } from "remotion";
import { Posts1210 } from "./Posts1210";

const placeholder = {
  id: "placeholder", type: "columns10", width: 1080, height: 1350, frames: 300, title: "A spec is passed at render time", titleLines: 1,
  source: "", unit: "", legend: [], rows: [{ label: "0", value: 0 }], yMax: 1, highlight: 0,
};

export const Posts1210Root: React.FC = () => (
  <Composition
    id="Posts1210"
    component={Posts1210}
    durationInFrames={300}
    fps={30}
    width={1080}
    height={1350}
    defaultProps={{ spec: placeholder }}
    calculateMetadata={({ props }) => ({ durationInFrames: props.spec.frames, width: props.spec.width, height: props.spec.height })}
  />
);
