import sqlite3

conn = sqlite3.connect('corimaru.db')
cur = conn.execute("SELECT name, sql FROM sqlite_master WHERE type='table'")
for name, sql in cur:
    print(f"\n--- {name} ---")
    print(sql)
conn.close()