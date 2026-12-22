"use client";
import { useEffect, useRef, useState } from "react";

/** A film that plays by itself, muted and looping. React's server rendering leaves the `muted` attribute out, and a browser
 * refuses to play a video by itself that is not muted: it is set here, and the film started.
 * Row C990-39: a button stops it and starts it again (WCAG 2.2.2: a film over five seconds that starts by itself can be
 * paused); a reader whose system asks for less motion finds it stopped. */
export function Film({ id, title }: { id: string; title: string }) {
  const el = useRef<HTMLVideoElement>(null);
  const [playing, setPlaying] = useState(true);
  useEffect(() => {
    const v = el.current;
    if (!v) return;
    v.muted = true;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) { v.pause(); return; }
    v.play().catch(() => { /* a browser that saves data waits for a tap: the controls are shown */ v.controls = true; });
  }, []);
  const press = () => { const v = el.current; if (!v) return; if (v.paused) void v.play(); else v.pause(); };
  return (
    <div>
      <video ref={el} src={`/demos/media/${id}`} autoPlay muted loop playsInline preload="auto" width={1080} height={1350} className="block h-auto w-full"
        onPlay={() => setPlaying(true)} onPause={() => setPlaying(false)} aria-label={`${title}: a ten-second recording of the page, no sound`} />
      <button type="button" onClick={press} className="w-full border-t border-rule bg-white px-3 py-2 text-sm" data-demo-pause={id} aria-label={`${playing ? "Pause" : "Play"} the recording: ${title}`}>{playing ? "Pause" : "Play"}</button>
    </div>
  );
}
