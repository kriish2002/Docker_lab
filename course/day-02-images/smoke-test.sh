#!/usr/bin/env bash
# Run with bash smoke-test.sh from any directory.
set -euo pipefail
cd "$(dirname "$0")"
suffix="$$-$RANDOM"
containers=()
images=()
cleanup() {
  for container in "${containers[@]}"; do docker rm -f "$container" >/dev/null 2>&1 || true; done
  for image in "${images[@]}"; do docker image rm "$image" >/dev/null 2>&1 || true; done
}
trap cleanup EXIT

verify() {
  local version="$1" dockerfile="$2" heading="$3"
  local image="day2-smoke:${version}-${suffix}"
  local name="day2-smoke-${version}-${suffix}"
  local address body
  images+=("$image")
  docker build -f "$dockerfile" -t "$image" .
  docker run -d --name "$name" -p 127.0.0.1::80 "$image" >/dev/null
  containers+=("$name")
  address="$(docker port "$name" 80/tcp | head -n 1)"
  for attempt in {1..30}; do
    if body="$(curl --fail --silent --max-time 2 "http://$address/")" && [[ "$body" == *"$heading"* ]]; then
      printf 'PASS: %s at %s\n' "$version" "$address"
      return 0
    fi
    sleep 1
  done
  docker logs "$name" >&2
  printf 'FAIL: expected heading %s\n' "$heading" >&2
  return 1
}
verify v1 Dockerfile "Docker Lab — Version 1"
verify v2 Dockerfile.v2 "Docker Lab — Version 2"
