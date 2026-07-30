import sqlite3

connection = sqlite3.connect("corimaru.db")
cursor = connection.cursor()

# Remove the districts outside our case study scope
cursor.execute("DELETE FROM soil_data WHERE district != 'Bugesera'")

connection.commit()
connection.close()

print("Soil database corrected — now scoped to Bugesera only, matching the proposal.")