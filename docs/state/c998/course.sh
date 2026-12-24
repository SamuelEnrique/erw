#!/bin/bash
# Chain 998: one step of this niche's course: docs/state/c975/course.sh for the one key aipower, in this chain's own worktree.
# (c975's script goes to erw-c975, another window's folder, and does not know the key.) Usage: bash docs/state/c998/course.sh
cd C:/Users/Shared/Documents/erw-c998 || exit 9
. C:/Users/Shared/Documents/erw-c975/runs/c975/env.sh
export THESIS_LAST_READ=0 THESIS_COURSE_WORDS=7000,10500      # a card for each startup, which no market report of the course carries
"$PY" warehouse/thesis/course.py --niche "On-site power for AI datacenters" --key aipower --work docs/state/c998/agent/aipower --in-dir "$IN" --passes 4 > runs/c998/course.out 2>&1; e=$?
echo "== aipower exit=$e"; tail -n 8 runs/c998/course.out | cut -c1-600
exit $e
