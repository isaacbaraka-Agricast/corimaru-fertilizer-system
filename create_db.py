import sqlite3

# Connect to (or create) our database file
connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

# Create a table to store every recommendation ever made
cursor.execute("""
CREATE TABLE IF NOT EXISTS recommendations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    farmer_name TEXT,
    growth_stage TEXT,
    rainfall_mm REAL,
    soil_ph REAL,
    fertilizer_recommended TEXT
)
""")

connection.commit()
connection.close()

print("Database created successfully! File: corimaru.db")