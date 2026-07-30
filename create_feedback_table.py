import sqlite3

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    recommendation_id INTEGER,
    farmer_name TEXT,
    outcome_rating INTEGER,
    comments TEXT,
    FOREIGN KEY (recommendation_id) REFERENCES recommendations (id)
)
""")

connection.commit()
connection.close()

print("Feedback table created successfully.")