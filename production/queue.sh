#!/bin/bash
cd /home/claude/pv
for v in "$@"; do
  s=$(date +%s)
  python3 make.py $v long render > out/q_${v}_long.log 2>&1 || { echo "FAIL $v long"; continue; }
  python3 make.py $v short render > out/q_${v}_short.log 2>&1 || { echo "FAIL $v short"; continue; }
  python3 package.py $v > out/q_${v}_pkg.log 2>&1 || { echo "FAIL $v pkg"; continue; }
  echo "done $v $(( $(date +%s) - s ))s"
done
