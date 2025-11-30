#!/bin/sh
# Cliente que consulta o servidor a cada 2s
set -e
while true; do
  echo "[CLIENT] calling http://server:8080/ at $(date --iso-8601=seconds)"
  curl -sS http://server:8080/ || echo "[CLIENT] request failed"
  echo
  sleep 2
done
