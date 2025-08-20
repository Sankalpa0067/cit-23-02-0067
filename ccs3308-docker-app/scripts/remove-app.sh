#!/usr/bin/env bash
set -euo pipefail

echo "[remove] Removing everything..."
docker compose down -v --rmi local || true
docker rm -f ccs3308-web ccs3308-db >/dev/null 2>&1 || true
docker network rm app-net >/dev/null 2>&1 || true
docker volume rm pgdata >/dev/null 2>&1 || true
echo "[remove] Done."
