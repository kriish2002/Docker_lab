# Day 02 — Dockerfile, custom images and application deployment

Day 1 taught us how to run existing images. Today we build our own image, deploy a website, update it to a new version and troubleshoot it like a DevOps engineer.

## Learning objectives
- Understand Dockerfile instructions, build context, image layers and caching.
- Build, tag, inspect and manage custom Docker images.
- Deploy two versions of an Nginx website on different host ports.
- Verify the application using the browser, curl, logs and container inspection.
- Understand how the same approach can package a portfolio or static web application.

## Folder structure
```text
day-02-images/
├── README.md          # Start here: theory and practical lab
├── NOTES.md           # Detailed explanations and interview questions
├── COMMANDS.md        # Command reference and troubleshooting
├── Dockerfile         # Version 1
├── index.html         # Version 1 website
├── Dockerfile.v2      # Version 2
├── index-v2.html      # Updated website
├── .dockerignore     # Files excluded from the build context
└── smoke-test.sh      # Optional automated build and HTTP verification
```

## 1. How Docker builds and runs an application

```text
HTML + Dockerfile → docker build → Docker image → docker run → Container
                                                                  |
Browser (host port 8082) ──────────────────────────────────→ Nginx (port 80)
```

An image is a packaged template. A container is an instance of that image. A Dockerfile is the set of build instructions. Here Nginx serves our HTML without installing a web server directly on the host.

## 2. Prerequisites

Use a Linux VM, WSL, or Docker Desktop with Docker running. From the repository root:

```bash
cd course/day-02-images
docker version
docker info
```

If running on a Linux VM and access is denied, use an authorized Docker setup (or sudo as required by your environment).

## 3. Understand the Dockerfile

```dockerfile
FROM nginx:stable-alpine
COPY index.html /usr/share/nginx/html/index.html
EXPOSE 80
```

| Instruction | Explanation |
| --- | --- |
| FROM | Uses the existing Alpine-based Nginx image. |
| COPY | Places our page inside the web server's document root. |
| EXPOSE | Documents the container port; it does not publish it to the host. |

The base image already supplies the startup command for Nginx, so our Dockerfile does not need its own CMD. The final dot in the build command is the build context (current directory).

## 4. Practical: build and deploy version 1

Run these commands from this directory. Choose free ports if 8082 or 8083 are already in use.

```bash
docker build -t krish-web:v1 .
docker image ls
docker history krish-web:v1
docker run -d --name krish-web-container -p 127.0.0.1:8082:80 krish-web:v1
docker ps
curl -I http://localhost:8082
curl http://localhost:8082
```

- `-t` assigns the image name and tag.
- `-d` starts the container in the background.
- `--name` gives it a readable name.
- `-p 127.0.0.1:8082:80` forwards host port 8082 to container port 80 on the local host only.
- Expected HTTP status: 200. The page should display **Docker Lab — Version 1**.

Open http://localhost:8082 on the Docker host.

## 5. Practical: build and deploy version 2

We have an updated HTML page and a second Dockerfile. Keep V1 running so both versions can be compared.

```bash
docker build -f Dockerfile.v2 -t krish-web:v2 .
docker run -d --name krish-web-v2 -p 127.0.0.1:8083:80 krish-web:v2
docker ps
docker image ls
curl -I http://localhost:8083
curl http://localhost:8083
docker history krish-web:v2
```

| Image | Container | Host URL | Expected heading |
| --- | --- | --- | --- |
| krish-web:v1 | krish-web-container | http://localhost:8082 | Docker Lab — Version 1 |
| krish-web:v2 | krish-web-v2 | http://localhost:8083 | Docker Lab — Version 2 |

Both containers listen on port 80 internally, but they have unique host ports. A new image build does not automatically update an existing container.

### Access from your own computer when Docker runs on a remote VM

The loopback-only ports above are intentionally private. With SSH access, tunnel the ports from your local computer:

```bash
ssh -L 8082:127.0.0.1:8082 -L 8083:127.0.0.1:8083 USER@VM_IP
```

Then open both localhost URLs in your local browser. In Codespaces, use private port forwarding. Do not expose the demo publicly unless explicitly required and authorized.

## 6. Manage and inspect the containers

```bash
docker logs krish-web-v2
docker exec -it krish-web-v2 sh
```

Inside the shell, run:

```sh
ls /usr/share/nginx/html/
cat /usr/share/nginx/html/index.html
exit
```

Back on the Docker host:

```bash
docker inspect krish-web-v2
docker port krish-web-v2
docker stats --no-stream krish-web-v2
docker tag krish-web:v2 krish-web:demo
```

## 7. Optional: automated validation

Run `bash smoke-test.sh` to build both versions, start isolated temporary containers on free loopback ports, verify page contents and remove only the test containers. Requires Docker and curl.

## 8. Clean up

Only remove the lab containers and images you no longer need.

```bash
docker stop krish-web-container krish-web-v2
docker rm krish-web-container krish-web-v2
# Optional:
docker image rm krish-web:demo krish-web:v1 krish-web:v2
```

Avoid global prune commands on shared or production machines.

## 9. Revision material

- [Detailed theory and interview questions](NOTES.md)
- [Commands and troubleshooting guide](COMMANDS.md)
- [Day 1 — Docker basics](../day-01-basics/README.md)
- [Day 3 — Storage](../day-03-storage/README.md)

## Completion checklist

- [ ] Build and inspect a custom image.
- [ ] Deploy V1 on port 8082.
- [ ] Build V2 without overwriting V1.
- [ ] Deploy V2 on port 8083 and compare the pages.
- [ ] Read logs and inspect files inside the container.
- [ ] Explain image vs container, COPY vs RUN, and EXPOSE vs port publishing.
- [ ] Troubleshoot one intentionally changed port or build-context error.

Expected outcomes are provided for hands-on verification, not as a claim that every command has already been run on your machine.
