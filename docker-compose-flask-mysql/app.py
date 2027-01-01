from flask import Flask, render_template_string, jsonify
import mysql.connector
import os

app = Flask(__name__)

def database_ready():
    connection = None
    cursor = None
    try:
        connection = mysql.connector.connect(
            host="db", user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"], database=os.environ["DB_NAME"],
            connection_timeout=3,
        )
        cursor = connection.cursor()
        cursor.execute("SELECT 1")
        return cursor.fetchone() == (1,)
    except (mysql.connector.Error, KeyError):
        return False
    finally:
        if cursor is not None:
            try:
                cursor.close()
            except mysql.connector.Error:
                pass
        if connection is not None:
            try:
                connection.close()
            except mysql.connector.Error:
                pass


@app.get("/health")
def health():
    return jsonify(status="ok"), 200, {"Cache-Control": "no-store"}


@app.get("/ready")
def ready():
    if database_ready():
        return jsonify(status="ready"), 200, {"Cache-Control": "no-store"}
    return jsonify(status="not_ready"), 503, {"Cache-Control": "no-store"}


@app.route("/")
def home():
    if database_ready():
        status, color, message, http_status = "CONNECTED", "#22c55e", "Application and MySQL connected successfully.", 200
    else:
        status, color, message, http_status = "DISCONNECTED", "#ef4444", "Database connection failed.", 503
    return render_template_string("""
    <!DOCTYPE html>
    <html><head><title>Krishna | DevOps Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
    * { box-sizing: border-box; }
    body { background: #080d18; color: #e2e8f0; font-family: Arial, sans-serif; margin: 0; padding: 50px 20px; }
    .container { max-width: 1000px; margin: auto; }
    h1 { font-size: 42px; color: #38bdf8; }
    .subtitle { color: #94a3b8; }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 20px; margin-top: 35px; }
    .card { background: #111827; border: 1px solid #263449; border-radius: 16px; padding: 25px; }
    .green { color: #22c55e; }
    .status { color: {{ color }}; font-weight: bold; }
    .success { margin-top: 30px; padding: 25px; border: 1px solid {{ color }}; border-radius: 12px; background: #111827; color: {{ color }}; }
    footer { margin-top: 50px; color: #64748b; text-align: center; }
    </style></head><body><div class="container">
    <p class="subtitle">DOCKER COMPOSE / DEVOPS LAB</p>
    <h1>Deployment Dashboard</h1>
    <p class="subtitle">Multi-Container Application Deployment</p>
    <div class="grid">
    <div class="card"><h2>Flask Application</h2><p class="green">● RUNNING</p><p>Port: 5000</p><p>Runtime: Python</p></div>
    <div class="card"><h2>MySQL Database</h2><p class="status">● {{ status }}</p><p>Port: 3306</p><p>Service: db</p></div>
    <div class="card"><h2>Docker Compose</h2><p>Multi-Container Setup</p><p>Services: Web + DB + Testing</p><p>Network: Bridge</p></div>
    </div><div class="success"><h2>Database Connectivity</h2><p>{{ message }}</p></div>
    <footer>Designed by Krishna | Docker DevOps Lab</footer>
    </div></body></html>
    """, status=status, color=color, message=message), http_status

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
