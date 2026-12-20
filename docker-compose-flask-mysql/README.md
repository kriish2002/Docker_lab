# Docker Compose Flask + MySQL + Nginx

Docker learning series: multi-container deployment.

Copy `.env.example` to `.env` and set local passwords. Run `docker compose up --build -d`, then `docker compose ps`.

- Flask dashboard: http://localhost:5000
- Nginx testing: http://localhost:8085
- MySQL: internal service `db`, port 3306, persistent named volume.

Compose builds Flask and pulls MySQL and Nginx as needed. MySQL healthcheck gates Flask startup. Services share the default Compose network. Stop with `docker compose down` (keeps database volume).

If reusing an existing database volume, use its original credentials; changing environment variables does not reset existing MySQL users.

## Health endpoints

- `GET /health`: Flask process is responding, independent of MySQL.
- `GET /ready`: returns HTTP 200 when the database responds to SELECT 1, or 503 if unavailable.
- `docker compose ps` reports the web service's readiness health check.

For offline unit tests, install the lab requirements and run `python -m unittest -v test_app` inside this directory. Tests mock MySQL and don't need a live database.
