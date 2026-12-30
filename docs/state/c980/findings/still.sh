#!/bin/bash
# The thirty stills, and one contact sheet. Usage: still.sh <main checkout> <fonts> <out> <temp> [view ...]
cd "$(dirname "$0")" && "$1/.venv/Scripts/python.exe" stills.py figures.json "$1/site/node_modules/us-atlas/states-albers-10m.json" "$2" "C:/Program Files/Google/Chrome/Application/chrome.exe" "$3" "$4" "${@:5}"
