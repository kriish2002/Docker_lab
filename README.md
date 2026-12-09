# Docker Lab — 7-Day Hands-on Course

Learn Docker from scratch with simple English, commands, runnable examples, troubleshooting and interview practice. Spend 60–90 minutes per day.

## Setup
Install Docker Desktop (Windows/macOS) or Docker Engine and Compose plugin (Linux), or use GitHub Codespaces. Check `docker version` and `docker compose version`. Use Bash/WSL for shell examples. Run labs sequentially; local services bind to loopback. In Codespaces forward ports privately.

## Roadmap
- [Day 01 — Docker basics and containers](course/day-01-basics/README.md)
- [Day 02 — Dockerfile and image lifecycle](course/day-02-images/README.md)
- [Day 03 — Volumes and bind mounts](course/day-03-storage/README.md)
- [Day 04 — Networking and DNS](course/day-04-networking/README.md)
- [Day 05 — Docker Compose and multi-container apps](course/day-05-compose/README.md)
- [Day 06 — Security, debugging and image optimization](course/day-06-security/README.md)
- [Day 07 — Final project and CI/CD workflow](course/day-07-project/README.md)

## Command cheat sheet
| Command | Purpose |
|---|---|
| docker ps -a | List containers |
| docker images | List images |
| docker logs NAME | Read logs |
| docker exec -it NAME sh | Open shell when available |
| docker inspect NAME | Inspect configuration |
| docker compose up -d | Start stack |
| docker compose down | Stop stack |

Avoid global prune commands on shared machines. Labs are for local learning; no automatic deployment is configured.
