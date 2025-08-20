from flask import Flask, jsonify
import os, time
import psycopg2

app = Flask(__name__)

def get_conn():
    return psycopg2.connect(
        dbname=os.environ.get("DB_NAME", "app"),
        user=os.environ.get("DB_USER", "app"),
        password=os.environ.get("DB_PASSWORD", "app"),
        host=os.environ.get("DB_HOST", "db"),
        port=os.environ.get("DB_PORT", "5432"),
    )

def init_db():
    for _ in range(30):  # wait up to 30s for DB
        try:
            with get_conn() as conn, conn.cursor() as cur:
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS visits(
                        id SERIAL PRIMARY KEY,
                        ts TIMESTAMP DEFAULT NOW()
                    );
                """)
                conn.commit()
                return
        except Exception:
            time.sleep(1)
    raise RuntimeError("DB not reachable")

@app.route("/")
def index():
    init_db()
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("INSERT INTO visits DEFAULT VALUES RETURNING id;")
        cur.execute("SELECT COUNT(*) FROM visits;")
        count = cur.fetchone()[0]
        conn.commit()
    return jsonify({"message": "Hello from Flask + Postgres!", "visits": count})

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
