import sqlite3

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

for table in ["crop_stages", "stage_criteria", "stage_fertilizer_map", "season_adjustments"]:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"{table}: {count} rows")

connection.close()