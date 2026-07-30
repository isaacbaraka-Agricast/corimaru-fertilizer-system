import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib

# ---- Synthetic training data ----
# This is constructed data, not real CORIMARU records (see thesis Section 1.7.1
# for the real data collection plan). It includes FOUR inputs matching the
# Conceptual Framework's original design: growth stage, rainfall, soil pH, and
# water level in the paddy (Low=0, Medium=1, High=2).
#
# The last 4 rows are deliberately added so that growth stage, rainfall, and
# water level are IDENTICAL within each pair, and only soil pH differs -
# forcing the model to genuinely use soil pH, not just the other three inputs.

data = {
    "growth_stage_code": [
        0, 0, 0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1, 1, 1,
        2, 2, 2, 2, 2, 2, 2, 2,
        0, 0, 2, 2,
    ],
    "rainfall_mm": [
        10, 60, 5, 45, 15, 55, 20, 50,
        15, 55, 8, 40, 20, 50, 12, 45,
        20, 50, 12, 45, 18, 52, 22, 48,
        30, 30, 35, 35,
    ],
    "soil_ph": [
        5.5, 6.5, 5.0, 6.8, 5.8, 6.2, 5.6, 6.6,
        6.0, 6.8, 5.4, 6.5, 5.7, 6.6, 5.9, 6.7,
        6.2, 6.9, 5.6, 6.7, 5.9, 6.4, 6.1, 6.8,
        5.3, 6.7, 5.5, 6.8,
    ],
    "water_level_code": [
        0, 2, 0, 2, 1, 1, 0, 2,
        0, 2, 0, 1, 1, 2, 0, 1,
        0, 1, 0, 1, 1, 2, 0, 1,
        1, 1, 1, 1,
    ],
    "fertilizer": [
        "Urea", "NPK 17-17-17", "Urea", "NPK 17-17-17", "Urea", "NPK 17-17-17", "Urea", "NPK 17-17-17",
        "Urea", "NPK 17-17-17", "Urea", "NPK 17-17-17", "NPK 17-17-17", "NPK 17-17-17", "Urea", "NPK 17-17-17",
        "NPK 17-17-17", "Potassium Chloride", "NPK 17-17-17", "Potassium Chloride",
        "Potassium Chloride", "Potassium Chloride", "NPK 17-17-17", "Potassium Chloride",
        "Urea", "NPK 17-17-17", "NPK 17-17-17", "Potassium Chloride",
    ]
}
# growth_stage_code: 0 = vegetative, 1 = tillering, 2 = flowering
# water_level_code: 0 = low, 1 = medium, 2 = high

df = pd.DataFrame(data)
print("Training data:\n", df)

X = df[["growth_stage_code", "rainfall_mm", "soil_ph", "water_level_code"]]
y = df["fertilizer"]

model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

joblib.dump(model, "fertilizer_model.pkl")

print("\nModel trained and saved as fertilizer_model.pkl")
print("\nFeature importance check:")
for feature, importance in zip(X.columns, model.feature_importances_):
    print(f"  {feature}: {importance:.2%}")