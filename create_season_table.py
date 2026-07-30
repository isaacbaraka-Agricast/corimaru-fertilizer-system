import sqlite3

conn = sqlite3.connect('corimaru.db')
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS season_adjustments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    season TEXT,
    deficiency_type TEXT,
    quantity_multiplier REAL,
    notes TEXT
)
""")

# Season A: heavier rains -> higher nitrogen leaching risk -> split doses, slightly higher total N
# Season B: more moderate rainfall -> standard dosing, less leaching concern
adjustments = [
    ("A", "Nitrogen", 1.15, "Season A has heavier rainfall; nitrogen leaches faster in flooded paddies. Apply in 2 split doses rather than all at once."),
    ("A", "Phosphorus", 1.0, "Phosphorus is less mobile in soil and not significantly affected by season A rainfall."),
    ("A", "Potassium", 1.0, "Standard potassium dosing applies in season A."),
    ("B", "Nitrogen", 1.0, "Season B has more moderate rainfall; standard nitrogen dosing applies, single or split application both acceptable."),
    ("B", "Phosphorus", 1.0, "Standard phosphorus dosing applies in season B."),
    ("B", "Potassium", 1.0, "Standard potassium dosing applies in season B."),
]

for season, deficiency, multiplier, notes in adjustments:
    cur.execute(
        "INSERT INTO season_adjustments (season, deficiency_type, quantity_multiplier, notes) VALUES (?, ?, ?, ?)",
        (season, deficiency, multiplier, notes)
    )

conn.commit()
conn.close()
print("Season adjustments table created and seeded!")