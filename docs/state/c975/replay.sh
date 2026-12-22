# replays a counted try's saved answers through the code as it stands: bash runs/c975/replay2.sh KEY TRY
# (the scope check, whose list changed, is asked again; an answer once given to the replay is kept beside it)
. runs/c975/env.sh
d=runs/c975/dry/$1_a$2; k=runs/c975/dry/$1_a$2.scope.json
s=$(ls $d/*_classify-companies-and-events-against-the-scope.json 2>/dev/null | head -1); [ -n "$s" ] && cp "$s" "$k"
[ -d "$d" ] && rm -r "$d"; cp -r "runs/c975/dry/$1_t$2" "$d"
for f in "$d"/*_classify-companies-and-events-against-the-scope.json; do [ -f "$f" ] && mv "$f" "$f.first" && [ -f "$k" ] && cp "$k" "$f"; done
export THESIS_STORE="${STORE_OVER:-$PWD/$(cat $d/root.txt)/warehouse/thesis/lists/store}"      # the store its answers were written from: a cell merged since moves the page numbers
# (STORE_OVER: that same store with a newer must.json, which names events the store already held)
N=$(sed -n "s/^  $1) N=\"\(.*\)\" ;;/\1/p" docs/state/c975/dry.sh)
export THESIS_LAST_READ="${LAST:-0}"      # LAST=1: the last read too (last.sh)
$PY warehouse/thesis/standin.py --niche "$N" --geo "United States" --work $d --in-dir $IN --keep > $d.out 2>&1; e=$?; echo "$1 exit=$e $(tail -1 $d.out | cut -c1-200)"
[ $e = 0 ] || { echo "NOT FINISHED: its report.md is the copy of the try, not a replay"; exit 3; }
$PY docs/state/c975/refs_same.py runs/c975/dry/$1_t$2/report.md $d/report.md || { echo "PAGE NUMBERS MOVED OR UNREAD: no reader gets this copy"; exit 5; }
