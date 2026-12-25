# every file this branch changed, read for an em dash
import subprocess, pathlib
fs = subprocess.run(["git", "diff", "--name-only", "e501c7b403"], capture_output=True, text=True).stdout.split() + subprocess.run(["git", "ls-files", "-o", "--exclude-standard"], capture_output=True, text=True).stdout.split()
bad = [f for f in fs if pathlib.Path(f).suffix in {".md", ".tsx", ".ts", ".css", ".json", ".py", ".mjs"} and pathlib.Path(f).exists() and chr(0x2014) in pathlib.Path(f).read_text(encoding="utf-8")]
print(len(fs), "files read; with an em dash:", bad)
