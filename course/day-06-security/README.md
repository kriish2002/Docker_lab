# Day 06 — Security, debugging and image optimization

## Simple explanation
Use small base images, non-root users, multi-stage builds, read-only filesystems and limited privileges. Never put credentials in images. A health check tests application availability; it does not automatically restart an unhealthy standalone container.

## Hands-on lab
Run from this day's directory in Bash or a compatible terminal (Windows users can use WSL or Codespaces). Start Docker first. Run one lab at a time.

```sh
docker build -t day6-app .
docker run -d --name day6 --read-only --cap-drop ALL --security-opt no-new-privileges -p 127.0.0.1:8080:8080 day6-app
docker inspect day6
docker logs day6
docker stats --no-stream day6
curl http://localhost:8080
docker rm -f day6
```

## Troubleshooting
Check exit codes with docker inspect, logs for startup errors, and user permissions. Avoid privileged mode and mounting the Docker socket.

## Practice task
Check the container user and health status; compare image size with a single-stage build.

## Interview checkpoint
Explain today's concept, describe the commands you used, and explain how you would diagnose a failed lab.
