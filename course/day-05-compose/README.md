# Day 05 — Docker Compose and multi-container apps

## Simple explanation
Compose describes services, networks and volumes in YAML. Service names act as DNS names. depends_on can wait for a healthy dependency when configured. A Redis counter demonstrates persistent application data.

## Hands-on lab
Run from this day's directory in Bash or a compatible terminal (Windows users can use WSL or Codespaces). Start Docker first. Run one lab at a time.

```sh
docker compose config
docker compose up -d --build
docker compose ps
curl http://localhost:8080/
curl http://localhost:8080/
docker compose logs --tail=30
docker compose down
```

## Troubleshooting
If the app cannot reach Redis, check service name, health and logs. Use docker compose down -v only if you intend to delete lab data.

## Practice task
Restart the stack and verify the counter persists.

## Interview checkpoint
Explain today's concept, describe the commands you used, and explain how you would diagnose a failed lab.
