#!/usr/bin/env bash
# Chain 1017: the stills, the film and the counts of one design pass of /design/home.
#   bash docs/state/c1017/tools/capture.sh NN [port]      port 4317 when none is given
# Writes docs/state/c1017/pass-NN/ (capture.mjs says what and how); exits with capture.mjs's own code:
# 0 written, 1 the page is in review or in error, 2 a wrong call or a pass folder already filled, 3 the tool failed.
export MSYS_NO_PATHCONV=1
cd "$(dirname "$0")/../../../.." || exit 2
node docs/state/c1017/tools/capture.mjs "$@"
