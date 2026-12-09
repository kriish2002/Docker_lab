# Day 01 — Docker basics and containers

## Simple explanation
Docker is a way to package an application with its dependencies. An image is a recipe-like snapshot; a container is a running instance. Docker Engine manages containers; a registry stores images. Containers share the host kernel, unlike typical VMs.

## Hands-on lab
Run from this day's directory in Bash or a compatible terminal (Windows users can use WSL or Codespaces). Start Docker first. Run one lab at a time.

```sh
docker version
docker info
docker pull nginx:stable-alpine
docker run -d --name day1 -p 127.0.0.1:8080:80 nginx:stable-alpine
curl http://localhost:8080
docker ps
docker logs day1
docker exec day1 nginx -v
docker stop day1
docker rm day1
```

## Troubleshooting
If the daemon is unavailable, start Docker Desktop or the Docker service. If port 8080 is busy, choose 8081. A stopped container appears in docker ps -a.

## Practice task
Explain image vs container; run two containers using different host ports.

## Interview checkpoint
Explain today's concept, describe the commands you used, and explain how you would diagnose a failed lab.
