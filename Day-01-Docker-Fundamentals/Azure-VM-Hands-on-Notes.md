# Day 1 — Docker fundamentals on Azure VM

Easy English + Hinglish notes based on our hands-on lab. Run Docker commands on the Azure host, not inside the Ubuntu container.

## 1. What is Docker?
Docker packages an application and its dependencies into an image and runs isolated containers from it. Image = template; container = instance. Containers share the host kernel, unlike typical VMs which run their own guest OS.

## 2. Architecture
Client (docker CLI) → daemon (Docker Engine) → local image check → registry (Docker Hub, if image missing) → create and start container.
Example: docker run hello-world downloads the image if needed, creates a container, prints a message and exits with code 0.

## 3. Azure Ubuntu setup
Create an Ubuntu VM, allow SSH TCP 22 from your IP, connect from your laptop:
```bash
ssh krishna@VM_PUBLIC_IP
```
Replace VM_PUBLIC_IP with the actual address. Type it manually if copied characters cause hostname resolution errors.
On the VM:
```bash
sudo apt update
sudo apt install -y docker.io git curl
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
newgrp docker
id
docker --version
docker run hello-world
```
usermod modifies a Linux user; -a appends, -G specifies supplementary groups. newgrp opens a shell with the new group. Docker group grants effectively root-level privileges; use only for trusted users.

## 4. Images and containers
```bash
docker pull ubuntu
docker images
docker ps
docker ps -a
docker run -it --name ubuntu-lab ubuntu bash
```
pull downloads an image; run creates and starts a NEW container; -i keeps stdin open; -t allocates a terminal; --name assigns a name. Use a fresh name if already taken.
Inside the container:
```bash
whoami
hostname
pwd
ls -la
cat /etc/os-release
mkdir -p /practice
echo "Docker Day 1" > /practice/day1.txt
cat /practice/day1.txt
exit
```
Host prompt: krishna@docker-lab-vm. Container prompt: root@container-id. Docker CLI is on host, so exit before docker ps. Ctrl+C is not the same as exit.

## 5. Lifecycle and attach/detach
On host:
```bash
docker ps -a
docker start -ai ubuntu-lab
```
Press Ctrl+P, release, then Ctrl+Q (no Enter). Container remains running.
```bash
docker ps
docker attach ubuntu-lab
```
Detach again with Ctrl+P then Ctrl+Q.
```bash
docker exec -it ubuntu-lab bash
cat /practice/day1.txt
exit
docker logs ubuntu-lab
docker inspect ubuntu-lab
docker restart ubuntu-lab
docker stop ubuntu-lab
```
attach connects to the main process; exec creates a new process. Exiting an exec shell does not stop the main process. start starts an existing stopped container. Data in the writable layer survives stop/start but not removal. Logs show captured stdout/stderr, not every filesystem change.

## 6. NGINX deployment
On host (skip creation if your nginx container already exists):
```bash
docker pull nginx
docker run -d --name nginx -p 8080:80 nginx
docker ps
docker logs nginx
curl -I http://localhost:8080
```
-d runs in background; -p HOST:CONTAINER publishes host TCP 8080 to container TCP 80. Expected HTTP 200 OK.
Browser → Azure public IP:8080 → NSG → Docker port mapping → NGINX.
Azure Portal > VM > Networking > Network settings > inbound rule: source your public IP, source port *, destination port 8080, TCP, Allow, unused priority e.g. 310. Open http://VM_PUBLIC_IP:8080. Do not expose unnecessary ports.

## 7. Custom HTML without Dockerfile
```bash
mkdir -p ~/docker-practice/day01
cd ~/docker-practice/day01
cat > index.html <<'EOF'
<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>Docker Day 1</title></head>
<body><h1>Welcome to Krishan's DevOps Lab</h1><p>Running on Azure with Docker and NGINX.</p></body>
</html>
EOF
ls -l index.html
docker cp index.html nginx:/usr/share/nginx/html/index.html
docker exec nginx cat /usr/share/nginx/html/index.html
curl http://localhost:8080
```
Refresh browser with Ctrl+Shift+R. No restart needed. docker cp changes the existing container, not the original image. Day 2 will build a reproducible image.

## 8. Troubleshooting from our lab
| Error | Cause / fix |
|---|---|
| Could not resolve hostname with escaped characters | Retype SSH IP without hidden characters |
| docker usermod -aG | Use sudo usermod -aG docker $USER |
| groups -la | Use id or groups |
| docker run hello world | Correct image name: docker run hello-world |
| docker: command not found inside Ubuntu | Return to host using exit or detach |
| Browser fails but curl returns 200 | Check current public IP, Azure NSG, client network and firewall; local service works |
| Default nginx page remains | Check host index.html, docker cp, container file and browser cache |
| cat: index.html: No such file | Create the file with the heredoc above |

## 9. Cleanup (optional; removes lab containers and their writable data)
```bash
docker stop nginx
docker rm nginx ubuntu-lab
docker ps -a
docker images
```
Only remove ubuntu-lab after stopping it. Remove unused images individually with docker rmi ubuntu nginx if no containers reference them. Keep the HTML source in Git. Deallocate the Azure VM after practice; disk and public IP charges may continue.

## 10. Interview revision
- What is Docker? A platform for building, distributing and running containerized applications.
- Image vs container? Template vs running or stopped instance.
- docker run vs start? Create a new container vs start an existing one.
- attach vs exec? Existing main process vs new process.
- Why port mapping? To access a container service through a host port.
- Why docker ps -a? Includes stopped containers.
- Why hello-world exits? Its main process finishes successfully.

## Lab status
Docker installation, hello-world, Ubuntu, detach and NGINX HTTP response were observed in the session. Custom HTML verification and cleanup remain exercises; not claimed as completed.
