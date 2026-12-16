# Docker Compose Flask + MySQL + Nginx

Docker learning series: multi-container deployment.

Copy `.env.example` to `.env` and set local passwords. Run `docker compose up --build -d`, then `docker compose ps`.

- Flask dashboard: http://localhost:5000
- Nginx testing: http://localhost:8085
- MySQL: internal service `db`, port 3306, persistent named volume.

Compose builds Flask and pulls MySQL and Nginx as needed. MySQL healthcheck gates Flask startup. Services share the default Compose network. Stop with `docker compose down` (keeps database volume).

If reusing an existing database volume, use its original credentials; changing environment variables does not reset existing MySQL users.
