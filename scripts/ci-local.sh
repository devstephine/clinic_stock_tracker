#!/usr/bin/env bash
set -euo pipefail
echo "== lint =="; flake8 app.py init_db.py tests --max-line-length 100
echo "== security lint =="; bandit -q -r app.py init_db.py
echo "== tests =="; pytest -q
echo "ALL CHECKS PASSED"
