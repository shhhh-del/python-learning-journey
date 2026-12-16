"""
Module 2 Lesson 25 - API User Analysis JSON Report Writer
2026-12-16 | JR-19 | Entirely offline fictional records

Write all core logic personally below. Wait for review before running.

Input records to create personally:
ID 101 role user; ID 102 role admin; ID 103 role user; ID 104 role viewer.
Use a Python List of Dictionaries, each with id and role fields.

Requirements:
- Import standard-library json. No package installation or HTTP requests.
- Define analyze_user_records with exactly one parameter records.
- Count role user as normal, admin as admin, and all other values as other.
- Initialize counters before iteration; do not modify input records.
- Create and return ONE result Dictionary after processing, with keys:
  total_users, normal_users, admin_users, other_roles.
- Use len of supplied records for total; all counts calculated dynamically.
- Function analyzes and returns only; no writing or success confirmation.
- Main title: API User Analysis JSON Report Writer
- Call function with fictional input records and receive result Dictionary.
- Display Total Users: <count>, Normal Users: <count>, Admin Users: <count>,
  Other Roles: <count>, each on its own line.
- After analysis returns, write dedicated api_user_analysis_report.json
  using w mode and json.dump(returned result, open file, indent=4).
- Output values must be JSON numbers, not numeric strings.
- After file writing completes and file closes, display:
  JSON analysis report saved successfully.
- Do not manually construct JSON text or use file.write to imitate dump.

Six tests after review:
1. Original four records -> total4/normal2/admin1/other1, terminal/file match.
2. Empty records ->0/0/0/0, valid JSON without error.
3. ID201 viewer and ID202 guest ->2/0/0/2.
4. Round trip: read saved output via json.load in a separate verification
   snippet/harness; logical values match result. Explain both directions.
5. Changed input overwrites old report, one valid object, no duplicated JSON;
   explain w mode. Combine with compatible fixture tests where practical.
6. Student-designed input: at least one user, one admin and two other roles.
   Predict exact logical JSON/counts before running unchanged core logic.
Restore original fixture and regenerate its corresponding report afterward.

No dumps/loads, new exception syntax, JSONDecodeError handling, advanced
serialization/schema, CSV, network requests, real private data or unrelated
changes. Fictional role data does not establish access/security conclusions.
Use existing .venv from repo root. Do not start Lesson 26 or JR-20.
"""

# STUDENT CODE AREA
import json
def analyze_user_records(records):
    normal_user_count = 0
    admin_user_count = 0
    other_role_count = 0
    for record in records:
        role = record['role']
        if role == 'user':
            normal_user_count += 1
        elif role == 'admin':
            admin_user_count += 1
        else:
            other_role_count += 1
    result = {
        'total_users': len(records),
        'normal_users': normal_user_count,
        'admin_users': admin_user_count,
        'other_roles': other_role_count
    }
    return result
print("API User Analysis JSON Report Writer")
records = [
    {"id": 101, "role": "user"},
    {"id": 102, "role": "admin"},
    {"id": 103, "role": "user"},
    {"id": 104, "role": "viewer"}
]
result = analyze_user_records(records)
with open('api_user_analysis_report.json', 'w') as file:
    print(f"Total Users: {result['total_users']}")
    print(f"Normal Users: {result['normal_users']}")
    print(f"Admin Users: {result['admin_users']}")
    print(f"Other Roles: {result['other_roles']}")
    json.dump(result, file, indent=4)
print("JSON analysis report saved successfully.")