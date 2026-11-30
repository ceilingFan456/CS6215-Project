#!/usr/bin/env bash
# Watchdog: one heartbeat line + details for the lead agent. Usage: bash scripts/watchdog.sh
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; cd "$ROOT"
NOW=$(TZ=Asia/Singapore date '+%Y-%m-%d %H:%M SGT')
JOBS=$(pgrep -af "run_m1|run_m2|run_m3|run_m4|generate.py|oracle.py" | grep -v pgrep | grep -c python)
RKT=$(pgrep -c -f "racket src/run.rkt"); FF=$(pgrep -c -f "firefox"); GD=$(pgrep -c geckodriver)
LONG=$(ps -eo etimes,args | awk '/racket src\/run.rkt/ && $1>300 {n++} END{print n+0}')
SOLVED=$(ls cache/solver/*.json 2>/dev/null | wc -l); LLM=$(ls cache/llm/*.json 2>/dev/null | wc -l)
ERRS=$(grep -l -i -E "Traceback|RuntimeError|rate.?limit|401|429" logs/jobs/*.log 2>/dev/null | tr '\n' ' ')
DISK=$(df -h "$ROOT" | awk 'NR==2{print $5}'); MEM=$(free -g | awk '/Mem/{print $7"G avail"}'); LOAD=$(cut -d' ' -f1 /proc/loadavg)
LAST=$(tail -1 logs/heartbeat.md 2>/dev/null | grep -o 'solver=[0-9]*' | cut -d= -f2); LASTL=$(tail -1 logs/heartbeat.md 2>/dev/null | grep -o 'llm=[0-9]*' | cut -d= -f2)
STATE=OK; [ "$JOBS" -gt 0 ] && [ "${LAST:-0}" = "$SOLVED" ] && [ "${LASTL:-0}" = "$LLM" ] && STATE=STUCK?
[ "$LONG" -gt 0 ] && STATE="$STATE solver>300s:$LONG"
echo "- $NOW | $STATE | jobs=$JOBS racket=$RKT firefox=$FF geckodriver=$GD | solver=$SOLVED llm=$LLM | load=$LOAD mem=$MEM disk=$DISK | errlogs: ${ERRS:-none}" | tee -a logs/heartbeat.md
