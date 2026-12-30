# bash commit.sh "<message>": commits this chain's files, never the block next dev writes into site/AGENTS.md, then pushes in this call
cd /c/Users/lossa/Documents/erw-c1002
git show e501c7b403:site/AGENTS.md > site/AGENTS.md
C:/Users/lossa/Documents/erw/.venv/Scripts/python.exe runs/c1002/dash.py | tee /dev/stderr | grep -q "dash: \[\]" || { echo "an em dash: not committed"; exit 1; }
git add docs/reviews docs/state site tests 2>/dev/null
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"; git log --oneline -1
bash runs/c1002/push.sh > runs/c1002/push.out 2>&1; echo "push=$?"; tail -2 runs/c1002/push.out
