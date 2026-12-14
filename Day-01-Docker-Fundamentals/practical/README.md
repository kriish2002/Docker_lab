# Day 01 — Hands-on labs

Run commands in a Linux terminal. Expected outputs are illustrative; versions and IDs vary.

## Lab 1: Verify installation
```bash
docker --version
docker version
docker info
docker compose version
```
Check that client and server information appears.

## Lab 2: Hello World
```bash
docker run --name day01-hello hello-world
docker images
docker ps
docker ps -a
```
Expected: Hello from Docker! The hello-world container exits after printing its message. docker ps lists running containers; docker ps -a includes stopped containers.

## Lab 3: Nginx
```bash
docker pull nginx:alpine
docker run -d --name day01-nginx -p 8080:80 nginx:alpine
docker ps
curl -I http://localhost:8080
docker logs day01-nginx
docker exec -it day01-nginx sh
```
-d runs in the background; --name assigns a name; -p maps host port 8080 to container port 80. Expected HTTP status: 200 OK. In Codespaces, open port 8080 from the Ports tab and keep it private.

Inside the container:
```sh
hostname
pwd
cat /etc/os-release
ls /usr/share/nginx/html
exit
```

## Lab 4: Ubuntu
```bash
docker run -it --name day01-ubuntu ubuntu:24.04 bash
```
-i keeps standard input open and -t allocates a terminal. Inside Ubuntu:
```bash
pwd
ls
whoami
hostname
cat /etc/os-release
uname -r
echo "Learning Docker Day 01" > /learning.txt
exit
```
Back on the host:
```bash
docker start day01-ubuntu
docker exec day01-ubuntu cat /learning.txt
```
Expected: Learning Docker Day 01. Stopping a container preserves its writable layer; removing it deletes that layer.

## Lab 5: Lifecycle and cleanup
```bash
docker stop day01-nginx
docker ps -a
docker start day01-nginx
docker restart day01-nginx
docker inspect day01-nginx
docker stats --no-stream
docker stop day01-nginx day01-ubuntu
docker rm day01-nginx day01-ubuntu day01-hello
```
Only remove containers created for this lab. Do not use global prune commands on shared environments.
