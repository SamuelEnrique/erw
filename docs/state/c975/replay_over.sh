# replays a try with the store its answers were written from and today's side lists (aside, figures, must): bash docs/state/c975/replay_over.sh KEY TRY
. runs/c975/env.sh
R=$(cat runs/c975/dry/$1_t$2/root.txt); O=$PWD/runs/c975/over_$1; mkdir -p $O; cp -r $R/warehouse/thesis/lists/store/. $O/
cp warehouse/thesis/lists/store/aside.json $O/
$PY - "$O" "$1" "$PWD/warehouse/thesis/lists/store" <<'P'
import json, sys, os
o, key, new = sys.argv[1:]
ev = json.load(open(f"{o}/events/{key}.json", encoding="utf-8"))["events"]
for n in ("must.json", "figures.json"):      # a newer must or figure stands only where the try's store holds its event
    a = json.load(open(f"{o}/{n}", encoding="utf-8")); b = json.load(open(f"{new}/{n}", encoding="utf-8"))
    ok = [x for x in b[key] if any(e["date"] == x["date"] and e["what"].startswith(x["event"]) for e in ev)]
    print(n, len(ok), "of", len(b[key])); a[key] = ok if n == "must.json" or len(ok) == len(b[key]) else a[key]
    json.dump(a, open(f"{o}/{n}", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
P
STORE_OVER=$O bash docs/state/c975/replay.sh $1 $2 > runs/c975/replay_$1.out 2>&1; e=$?
if [ $e = 3 ]; then f=$(ls runs/c975/dry/$1_a$2/*against-the-scope.json.first 2>/dev/null); [ -n "$f" ] && cp "$f" "${f%.first}" && STORE_OVER=$O bash docs/state/c975/replay.sh $1 $2 > runs/c975/replay_$1.out 2>&1; e=$?; fi
echo "$1 $2 exit=$e $(tail -1 runs/c975/replay_$1.out | cut -c1-160)"
