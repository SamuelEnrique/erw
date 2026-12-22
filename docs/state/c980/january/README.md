# The January posts: how to make them again

For `docs/reviews/review-2026-12-22-posts.md`. Every input is a public table of the main checkout's `warehouse/output/`. About a minute in all.

1. `hours.sh <eia930_ba_demand_hourly.csv> <hours.csv>`: a cut of 2026's hourly demand, only for the dropped view `hours`.
2. `figures.py <warehouse/output> <figures.json>`: every figure, candidates that were dropped included, with a second table beside some of them. Then `hours.py <hours.csv> <figures.json>`.
3. `check.sh <warehouse/output>`: the headline figures again with awk, about a second, sharing no code with step 2.
4. `draw.py <figures.json> x <states-albers-10m.json> <fontsource folder> <chrome.exe> <out> <temp> [views]`: the stills. Titles and source lines are in `titles.json`. It draws faster in two or three parts, each with its own temp folder.

`readers.md` holds what the readers saw and all they answered.
