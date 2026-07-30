import sqlite3

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM recommendations")
rows = cursor.fetchall()

print("=== All CORIMARU Recommendations Saved So Far ===\n")

if not rows:
    print("No records yet.")
else:
    for row in rows:
        print(f"ID: {row[0]}")
        print(f"  Farmer: {row[1]}")
        print(f"  Growth stage: {row[2]}")
        print(f"  Rainfall: {row[3]} mm")
        print(f"  Soil pH: {row[4]}")
        print(f"  Fertilizer recommended: {row[5]}")
        print("-" * 40)

connection.close()