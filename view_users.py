import sqlite3

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

cursor.execute("SELECT id, username, role FROM users")
rows = cursor.fetchall()

print("=== CORIMARU System Users ===\n")
for row in rows:
    print(f"ID: {row[0]}  Username: {row[1]}  Role: {row[2]}")

connection.close()