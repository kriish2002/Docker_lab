# Day 07 — Final project and CI/CD workflow

## Simple explanation
Build a small Python API, test it locally, package it, then run it with Compose. CI validates changes; CD deploys approved artifacts. Registry tags identify versions; production should use reviewed immutable digests, secrets management and monitoring.

## Hands-on lab
Run from this day's directory in Bash or a compatible terminal (Windows users can use WSL or Codespaces). Start Docker first. Run one lab at a time.

```sh
python -m unittest discover -s tests
docker compose config
docker compose up -d --build
curl http://localhost:8080/health
curl http://localhost:8080/
docker compose ps
docker compose down
```

## Troubleshooting
If tests fail, fix before building. If health fails, inspect logs and port configuration. The active PR workflow runs unit tests, Compose config validation and a local image build. It does not publish or deploy.

## Practice task
Create a feature branch, change the API message, run tests, commit and raise a PR. Review before merging.

## Interview checkpoint
Explain today's concept, describe the commands you used, and explain how you would diagnose a failed lab.

Registry practice (optional): `docker login`, `docker tag day7-image YOUR_USER/day7:1.0`, `docker push YOUR_USER/day7:1.0`. First build with `docker build -t day7-image .`; replace YOUR_USER with your registry account. Only publish after reviewing content. The sample CI remains in ci-example.yml for reference; the active workflow lives at .github/workflows/docker-course.yml.
