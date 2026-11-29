# Incident Report: Database Unavailability

## What happened
The application lost the ability to read the SQLite database, causing the /health endpoint to return a 503 Service Unavailable error. 

## How I detected it
The health-check script continuously polls the endpoint. It successfully caught the failure and logged it in `health.log`.

## Root cause
File permissions on the database file (`data/clinic.db`) were modified to `000`, removing read and write access from the application.

## Fix
Restored standard file permissions (`644`) to the database file, allowing the application to reconnect and serve requests successfully.

## Prevention
Automated backups are run via `scripts/backup.sh`, and the restore process is validated using `scripts/restore-test.sh`. In a real-world scenario, file integrity monitoring (FIM) would be used to alert on sudden permission changes.

## Time to recover
Less than 1 minute (manual detection and permission restore).
