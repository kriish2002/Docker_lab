# Docker fundamentals

## Why Docker?
An application may work on a developer machine but fail in production because runtime versions, libraries or configuration differ. Docker packages application code, runtime and dependencies into an image, improving consistency across compatible environments. External configuration and data still need management.

## Virtualization
A hypervisor creates virtual machines on physical hardware. Each VM has a guest OS. Type 1 hypervisors run directly on hardware (e.g. ESXi); Type 2 hypervisors run on a host OS (e.g. VirtualBox).

## Containerization
Containers isolate processes and share the host kernel. Think of apartments sharing a building's infrastructure while maintaining separate living spaces.

| Feature | VM | Container |
|---|---|---|
| Isolation | Virtual hardware | OS processes |
| OS | Separate guest OS | Shared kernel |
| Startup | Typically slower | Typically faster |
| Resources | Generally higher | Generally lower |

Linux containers on Windows typically use a Linux VM or WSL 2.

## What is Docker?
Docker is a platform for building, distributing and running containerized applications. Benefits include consistent environments, repeatable deployments, resource efficiency and CI/CD integration.

## Architecture
```mermaid
flowchart TD
  CLI[Docker CLI] -->|REST API| D[Docker daemon]
  D <-->|Pull and push| R[Registry]
  D --> I[Local images]
  D --> C[containerd]
  C --> O[OCI runtime: runc]
  O --> P[Container processes]
  P --> K[Host kernel]
```

- Client: accepts CLI commands.
- Daemon: manages Docker objects and requests.
- REST API: communication interface.
- Engine: client/server container technology.
- Image: read-only template containing application files and configuration.
- Container: executable instance of an image, with a writable layer.
- Registry: stores and distributes images, e.g. Docker Hub.
- containerd: manages container lifecycle.
- runc: OCI runtime that creates and starts containers.

When running docker run nginx, the daemon checks for the image locally, pulls it if needed, prepares the container and starts its process through the runtime. Containers stop when their main process exits. Linux namespaces provide isolation and cgroups control resources.
