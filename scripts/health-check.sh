#!/usr/bin/env bash
URL="${1:-http://localhost:5000/health}"
CODE=$(curl -s -o /dev/null -w "%{http_code}" "$URL" || true)
if [ "$CODE" = "200" ]; then
  echo "$(date -Is) UP $CODE" >> health.log
else
  echo "$(date -Is) DOWN $CODE" >> health.log
  exit 1
fi
