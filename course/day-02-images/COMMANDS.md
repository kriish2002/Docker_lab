# Day 02 — Command cheat sheet and troubleshooting

## Essential commands

| Command | Purpose |
| --- | --- |
| `docker build -t krish-web:v1 .` | Build V1 from the current context |
| `docker build -f Dockerfile.v2 -t krish-web:v2 .` | Build V2 using a separate Dockerfile |
| `docker build --no-cache -t krish-web:v1 .` | Rebuild without cached steps |
| `docker image ls` | List local images |
| `docker image inspect krish-web:v1` | Inspect image metadata |
| `docker history krish-web:v1` | Inspect image build history |
| `docker ps` | List running containers |
| `docker ps -a` | Include stopped containers |
| `docker logs --tail 50 krish-web-v2` | Check recent application logs |
| `docker exec -it krish-web-v2 sh` | Open a shell in the running container |
| `docker inspect krish-web-v2` | Inspect container state and configuration |
| `docker port krish-web-v2` | Show published ports |
| `docker stats --no-stream krish-web-v2` | Check resource usage |
| `docker stop krish-web-v2` | Stop V2 |
| `docker start krish-web-v2` | Start the existing V2 container |
| `docker rm krish-web-v2` | Remove the stopped container |
| `docker image rm krish-web:v2` | Remove a local image tag when safe |

## Scenario 1 — Website is not opening

1. Check container status: `docker ps -a`.
2. Read errors: `docker logs --tail 50 krish-web-v2`.
3. Check port mapping: `docker port krish-web-v2`.
4. Test on the Docker host: `curl -v http://localhost:8083`.
5. Check the HTML inside the container: `docker exec krish-web-v2 cat /usr/share/nginx/html/index.html`.
6. If the Docker host is a remote VM, remember your own computer's localhost is different. Use the SSH tunnel described in the README.

## Scenario 2 — Port already allocated

Check which containers publish ports with `docker ps`; on Linux use `ss -ltn` to check listening sockets. If another application owns the port, choose a different free host port and a unique container name. Example:

```bash
docker run -d --name krish-web-v2-alt -p 127.0.0.1:8084:80 krish-web:v2
curl -I http://localhost:8084
docker stop krish-web-v2-alt
docker rm krish-web-v2-alt
```

## Scenario 3 — COPY failed during build

Check `pwd`, `ls -la`, the Dockerfile source filename and .dockerignore. Run the build from this directory. COPY paths are relative to the build context, not the shell's arbitrary filesystem.

## Scenario 4 — Updated HTML not reflected

A running container is still using its original image. Build a new tag, start a new container on a free port, validate it, and then retire the old version after approval.

## Scenario 5 — Container exits immediately

Use `docker ps -a`, `docker logs NAME` and `docker inspect NAME --format '{{.State.ExitCode}}'`. Check the entrypoint/command and required files. Fix the image or runtime settings instead of repeatedly restarting without diagnosis.

## Scenario 6 — Image cannot be removed

Check `docker ps -a --filter ancestor=krish-web:v2`. Stop and remove only the containers you own and no longer need. Do not force-remove images on a shared server just to clear an error.
