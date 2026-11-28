#!/usr/bin/env bash
set -euo pipefail
LATEST=$(ls -t backups/*.db.gz | head -1)
gunzip -c "$LATEST" > /tmp/restore-test.db
sqlite3 /tmp/restore-test.db "SELECT COUNT(*) FROM clinics;"
echo "restore test ok from $LATEST"

