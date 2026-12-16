#!/bin/zsh
# Start or stop the local ComfyUI server for a Mac job. Written on the PC, not yet run on a Mac.
# usage: comfy_server.sh start [fallback]   (fallback sets PYTORCH_ENABLE_MPS_FALLBACK=1, use only on a retry)
#        comfy_server.sh stop
# Same flags as job 002: 127.0.0.1 only, offline, no custom nodes. Keeps the PID in ~/AI-Studio/server.pid.
# Stops ONLY the PID this script started.
set -u
ROOT="$HOME/AI-Studio"
case "${1:-}" in
start)
  if lsof -nP -iTCP:8188 -sTCP:LISTEN >/dev/null 2>&1; then echo "port 8188 already in use, STOP"; exit 1; fi
  mkdir -p "$ROOT/output"
  cd "$ROOT/ComfyUI" || exit 1
  EXTRA=""
  [ "${2:-}" = "fallback" ] && EXTRA="PYTORCH_ENABLE_MPS_FALLBACK=1"
  : > "$ROOT/server.log"
  env HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 $EXTRA \
    "$ROOT/venv/bin/python" main.py --listen 127.0.0.1 --port 8188 --disable-all-custom-nodes --offline \
    --output-directory "$ROOT/output" > "$ROOT/server.log" 2>&1 &
  echo $! > "$ROOT/server.pid"
  START=$(date +%s)
  for i in $(seq 1 100); do
    if curl -s http://127.0.0.1:8188/system_stats >/dev/null 2>&1; then
      echo "server up in $(( $(date +%s) - START )) s, pid $(cat $ROOT/server.pid)"; exit 0
    fi
    sleep 3
  done
  echo "server did not answer in 300 s, STOP"; exit 1 ;;
stop)
  if [ -f "$ROOT/server.pid" ]; then
    P=$(cat "$ROOT/server.pid")
    kill "$P" 2>/dev/null
    sleep 5
    kill -0 "$P" 2>/dev/null && kill -9 "$P"
  fi
  lsof -nP -iTCP:8188 -sTCP:LISTEN && echo "STILL LISTENING" || echo "no listener on 8188" ;;
*) echo "usage: comfy_server.sh start|stop"; exit 2 ;;
esac
