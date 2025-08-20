#!/usr/bin/env bash
set -euo pipefail

echo "[start] Starting services..."
docker compose up -d

for i in {1..30}; do
  if curl -fsS http://localhost:5000/ >/dev/null 2>&1; then
    break
  fi
  sleep 1
done

echo "[start] Running! Open: http://localhost:5000"
