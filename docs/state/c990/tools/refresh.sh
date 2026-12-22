#!/usr/bin/env bash
# Energy Research Warehouse (ERW), chain 990: keep the newest reads, rebuild the audit, refuse an em dash.  bash docs/state/c990/tools/refresh.sh
cd "$(dirname "$0")/../../../.." || exit 2
/c/Users/lossa/Documents/erw/.venv/Scripts/python.exe docs/state/c990/tools/keep_reads.py "${SUBAGENTS:-C:/Users/lossa/.claude/projects/C--Users-lossa-Documents-erw/ae0a0c45-57e0-4c4c-b8b2-590c6b8cd316/subagents}" docs/state/c990/reads > runs/c990/keep.out || exit 1
sed -i 's/[[:space:]]*$//' docs/state/c990/reads/*.md
node docs/state/c990/tools/build_audit.mjs || exit 1
node -e "const fs=require('fs'),p='docs/state/c990/',d=String.fromCharCode(0x2014);const f=['docs/reviews/launch-audit-2026-12-22.md','docs/state/landing_request_window1.md','docs/state/progress_c990.md',p+'verdicts.mjs',p+'audit_words.md',...['reads','tools'].flatMap(x=>fs.readdirSync(p+x).map(n=>p+x+'/'+n))].filter(f=>fs.readFileSync(f,'utf8').includes(d));if(f.length){console.log('em dash:',f.join(' '));process.exitCode=1}"
