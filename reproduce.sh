#!/usr/bin/env bash
# Fetch the transliterations and rebuild everything. Needs git, python3 and the packages in requirements.txt.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p work data
COMMIT=61bae4fc39e8860ecd23c03edf3190ba6acf3f9d
if [ ! -s work/uruk-iv.txt ]; then
  [ -d work/uruk ] || git clone -q --filter=blob:none --no-checkout https://github.com/Nino-cunei/uruk work/uruk
  for p in iii iv; do git -C work/uruk show "$COMMIT:sources/cdli/transcriptions/1.0/uruk-$p.txt" > "work/uruk-$p.txt"; done
fi
python3 src/evaluate_trial1.py
python3 src/evaluate.py
python3 src/build_readings.py
