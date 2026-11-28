import os
import subprocess
import sys

import pytest

from app import app


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DB_PATH", str(tmp_path / "test.db"))
    subprocess.run([sys.executable, "init_db.py"], check=True, env=os.environ.copy())
    return app.test_client()


def test_health_ok(client):
    assert client.get("/health").status_code == 200


def test_clinics_returns_three(client):
    assert len(client.get("/clinics").get_json()) == 3


def test_health_when_db_missing(monkeypatch, tmp_path):
    monkeypatch.setenv("DB_PATH", str(tmp_path / "missing.db"))
    assert app.test_client().get("/health").status_code == 503


def test_security_headers(client):
    assert client.get("/health").headers["X-Content-Type-Options"] == "nosniff"
