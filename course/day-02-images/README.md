# Day 02 — Dockerfile and image lifecycle

## Simple explanation
A Dockerfile describes how to build an image. FROM selects a base, COPY adds files, RUN executes build steps, CMD sets the default command, EXPOSE documents a port. Build context is the directory sent to the builder. Layers can be cached.

## Hands-on lab
Run from this day's directory in Bash or a compatible terminal (Windows users can use WSL or Codespaces). Start Docker first. Run one lab at a time.

```sh
docker build -t day2-web:1.0 .
docker image ls
docker history day2-web:1.0
docker run --rm -d --name day2 -p 127.0.0.1:8080:80 day2-web:1.0
curl http://localhost:8080
docker stop day2
docker tag day2-web:1.0 day2-web:demo
```

## Troubleshooting
COPY failures usually mean wrong build context or ignored files. Rebuild after editing index.html.

## Practice task
Change the HTML, rebuild with tag 2.0 and compare image history.

## Interview checkpoint
Explain today's concept, describe the commands you used, and explain how you would diagnose a failed lab.
