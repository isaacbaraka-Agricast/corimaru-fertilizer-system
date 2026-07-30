import sqlite3
from collections import Counter

def get_stages():
    """Return all crop stages in order."""
    conn = sqlite3.connect('corimaru.db')
    cur = conn.execute("SELECT id, stage_name, stage_order FROM crop_stages ORDER BY stage_order")
    stages = cur.fetchall()
    conn.close()
    return stages

def get_criteria_for_stage(stage_name):
    """Return the list of symptom criteria for a given stage."""
    conn = sqlite3.connect('corimaru.db')
    cur = conn.execute("""
        SELECT sc.id, sc.criterion_text, sc.criterion_text_kiny, sc.deficiency_type
        FROM stage_criteria sc
        JOIN crop_stages cs ON sc.stage_id = cs.id
        WHERE cs.stage_name = ?
    """, (stage_name,))
    criteria = cur.fetchall()
    conn.close()
    return criteria

def get_fertilizer_for_deficiency(stage_name, deficiency_type):
    """Look up the base fertilizer recommendation for a stage + deficiency type."""
    conn = sqlite3.connect('corimaru.db')
    cur = conn.execute("""
        SELECT sfm.fertilizer_name, sfm.quantity_kg_per_ha, sfm.application_notes
        FROM stage_fertilizer_map sfm
        JOIN crop_stages cs ON sfm.stage_id = cs.id
        WHERE cs.stage_name = ? AND sfm.deficiency_type = ?
    """, (stage_name, deficiency_type))
    result = cur.fetchone()
    conn.close()
    return result

def get_season_adjustment(season, deficiency_type):
    """Look up the season-based multiplier and note for a deficiency type."""
    conn = sqlite3.connect('corimaru.db')
    cur = conn.execute("""
        SELECT quantity_multiplier, notes FROM season_adjustments
        WHERE season = ? AND deficiency_type = ?
    """, (season, deficiency_type))
    result = cur.fetchone()
    conn.close()
    if result:
        return result
    return (1.0, None)  # default: no adjustment if season not recognized

def diagnose(stage_name, selected_criteria_ids, season=None):
    """
    Given a stage, ticked criterion IDs, and an optional season ("A" or "B"),
    determine the likely deficiency/deficiencies and recommend fertilizer(s),
    with quantities adjusted for season where applicable.
    """
    if not selected_criteria_ids:
        return {
            "status": "normal",
            "message": "No stunting symptoms selected — crop appears to be growing normally for this stage."
        }

    conn = sqlite3.connect('corimaru.db')
    placeholders = ",".join("?" * len(selected_criteria_ids))
    cur = conn.execute(f"""
        SELECT deficiency_type FROM stage_criteria
        WHERE id IN ({placeholders})
    """, selected_criteria_ids)
    deficiencies = [row[0] for row in cur.fetchall()]
    conn.close()

    if not deficiencies:
        return {"status": "error", "message": "Selected criteria not found."}

    counts = Counter(deficiencies)
    top_count = max(counts.values())
    top_deficiencies = [d for d, c in counts.items() if c == top_count]

    recommendations = []
    for deficiency in top_deficiencies:
        result = get_fertilizer_for_deficiency(stage_name, deficiency)
        if result:
            fertilizer, base_quantity, notes = result

            final_quantity = base_quantity
            season_note = None
            if season in ("A", "B"):
                multiplier, season_note = get_season_adjustment(season, deficiency)
                final_quantity = round(base_quantity * multiplier, 1)

            recommendations.append({
                "deficiency_type": deficiency,
                "fertilizer_recommended": fertilizer,
                "quantity_kg_per_ha": final_quantity,
                "application_notes": notes,
                "season_notes": season_note
            })
        else:
            recommendations.append({
                "deficiency_type": deficiency,
                "fertilizer_recommended": None,
                "message": f"No fertilizer mapping found for {deficiency} deficiency at {stage_name} stage."
            })

    return {
        "status": "diagnosed",
        "tied": len(top_deficiencies) > 1,
        "season": season,
        "recommendations": recommendations
    }


# Quick manual test when run directly
if __name__ == "__main__":
    print("=== Test: tillering, Potassium symptoms, Season A ===")
    print(diagnose("tillering", [6, 8], season="A"))

    print("\n=== Test: tillering, Potassium symptoms, Season B ===")
    print(diagnose("tillering", [6, 8], season="B"))

    print("\n=== Test: vegetative, Nitrogen symptoms, Season A ===")
    print(diagnose("vegetative", [1, 2], season="A"))