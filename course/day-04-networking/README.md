# Day 04 — Networking and DNS

## Simple explanation
A user-defined bridge lets containers resolve each other by name. Publishing a port exposes a container service on the host. Containers on the same network can communicate without publishing ports.

## Hands-on lab
Run from this day's directory in Bash or a compatible terminal (Windows users can use WSL or Codespaces). Start Docker first. Run one lab at a time.

```sh
docker network create day4-net
docker run -d --name day4-web --network day4-net nginx:stable-alpine
docker run --rm --network day4-net alpine:3.22 wget -qO- http://day4-web
docker network inspect day4-net
docker rm -f day4-web
docker network rm day4-net
```

## Troubleshooting
Inside a container localhost means that container, not another service. Verify both containers share the same network.

## Practice task
Use the Compose example to repeat the DNS test.

## Interview checkpoint
Explain today's concept, describe the commands you used, and explain how you would diagnose a failed lab.

Compose alternative: `docker compose up -d web`, then `docker compose run --rm client`, then `docker compose down`. If web is still starting, retry the client.
