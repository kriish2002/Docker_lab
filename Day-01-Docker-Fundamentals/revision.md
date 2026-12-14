# Revision and troubleshooting

| Symptom | Check or resolution |
|---|---|
| Cannot connect to daemon | Run docker info; verify the Docker service or Codespaces configuration. |
| Port already allocated | Inspect docker ps; choose an unused host port such as 8081. |
| Container name in use | Inspect docker ps -a; use a different name or remove only your obsolete lab container. |
| Container exited | Check docker logs and docker inspect; inspect the main process exit code. |
| Image pull fails | Check network connectivity, image name and registry authentication. |
| Nginx inaccessible | Check docker ps, port mapping, curl and Codespaces port forwarding. |

## Interview questions
1. What is Docker? A platform to build, distribute and run containerized applications.
2. What is containerization? Running applications in isolated environments sharing an OS kernel.
3. VM vs container? VMs have separate guest OS kernels; containers share the host kernel.
4. What is a daemon? A background service managing Docker objects and requests.
5. What is Docker Hub? A registry for container images.
6. What is an image? A read-only template for creating containers.
7. What is a container? An executable instance of an image.
8. What is containerd? A container lifecycle management service.
9. What is runc? An OCI runtime that creates and starts containers.
10. Why does a container exit? Its main process finishes or fails.

## Assignment
Deploy two Nginx containers on different unused host ports. Verify both with curl, inspect their logs, stop one and compare docker ps with docker ps -a. Remove only your assignment containers afterward.

## References
- https://docs.docker.com/get-started/docker-overview/
- https://docs.docker.com/reference/cli/docker/
