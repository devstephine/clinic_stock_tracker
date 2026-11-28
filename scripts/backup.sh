#!/usr/bin/env bash
set -euo pipefail
DB="${DB_PATH:-data/clinic.db}"
STAMP=$(date +%Y%m%d-%H%M%S)
mkdir -p backups
OUT="backups/clinic-$STAMP.db"
sqlite3 "$DB" ".backup '$OUT'"
test "$(sqlite3 "$OUT" 'PRAGMA integrity_check;')" = "ok"
gzip "$OUT"
aws s3 cp "$OUT.gz" "s3://${BACKUP_BUCKET:-clinic-backups-demo}/"
echo "$(date -Is) backup ok $OUT.gz" >> backup.log
