import os
import sqlite3

path = os.environ.get("DB_PATH", "data/clinic.db")
os.makedirs(os.path.dirname(path), exist_ok=True)
conn = sqlite3.connect(path)
conn.executescript("""
CREATE TABLE IF NOT EXISTS clinics (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  city TEXT NOT NULL,
  has_stock INTEGER NOT NULL DEFAULT 1
);
""")
if conn.execute("SELECT COUNT(*) FROM clinics").fetchone()[0] == 0:
    conn.executemany(
        "INSERT INTO clinics (name, city, has_stock) VALUES (?, ?, ?)",
        [
            ("Demo Clinic A", "Abuja", 1),
            ("Demo Clinic B", "Abuja", 0),
            ("Demo Clinic C", "Lagos", 1),
        ],
    )
conn.commit()
conn.close()
print("database ready:", path)
