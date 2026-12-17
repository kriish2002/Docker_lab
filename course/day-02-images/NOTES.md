# Day 02 — Detailed Docker notes

## 1. Dockerfile and instructions

A Dockerfile is a text file containing instructions used by Docker to assemble an image. It gives teams a repeatable method to package an application.

| Instruction | What it does | Example |
| --- | --- | --- |
| FROM | Selects a base image and starts a build stage | FROM nginx:stable-alpine |
| WORKDIR | Sets the working directory for subsequent instructions | WORKDIR /app |
| COPY | Copies files from the build context | COPY index.html /usr/share/nginx/html/index.html |
| ADD | Copies files and supports additional features, such as local tar extraction | ADD archive.tar /app/ |
| RUN | Executes a command during image build | RUN apk add --no-cache curl |
| ENV | Sets an environment variable in the image | ENV APP_ENV=production |
| ARG | Declares a build-time argument | ARG APP_VERSION=1 |
| EXPOSE | Documents the port used by the container | EXPOSE 80 |
| CMD | Defines a default command or arguments at runtime | CMD ["nginx", "-g", "daemon off;"] |
| ENTRYPOINT | Defines the main executable | ENTRYPOINT ["nginx"] |

These are explanatory examples, not instructions to combine blindly into one Dockerfile. Prefer COPY over ADD for ordinary local file copying. Never put secrets in ARG, ENV or image layers.

## 2. Image lifecycle

1. Write or update the application source.
2. Write a Dockerfile.
3. Build an image with docker build.
4. Tag the image using a meaningful version.
5. Run a container from that image.
6. Validate the application.
7. Optionally push the image to an authorized registry.
8. Replace containers when deploying a new version.

A tag such as v1 or v2 is a mutable name referencing an image; an image ID/digest identifies content. Rebuilding the same tag does not change containers that were already created from it.

## 3. Layers, caching and build context

Docker images are assembled from filesystem layers plus configuration metadata. A change in an earlier build instruction can invalidate later cached steps. Copy dependency manifests before application code in larger projects when possible, so code changes do not unnecessarily repeat dependency installation.

Build context is the set of files made available to the builder. COPY cannot read arbitrary files outside it. The final dot in `docker build -t krish-web:v1 .` selects the current directory.

A .dockerignore prevents unnecessary files from entering the build context. This makes builds cleaner and reduces accidental inclusion of sensitive data. It is not a replacement for proper secrets management.

## 4. Port mapping

`-p 127.0.0.1:8082:80` means:
- 127.0.0.1 — bind only on the Docker host's loopback interface.
- 8082 — host port.
- 80 — container port.

EXPOSE alone does not create a host port binding. Multiple containers may use the same internal port, provided their host bindings do not conflict.

## 5. Container lifecycle

- docker create: creates a container without starting it.
- docker run: creates and starts a new container.
- docker stop: gracefully stops a running container, then kills it if its timeout is exceeded.
- docker start: starts an existing stopped container.
- docker restart: stops and starts an existing container.
- docker exec: executes a separate command in a running container.
- docker attach: connects to the running container's main process streams.
- docker rm: removes a container (stop it first for normal cleanup).

For an interactive terminal, Ctrl+P followed by Ctrl+Q is the default detach sequence when supported, rather than stopping the main process.

## 6. Image registry workflow (optional)

To publish, authenticate to your authorized registry, create or use a repository you have permission to write to, then use the correct namespace:

```bash
docker login
docker tag krish-web:v2 YOUR_USERNAME/krish-web:v2
docker push YOUR_USERNAME/krish-web:v2
docker pull YOUR_USERNAME/krish-web:v2
docker logout
```

Replace YOUR_USERNAME first. This is optional and does not publish anything until you execute it.

## 7. Interview Q&A

**What is a Dockerfile?**  
It is a set of instructions that Docker uses to build an image, including the base image, application files and runtime configuration.

**What is the difference between an image and a container?**  
An image is the packaged template. A container is a runnable instance of that template with its own writable layer.

**What is the difference between RUN and CMD?**  
RUN executes at build time, while CMD provides the default command or arguments when a container starts.

**What is the difference between CMD and ENTRYPOINT?**  
ENTRYPOINT sets the executable and CMD often supplies default arguments. Runtime arguments can override CMD; overriding ENTRYPOINT requires an explicit option.

**What is the difference between EXPOSE and -p?**  
EXPOSE documents a port; -p connects a host port to a container port.

**Why use a .dockerignore file?**  
To exclude files that are not needed in the build context, reduce build overhead and help avoid copying accidental files.

**What happens if you edit the HTML after building?**  
The existing image does not change. Build a new image and create a new container from it.

**How can two containers both use port 80?**  
They have their own network namespaces in the normal bridge network. Map them to different host ports, such as 8082 and 8083.

**How do you investigate a failed container?**  
I start with docker ps -a, check the exit status with docker inspect, read docker logs, verify the command and configuration, then fix the root cause and recreate or restart as appropriate.

**How can you reduce image size?**  
Use a suitable minimal base image, avoid unnecessary packages and files, and consider multi-stage builds when a separate compile stage is required.

## 8. Real DevOps application

The same static-site pattern works for an HTML/CSS portfolio. For a React/Vite project, a typical production approach uses a Node build stage and an Nginx runtime stage that serves the generated dist directory. That is a next-step exercise, not a required dependency for today's static website.
