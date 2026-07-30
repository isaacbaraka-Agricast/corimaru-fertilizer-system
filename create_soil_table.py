import sqlite3

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

# Create the soil data table
cursor.execute("""
CREATE TABLE IF NOT EXISTS soil_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    district TEXT UNIQUE,
    soil_type TEXT,
    average_ph REAL,
    fertility_status TEXT
)
""")

# NOTE: These are placeholder district soil values for this prototype.
# In the real deployed system, these would be replaced with actual
# figures obtained from RwaSIS / RAB, as described in your proposal.
districts = [
    ("Bugesera", "Sandy loam (marshland)", 5.8, "Moderate"),
    ("Nyagatare", "Clay loam", 6.2, "Good"),
    ("Muhanga", "Volcanic loam", 5.5, "Moderate"),
    ("Rusizi", "Alluvial", 6.0, "Good"),
]

for district, soil_type, avg_ph, fertility in districts:
    cursor.execute("""
        INSERT OR IGNORE INTO soil_data (district, soil_type, average_ph, fertility_status)
        VALUES (?, ?, ?, ?)
    """, (district, soil_type, avg_ph, fertility))

connection.commit()
connection.close()

print("Soil data table created and populated.")