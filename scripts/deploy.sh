#!/usr/bin/env bash
set -euo pipefail

cd /home/greg/homelab-devops

echo "=== Starting deployment ==="

echo "[1/4] Updating repository..."
git pull --ff-only origin main

echo "[2/4] Validating Docker Compose..."
docker compose config --quiet

echo "[3/4] Building and deploying API..."
docker compose up -d --build --no-deps api

echo "[4/4] Checking application health..."

for attempt in {1..15}; do
    if docker compose exec -T api \
        python -c \
        'import urllib.request; urllib.request.urlopen("http://127.0.0.1:8000/health", timeout=3)' \
        >/dev/null 2>&1; then

        echo "Application is healthy!"
        echo "DEPLOYMENT SUCCESSFUL"
        exit 0
    fi

    echo "Healthcheck attempt $attempt failed"
    sleep 2
done

echo "ERROR: Deployment failed"
docker compose logs --tail=50 api
exit 1
