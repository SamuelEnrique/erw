# The look-again pass (chain 975, 22 December 2026)

A filled cell is not a current one. `python warehouse/thesis/fill.py again KEY` lists the checked cells time may have
overtaken: private companies whose latest round is over 300 days old or that hold none, and events of the first rank left
open more than 30 days ago. Each line says where to look.

A mender takes the list of a niche, follows `docs/state/c975/mender.md`, and writes `docs/state/c975/fill/KEY_w1.json` with
only what a later primary page tells. A cell that nothing newer overtakes is left as it is and named in
`docs/state/c975/again/KEY.md` with the pages looked at and the day, so that the next pass knows it was looked at.
