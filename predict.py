import joblib
import pandas as pd
import sqlite3

# Load the trained model we saved earlier
model = joblib.load("fertilizer_model.pkl")

print("=== CORIMARU Fertilizer Recommendation (Machine Learning Version) ===")

# Ask for farmer info and crop data
farmer_name = input("Farmer name: ")
stage_input = input("Growth stage (vegetative/tillering/flowering): ")
rainfall = float(input("Rainfall in the last 7 days (mm): "))
soil_ph = float(input("Soil pH (e.g. 6.0): "))

# Convert the word into the number code the model understands
stage_map = {"vegetative": 0, "tillering": 1, "flowering": 2}
stage_code = stage_map.get(stage_input)

if stage_code is None:
    print("Unknown growth stage entered.")
else:
    # Ask the model to predict
    input_data = pd.DataFrame([[stage_code, rainfall, soil_ph]],
                              columns=["growth_stage_code", "rainfall_mm", "soil_ph"])
    prediction = model.predict(input_data)
    fertilizer = prediction[0]

    print("\nRecommended fertilizer:", fertilizer)

    # ---- Save this recommendation into the database ----
    connection = sqlite3.connect("corimaru.db")
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO recommendations (farmer_name, growth_stage, rainfall_mm, soil_ph, fertilizer_recommended)
        VALUES (?, ?, ?, ?, ?)
    """, (farmer_name, stage_input, rainfall, soil_ph, fertilizer))
    connection.commit()
    connection.close()

    print("Saved to database!")