"use client";
// Session 13506 (chain 810, first-visit read FR1 of 5 December 2026): the card's two post pictures, named by their
// size, are the builder's, and every picture is older than the 4 December rebuild of the cards. They are drawn for the
// internal view alone, as RoundupButton does; a reviewer and a stranger are sent neither the words nor the links.
import { useInternal } from "@/components/Internal";

export function RenderLinks({ cardId }: { cardId: string }) {
  const internal = useInternal();
  if (!internal) return null;
  return (
    <>
      <span className="text-muted">Renders:</span>
      <a href={`/findings/${cardId}_1080x1350.png`} data-download="png-linkedin">1080 x 1350</a>
      <a href={`/findings/${cardId}_1600x900.png`} data-download="png-x">1600 x 900</a>
    </>
  );
}
