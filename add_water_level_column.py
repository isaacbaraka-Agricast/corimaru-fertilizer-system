import sqlite3

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

try:
    cursor.execute("ALTER TABLE recommendations ADD COLUMN water_level TEXT")
    print("Added column: water_level")
except sqlite3.OperationalError as e:
    print("Column may already exist:", e)

connection.commit()
connection.close()
print("Done.")