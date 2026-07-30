import sqlite3

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sensor_readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    soil_ph REAL,
    soil_moisture REAL,
    recorded_at TEXT
)
""")

connection.commit()
connection.close()

print("sensor_readings table created successfully.")