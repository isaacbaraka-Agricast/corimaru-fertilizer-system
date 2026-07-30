import sqlite3

conn = sqlite3.connect('corimaru.db')
cur = conn.cursor()

# Rice growth stages
cur.execute("""
CREATE TABLE IF NOT EXISTS crop_stages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    stage_name TEXT UNIQUE,
    stage_order INTEGER,
    typical_duration_days INTEGER
)
""")

# Visible symptoms/criteria for a stunted crop at each stage
cur.execute("""
CREATE TABLE IF NOT EXISTS stage_criteria (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    stage_id INTEGER,
    criterion_text TEXT,
    criterion_text_kiny TEXT,
    deficiency_type TEXT,
    FOREIGN KEY (stage_id) REFERENCES crop_stages (id)
)
""")

# Fertilizer recommendation per deficiency type identified from criteria
cur.execute("""
CREATE TABLE IF NOT EXISTS stage_fertilizer_map (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    stage_id INTEGER,
    deficiency_type TEXT,
    fertilizer_name TEXT,
    quantity_kg_per_ha REAL,
    application_notes TEXT,
    FOREIGN KEY (stage_id) REFERENCES crop_stages (id)
)
""")

conn.commit()
conn.close()
print("Stage/criteria/fertilizer tables created successfully!")