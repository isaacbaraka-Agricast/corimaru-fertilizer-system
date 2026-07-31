with open("app.py", "r", encoding="utf-8") as f:
    content = f.read()

replacements = []

# 1. Add season_map after water_level_map
replacements.append((
    'water_level_map = {"low": 0, "medium": 1, "high": 2}\n',
    'water_level_map = {"low": 0, "medium": 1, "high": 2}\nseason_map = {"A": 0, "B": 1}\n'
))

# 2. Add "Season" to feature_labels
replacements.append((
    '"water_level_code": "Water Level",\n}',
    '"water_level_code": "Water Level",\n    "season_code": "Season",\n}'
))

# 3. Update get_feature_importance columns list to 5 features
replacements.append((
    'columns = ["growth_stage_code", "rainfall_mm", "soil_ph", "water_level_code"]',
    'columns = ["growth_stage_code", "rainfall_mm", "soil_ph", "water_level_code", "season_code"]'
))

# 4. Add Season dropdown to the main recommendation modal (after Water level dropdown)
replacements.append((
    '''<div class="mb-3">
                            <label class="form-label">Water level in the field</label>
                            <select name="water_level" class="form-select" required>
                                <option value="low">Low</option>
                                <option value="medium">Medium</option>
                                <option value="high">High</option>
                            </select>
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button type="submit" class="btn btn-success w-100">Get Recommendation</button>''',
    '''<div class="mb-3">
                            <label class="form-label">Water level in the field</label>
                            <select name="water_level" class="form-select" required>
                                <option value="low">Low</option>
                                <option value="medium">Medium</option>
                                <option value="high">High</option>
                            </select>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Season</label>
                            <select name="season" class="form-select" required>
                                <option value="A">Season A (Sept&ndash;Feb)</option>
                                <option value="B">Season B (Feb&ndash;June)</option>
                            </select>
                        </div>
                    </div>
                    <div class="modal-footer">
                        <button type="submit" class="btn btn-success w-100">Get Recommendation</button>'''
))

# 5. Show Season in the result page snapshot card (add a 5th column, adjust existing to col-2 sized via row wrap)
replacements.append((
    '''<p><strong>Growth stage:</strong> {{ growth_stage }}</p>
            <p><strong>Water level:</strong> {{ water_level | capitalize }}</p>''',
    '''<p><strong>Growth stage:</strong> {{ growth_stage }}</p>
            <p><strong>Water level:</strong> {{ water_level | capitalize }}</p>
            <p><strong>Season:</strong> Season {{ season }}</p>'''
))

# 6. Update recommend() route: read season from form
replacements.append((
    '    water_level = request.form["water_level"]\n    clicked_lat',
    '    water_level = request.form["water_level"]\n    season = request.form["season"]\n    clicked_lat'
))

# 7. Encode season and add to input_data
replacements.append((
    '''    stage_code = stage_map[growth_stage]
    water_level_code = water_level_map[water_level]

    input_data = pd.DataFrame(
        [[stage_code, rainfall, soil_ph, water_level_code]],
        columns=["growth_stage_code", "rainfall_mm", "soil_ph", "water_level_code"]
    )''',
    '''    stage_code = stage_map[growth_stage]
    water_level_code = water_level_map[water_level]
    season_code = season_map[season]

    input_data = pd.DataFrame(
        [[stage_code, rainfall, soil_ph, water_level_code, season_code]],
        columns=["growth_stage_code", "rainfall_mm", "soil_ph", "water_level_code", "season_code"]
    )'''
))

# 8. Save season into the database record
replacements.append((
    '''    cursor.execute("""
        INSERT INTO recommendations (farmer_name, growth_stage, rainfall_mm, soil_ph, fertilizer_recommended, water_level)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (farmer_name, growth_stage, rainfall, soil_ph, fertilizer, water_level))''',
    '''    cursor.execute("""
        INSERT INTO recommendations (farmer_name, growth_stage, rainfall_mm, soil_ph, fertilizer_recommended, water_level, season)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (farmer_name, growth_stage, rainfall, soil_ph, fertilizer, water_level, season))'''
))

# 9. Pass season to the RESULT_PAGE template render call
replacements.append((
    '        water_level=water_level, location_label=location_label,',
    '        water_level=water_level, season=season, location_label=location_label,'
))

count_applied = 0
for old, new in replacements:
    if old in content:
        content = content.replace(old, new)
        count_applied += 1
    else:
        print("WARNING: pattern not found, skipped:")
        print(repr(old[:100]))

with open("app.py", "w", encoding="utf-8") as f:
    f.write(content)

print(f"Done. {count_applied} of {len(replacements)} replacements applied.")