import sqlite3

conn = sqlite3.connect('corimaru.db')
cur = conn.cursor()

# --- Stages ---
stages = [
    ("vegetative", 1, 25),
    ("tillering", 2, 20),
    ("flowering", 3, 15),
]
for name, order, duration in stages:
    cur.execute(
        "INSERT OR IGNORE INTO crop_stages (stage_name, stage_order, typical_duration_days) VALUES (?, ?, ?)",
        (name, order, duration)
    )

conn.commit()

# Get stage IDs
stage_ids = {}
for row in cur.execute("SELECT id, stage_name FROM crop_stages"):
    stage_ids[row[1]] = row[0]

# --- Criteria (farmer-facing symptoms) per stage ---
criteria = [
    # (stage, criterion_text, criterion_text_kiny, deficiency_type)
    ("vegetative", "Leaves look pale yellow-green, not deep green", "Amababi arabona yerurutse (icyatsi cyoroheje)", "Nitrogen"),
    ("vegetative", "Leaf tips are yellowing or drying", "Imbibi z'amababi zirumbuka cyangwa zikuma", "Nitrogen"),
    ("vegetative", "Leaves are narrow, short, and stand upright", "Amababi ni magufi kandi arahagaze neza", "Phosphorus"),
    ("vegetative", "Leaves have a dark, dull green or slightly purple tint", "Amababi afite ibara ry'umukara cyangwa umuhondo", "Phosphorus"),
    ("vegetative", "Plant is visibly shorter than expected for its age", "Igihingwa kigufi ugereranyije n'igihe cyamaze gitewe", "Phosphorus"),

    ("tillering", "Few new stems (tillers) are forming", "Amashami mashya (tillers) ntabwo yiyongera", "Potassium"),
    ("tillering", "Leaves remain yellowish-green with poor color", "Amababi akomeza kuba yerurutse", "Nitrogen"),
    ("tillering", "Older leaves have yellow-brown edges or spots", "Amababi akuze afite imbibi z'umuhondo", "Potassium"),
    ("tillering", "Overall growth looks slow and thin", "Igihingwa gikura buhoro kandi gifite ubunini buke", "Phosphorus"),

    ("flowering", "Older leaves turning yellow then brown", "Amababi akuze arahinduka umuhondo hanyuma umukara", "Potassium"),
    ("flowering", "Upper leaves drooping or bending down", "Amababi yo hejuru arunama", "Potassium"),
    ("flowering", "Flowering is delayed compared to normal timing", "Indabo zitinze kugaragara", "Phosphorus"),
]

for stage_name, text, text_kiny, deficiency in criteria:
    cur.execute(
        "INSERT INTO stage_criteria (stage_id, criterion_text, criterion_text_kiny, deficiency_type) VALUES (?, ?, ?, ?)",
        (stage_ids[stage_name], text, text_kiny, deficiency)
    )

# --- Fertilizer recommendations per deficiency type per stage ---
fert_map = [
    # (stage, deficiency_type, fertilizer_name, qty_kg_per_ha, notes)
    ("vegetative", "Nitrogen", "Urea (46-0-0)", 50, "Apply and incorporate into moist soil; split into 2 applications if possible"),
    ("vegetative", "Phosphorus", "DAP (18-46-0)", 40, "Apply early; phosphorus is most effective when applied at planting/early growth"),

    ("tillering", "Nitrogen", "Urea (46-0-0)", 40, "Top-dress during active tillering for best tiller response"),
    ("tillering", "Phosphorus", "DAP (18-46-0)", 30, "Apply if not already applied at planting"),
    ("tillering", "Potassium", "Muriate of Potash / NPK 17-17-17", 30, "Supports tiller development and stem strength"),

    ("flowering", "Potassium", "Muriate of Potash (0-0-60)", 35, "Apply at panicle initiation for best grain-fill response"),
    ("flowering", "Phosphorus", "NPK 17-17-17", 20, "Supports flowering and grain development if P is still low"),
]

for stage_name, deficiency, fert, qty, notes in fert_map:
    cur.execute(
        "INSERT INTO stage_fertilizer_map (stage_id, deficiency_type, fertilizer_name, quantity_kg_per_ha, application_notes) VALUES (?, ?, ?, ?, ?)",
        (stage_ids[stage_name], deficiency, fert, qty, notes)
    )

conn.commit()
conn.close()
print("Seed data inserted successfully!")