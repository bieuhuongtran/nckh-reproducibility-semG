#!/bin/bash

cd "$HOME/nckh_artifacts/R10_HDC_EMG" || exit 1

LOG="$HOME/nckh_reproducibility/logs/R10/R10-A04_exact_figure5_subject1.log"

{
  echo "===== R10-A04 EXACT FIGURE-5 SUBJECT-1 ====="
  echo "TIME=$(date --iso-8601=seconds)"
  echo "COMMIT=$(git rev-parse HEAD)"
  echo "DOWNSAMPLE_RATE=1"
  echo "D=10000"
  echo "N=1"
  echo

  /usr/bin/time -v octave --quiet \
    "$HOME/nckh_reproducibility/external/R10/run_a03.m"

} > "$LOG" 2>&1

EC=$?
echo "EXIT_CODE=$EC" >> "$LOG"
