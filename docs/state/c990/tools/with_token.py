"""Chain 990: run a command with INTERNAL_COSTS_TOKEN from the main checkout's .env in its environment, never printed.

    python docs/state/c990/tools/with_token.py <main checkout> <cwd> <command> [args]

Used twice: for a second local server (`npx next start -p 3991`), and for the browser that opens its internal view, so that
/thesis?as=reviewer (the page as an outside reader would get it) can be seen. No model key and no service key is passed.
"""
import os
import re
import shutil
import subprocess
import sys

main, cwd, cmd, *rest = sys.argv[1:]
token = None
with open(os.path.join(main, ".env"), encoding="utf-8") as f:
    for line in f:
        m = re.match(r"^INTERNAL_COSTS_TOKEN=(.*)$", line.rstrip("\r\n"))
        if m:
            token = m[1].strip().strip('"')
if not token:
    sys.exit("INTERNAL_COSTS_TOKEN is not in the main checkout's .env")
env = {**os.environ, "INTERNAL_COSTS_TOKEN": token, "ANTHROPIC_API_KEY": "", "SUPABASE_SERVICE_KEY": ""}
sys.exit(subprocess.run([shutil.which(cmd) or cmd, *rest], cwd=cwd, env=env).returncode)
