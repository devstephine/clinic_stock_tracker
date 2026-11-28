import os
import sqlite3
from flask import Flask, jsonify

app = Flask(__name__)


def db_path():
    return os.environ.get("DB_PATH", "data/clinic.db")


def get_conn():
    conn = sqlite3.connect(db_path())
    conn.row_factory = sqlite3.Row
    return conn


@app.after_request
def add_security_headers(resp):
    resp.headers["X-Content-Type-Options"] = "nosniff"
    resp.headers["X-Frame-Options"] = "DENY"
    resp.headers["Content-Security-Policy"] = "default-src 'none'"
    return resp


@app.get("/health")
def health():
    try:
        conn = get_conn()
        conn.execute("SELECT 1 FROM clinics LIMIT 1")
        conn.close()
        return jsonify(status="ok"), 200
    except Exception as e:
        return jsonify(status="error", detail=str(e)), 503


@app.get("/clinics")
def clinics():
    conn = get_conn()
    rows = conn.execute(
        "SELECT id, name, city, has_stock FROM clinics ORDER BY id"
    ).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])
