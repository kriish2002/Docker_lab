# Day 03 — Volumes and bind mounts

## Simple explanation
Container writable layers are disposable. Named volumes persist independently of containers; bind mounts map a host path. Read-only mounts prevent container writes to mounted content.

## Hands-on lab
Run from this day's directory in Bash or a compatible terminal (Windows users can use WSL or Codespaces). Start Docker first. Run one lab at a time.

```sh
docker volume create day3-data
docker run --rm -v day3-data:/data alpine:3.22 sh -c 'echo hello > /data/message.txt'
docker run --rm -v day3-data:/data alpine:3.22 cat /data/message.txt
docker volume inspect day3-data
docker volume rm day3-data
```

## Troubleshooting
Check mount paths and permissions if files are missing. Removing a volume deletes its data.

## Practice task
Prove data survives container removal; try a read-only bind mount using the example file.

## Interview checkpoint
Explain today's concept, describe the commands you used, and explain how you would diagnose a failed lab.

Bind mount example: `docker run --rm -v "$PWD/message.txt:/message.txt:ro" alpine:3.22 cat /message.txt`.
