import sqlite3

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [row[0] for row in cursor.fetchall()]
connection.close()

print("Tables in corimaru.db:")
for t in tables:
    print(" -", t)