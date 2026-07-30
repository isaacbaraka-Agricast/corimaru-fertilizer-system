import sqlite3

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

cursor.execute("SELECT district, soil_type, average_ph, fertility_status FROM soil_data")
rows = cursor.fetchall()

print("=== CORIMARU Soil Database ===\n")
for row in rows:
    print(f"District: {row[0]}")
    print(f"  Soil type: {row[1]}")
    print(f"  Average pH: {row[2]}")
    print(f"  Fertility: {row[3]}")
    print("-" * 30)

connection.close()