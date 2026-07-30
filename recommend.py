def get_recommendation(growth_stage):
    if growth_stage == "vegetative":
        fertilizer = "Urea (Nitrogen)"
        quantity_kg_per_ha = 50
    elif growth_stage == "tillering":
        fertilizer = "NPK 17-17-17"
        quantity_kg_per_ha = 40
    elif growth_stage == "flowering":
        fertilizer = "Potassium Chloride (K)"
        quantity_kg_per_ha = 30
    else:
        fertilizer = "Unknown stage - no recommendation available"
        quantity_kg_per_ha = 0

    return fertilizer, quantity_kg_per_ha


print("=== CORIMARU Fertilizer Recommendation (Simple Version) ===")
stage = input("Enter the rice growth stage (vegetative/tillering/flowering): ")

fertilizer, quantity = get_recommendation(stage)

print("\nRecommended fertilizer:", fertilizer)
print("Recommended quantity:", quantity, "kg per hectare")