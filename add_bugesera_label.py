with open("app.py", "r", encoding="utf-8") as f:
    content = f.read()

replacements = [
    (
        '<p class="mb-2"><a href="/diagnose" class="btn btn-outline-warning btn-sm">My crop looks stunted &mdash; diagnose symptoms</a></p>',
        '<p class="mb-2"><a href="/diagnose" class="btn btn-outline-warning btn-sm">My crop looks stunted (CORIMARU/Bugesera) &mdash; diagnose symptoms</a></p>'
    ),
    (
        '<h5 class="mb-3">Diagnose a Stunted Crop</h5>\n            <p class="text-muted small">\n                If your rice isn\'t growing as expected for its stage, select the stage below\n                and we\'ll ask what symptoms you\'re seeing to suggest a fertilizer.\n            </p>',
        '<h5 class="mb-3">Diagnose a Stunted Crop &mdash; CORIMARU / Bugesera District</h5>\n            <p class="text-muted small">\n                This tool is calibrated specifically for CORIMARU\'s rice fields in Bugesera District.\n                If your rice isn\'t growing as expected for its stage, select the stage below\n                and we\'ll ask what symptoms you\'re seeing to suggest a fertilizer.\n            </p>'
    ),
    (
        '<h5 class="mb-3">Diagnosis for {{ farmer_name }} &mdash; {{ stage | capitalize }} Stage &mdash; Season {{ season }}</h5>',
        '<h5 class="mb-3">Diagnosis for {{ farmer_name }} (CORIMARU, Bugesera) &mdash; {{ stage | capitalize }} Stage &mdash; Season {{ season }}</h5>'
    ),
]

count_applied = 0
for old, new in replacements:
    if old in content:
        content = content.replace(old, new)
        count_applied += 1
    else:
        print("WARNING: pattern not found, skipped:")
        print(repr(old[:80]))

with open("app.py", "w", encoding="utf-8") as f:
    f.write(content)

print(f"Done. {count_applied} of {len(replacements)} replacements applied.")