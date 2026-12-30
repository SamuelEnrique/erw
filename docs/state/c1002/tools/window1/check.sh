cd /c/Users/lossa/Documents/erw-c1002; export MSYS_NO_PATHCONV=1
node docs/state/c1002/tools/paper_check.mjs --w 1440 > runs/c1002/pcw.out 2>&1 & A=$!; sleep 2
node docs/state/c1002/tools/paper_check.mjs --w 390 > runs/c1002/pcn.out 2>&1 & B=$!
wait $A; echo "wide=$?"; wait $B; echo "narrow=$?"; grep -hE -A2 "^FAIL|failed|all pass" runs/c1002/pcw.out runs/c1002/pcn.out | cut -c1-700
