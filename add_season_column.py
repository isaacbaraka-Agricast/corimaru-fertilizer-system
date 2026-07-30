import sqlite3

conn = sqlite3.connect('corimaru.db')
cur = conn.cursor()

try:
    cur.execute("ALTER TABLE recommendations ADD COLUMN season TEXT")
    print("season column added successfully!")
except sqlite3.OperationalError as e:
    print("Column may already exist:", e)

conn.commit()
conn.close()