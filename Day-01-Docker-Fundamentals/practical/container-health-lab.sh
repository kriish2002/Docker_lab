#!/usr/bin/env bash
# Run with bash on a local Docker host. No cloud resources required.
set -euo pipefail
name="day01-health-$$"
cleanup() { docker rm -f "$name" >/dev/null 2>&1 || true; }
docker info >/dev/null
docker run -d --name "$name" -p 127.0.0.1::80 nginx:alpine
trap cleanup EXIT
docker ps --filter "name=$name"
docker port "$name" 80/tcp
endpoint=$(docker port "$name" 80/tcp | head -n 1)
for attempt in {1..15}; do
  if curl -fsS "http://$endpoint/" >/dev/null; then
    echo "HTTP check passed"
    break
  fi
  if [[ "$attempt" == 15 ]]; then
    docker logs "$name"
    exit 1
  fi
  sleep 1
done
docker inspect --format '{{.State.Status}}' "$name"
docker logs --tail 10 "$name"
docker stop "$name"
docker start "$name"
docker ps --filter "name=$name"
echo "Lab complete; temporary container will be removed."
