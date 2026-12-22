#!/bin/bash
# Chain 970: both.sh <landing L or -> <gate G or -> <seconds>: waits until landing L is compared and gate G has ended, or the time is up. Prints READY when both are clean.
cd "$(dirname "$0")/../.." || exit 9; L=$1; G=$2; T=${3:-540}
ld(){ [ "$L" = - ] || [ -s runs/c970/cmp$L.out ]; }; gd(){ [ "$G" = - ] || grep -q 'done sha=' runs/c970/gate$G.log; }
while [ $SECONDS -lt $T ]; do ld && gd && break; ld || timeout 120 bash runs/c970/land_after.sh $L 1 > runs/c970/la$L.out 2>&1; sleep 12; done
date -u; [ "$L" = - ] || tail -n 2 runs/c970/la$L.out | cut -c1-140; [ "$G" = - ] || tail -n 1 runs/c970/gate$G.log
{ [ "$L" = - ] || grep -q '^0 differences in all' runs/c970/cmp$L.out 2>/dev/null; } && { [ "$G" = - ] || grep -q 'done sha=.*gate=0 cv_diff=0 hand=0' runs/c970/gate$G.log; } && echo READY
exit 0
