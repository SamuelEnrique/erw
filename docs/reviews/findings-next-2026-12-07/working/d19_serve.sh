#!/bin/bash
# Chain 805 (s14505, part D): the part D worktree's local build served on port 4819 for a reading of two pages in the
# internal view. No reviewer link is switched on at this server, and no model key is given to it.
cd /c/Users/Shared/Documents/erw-w2d/site || exit 9
unset ANTHROPIC_API_KEY ASK_EVAL_TOKEN REVIEWER_LINKS REVIEWER_TOKENS
export PORT=4819 NEXT_TELEMETRY_DISABLED=1 OPENBLAS_NUM_THREADS=1
exec node_modules/.bin/next start -p 4819
