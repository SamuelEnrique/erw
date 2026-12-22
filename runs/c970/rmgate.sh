#!/bin/bash
# Chain 970: rmgate.sh <sha8>: removes one of this chain's own gate folders (named in a runs/c970 gate log), after a junction check
cd "$(dirname "$0")/../.." || exit 9; echo "$1" | grep -qE '^[0-9a-f]{8}$' || exit 2; R=../erw-land-$1; [ -d "$R" ] || { echo "no $R"; exit 0; }
grep -rqs "sha=$1" runs/c970 --include='gate*.log' || { echo "$R is not this chain's"; exit 1; }
W=$(cygpath -w "$(cd $R && pwd)"); J=$(MSYS_NO_PATHCONV=1 cmd /c "dir /AL /S /B \"$W\"" 2>/dev/null); [ -n "$J" ] && { echo "junction, left: $J"; exit 1; }
powershell -Command "robocopy (Resolve-Path runs/c970/empty).Path '$W' /MIR /MT:4 /XJ /NFL /NDL /NJH /NJS /R:1 /W:1 | Out-Null; exit 0"; rmdir "$R" && git worktree prune; echo "removed $R"
