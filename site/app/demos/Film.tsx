"use client";
import { useEffect, useRef } from "react";

/** A film that plays by itself, muted and looping. React's server rendering leaves the `muted` attribute out, and a browser
 * refuses to play a video by itself that is not muted: it is set here, and the film started. */
export function Film({ id, title }: { id: string; title: string }) {
  const el = useRef<HTMLVideoElement>(null);
  useEffect(() => {
    const v = el.current;
    if (!v) return;
    v.muted = true;
    v.play().catch(() => { /* a browser that saves data waits for a tap: the controls are shown */ v.controls = true; });
  }, []);
  return <video ref={el} src={`/demos/media/${id}`} autoPlay muted loop playsInline preload="auto" width={1080} height={1350} className="block h-auto w-full" aria-label={`${title}: a ten-second recording of the page, no sound`} />;
}
