# the last read of a try (warehouse/thesis/last_read.py), before its two readers: bash docs/state/c975/last.sh KEY TRY
# First run: the try is assembled again by today's code and the prompt is written; a fresh agent, never the writer, answers it.
# Second run: the mends that pass the code's rules are taken, and the report is saved as docs/state/c975/reports/KEY_tTRYb.md.
. runs/c975/env.sh
t=runs/c975/dry/$1_t$2; a=runs/c975/dry/$1_a$2
LAST=1 bash docs/state/c975/replay_over.sh $1 $2
p=$(ls $a/*_last-read-*.md 2>/dev/null | head -1); j=${p%.md}.json
if [ -f "$j" ] && grep -q "last read: .* named" $a/log.txt; then
  cp $a/report.md docs/state/c975/reports/$1_t$2b.md; grep "last read" $a/log.txt | cut -c1-330; echo "saved docs/state/c975/reports/$1_t$2b.md"
elif [ -n "$p" ]; then
  cp "$p" "${p%.md}.mark" $t/; echo "ANSWER $t/$(basename $p) IN $t/$(basename $j)"; wc -c < $t/$(basename $p); exit 3
else echo "no prompt: see runs/c975/replay_$1.out"; exit 1; fi
