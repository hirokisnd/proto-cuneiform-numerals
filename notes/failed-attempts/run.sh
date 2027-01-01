#!/usr/bin/env bash
# Repeats attempts 5, 6 and 7. Run ../../reproduce.sh once first (it fetches the transliterations into work/).
set -euo pipefail
cd "$(dirname "$0")"; ROOT="$(cd ../.. && pwd)"; OUT="$ROOT/work/failed-attempts"; mkdir -p "$OUT"
[ -s "$ROOT/work/uruk-iii.txt" ] || { echo "run ../../reproduce.sh first"; exit 1; }
export PYTHONPATH="$ROOT/src:$PWD/code"; cd "$OUT"
for s in seal near stage power6 l7; do python3 "$ROOT/notes/failed-attempts/code/$s.py" > "$s.txt" & done; wait
tail -n +1 seal.txt near.txt stage.txt power6.txt l7.txt
