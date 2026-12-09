# NGINX health check lab

Requires Docker with the Compose plugin. From this directory:

```sh
docker compose config
docker compose up -d
docker compose ps
curl http://127.0.0.1:8080/
docker compose logs web
docker compose down
```

Wait for the health status to become healthy. If it stays unhealthy, inspect the container logs and health check output with `docker inspect $(docker compose ps -q web)`. If port 8080 is occupied, change the host port in compose.yaml. The service binds only to loopback; in Codespaces use private port forwarding. No cloud resources are required.
