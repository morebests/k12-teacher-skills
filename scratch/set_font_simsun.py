import json

json_path = '/Users/libo/Mathematics/k12-teaching/output_linear_functions/lesson.json'

with open(json_path, 'r', encoding='utf-8') as f:
    lesson_data = json.load(f)

# Add theme with font_family = "SimSun" (宋体) to all documents
for doc in lesson_data["documents"]:
    if "theme" not in doc:
        doc["theme"] = {}
    doc["theme"]["font_family"] = "SimSun"
    doc["theme"]["cjk_font_family"] = "SimSun"

with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(lesson_data, f, ensure_ascii=False, indent=2)

print("Successfully set font_family to SimSun in lesson.json")
