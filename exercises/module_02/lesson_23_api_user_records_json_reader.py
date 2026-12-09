"""
Module 2 Lesson 23 - API User Records JSON Reader
2026-12-09 | JR-19 | Offline fictional records only

Write core logic personally below.

Requirements:
- Import standard-library json; no installation or network requests.
- Define load_user_records with exactly one parameter filename.
  Open specified file in r mode, parse using json.load(file), receive
  Python data and return it. No role counters or summary in function.
- Display: API User Records JSON Reader
- At caller, call function with api_users.json; catch FileNotFoundError
  around loading and display: JSON file not found.
- On missing file: no invented records, summary or success message.
- Use known Boolean state to permit processing only after successful load.
- Initialize normal_user_count, admin_user_count, other_role_count.
- Directly iterate loaded records; each contains id and role.
  Display User ID: <id> and Role: <role>.
- Count role user as normal, admin as admin, every other value as other.
- After loop display Total Users: <len of actual records>,
  Normal Users: <count>, Admin Users: <count>, Other Roles: <count>.
- Counts must sum to total; no hard-coded counts.
- Finally display JSON records loaded successfully. only after loading
  and processing succeeded. Empty array is successful loading.

Tests after review:
1. Import and json.load produce List of Dictionaries.
2. Original fixture: total 3, normal 2, admin 1, other 0.
3. Two normal users, IDs 201 and 202: 2/2/0/0.
4. Empty array: 0/0/0/0, success, no error.
5. One viewer, ID 301: 1/0/0/1.
6. Missing file: predict first, controlled message, no processing/success.
7. Student fixture with normal/admin/other: predict IDs, roles and counts
   before running; reuse logic. Restore valid safe fixture afterward.

Use existing .venv interpreter from repo root; wait for review before run.
No loads/dump/dumps/response.json, JSONDecodeError handling, writing JSON,
schema validation, broad catch, requests, new concepts or unrelated edits.
Fictional role admin is data, not proof of actual administrative access.
Do not start Lesson 24 or JR-20.
"""

# STUDENT CODE AREA
import json
def load_user_records(filename):
    with open(filename, 'r') as file:
        data = json.load(file)
    return data
print("API User Records JSON Reader")
try:
    records = load_user_records('api_users.json')
    success = True
except FileNotFoundError:
    print("JSON file not found.")
    success = False
normal_user_count = 0
admin_user_count = 0
other_role_count = 0
if success:
    for record in records:
        user_id = record["id"]
        role = record["role"]
        print(f"User ID: {user_id}\nRole: {role}")
        if role == 'user':
            normal_user_count += 1
        elif role == 'admin':
            admin_user_count += 1
        else:
            other_role_count += 1
    total_users = len(records)
    print(f"Total Users: {total_users}\nNormal Users: {normal_user_count}\nAdmin Users: {admin_user_count}\nOther Roles: {other_role_count}")
    print("JSON records loaded successfully.")