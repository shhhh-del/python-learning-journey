"""
Module 2 Lesson 26 - Safe JSON User Records Analyzer
2026-12-17 | JR-19 | Offline fictional data only

Write all core logic personally below. Review before running.

Requirements:
- import json; title: Safe JSON User Records Analyzer
- load_user_records(filename): exactly one parameter; open in r mode,
  json.load(file), return Python data. No analysis, counters or report.
- analyze_user_records(records): exactly one parameter; count user/admin/
  other, use len for total, return ONE Dictionary with keys total_users,
  normal_users, admin_users, other_roles. No file reading/writing or
  input modification. Initialize counters before iteration.
- Main calls loader with lesson_26_api_users.json inside focused try.
- except FileNotFoundError: display JSON file not found.
- except json.JSONDecodeError: display Invalid JSON format.
- Use known Boolean state to permit analysis only after successful load.
- Failure: no analysis, invented records, statistics, output creation/
  overwrite, or success message. Do not automatically replace input.
- After load/parse success, call analysis and receive result Dictionary.
- Display Total Users: <count>, Normal Users: <count>, Admin Users: <count>,
  Other Roles: <count>, each on its own line.
- Only after analysis succeeds, open lesson_26_user_analysis_report.json
  in w mode and json.dump(result, file, indent=4).
- Only after successful writing/close display:
  JSON analysis report saved successfully.

Original input yields 4/2/1/1; expected values are not test evidence.
All successful fixtures are Lists of Dictionaries containing id/role.
Valid syntax alone does not guarantee that structure; no schema/type
validation is required. Empty file invalid; [] valid with zero counts.

Seven tests after review:
1. Original valid input, correct terminal and saved JSON.
2. Temporarily renamed input: missing message, old report unchanged.
3. Trailing comma invalid JSON: controlled format message, no traceback,
   processing or overwrite.
4. Completely empty file: controlled format error; explain versus [].
5. []: successful analysis and valid 0/0/0/0 report.
6. Invalid input preserves existing report; with safe backup/removal of
   output, invalid input creates no new output. Restore safe copy.
7. Student-chosen invalid missing comma/unmatched bracket or valid mixed
   roles. Predict parse/exception/analysis/statistics/file/success first.
Restore original input and regenerate corresponding report at end.

No bare/broad catch, finally, raise, isinstance, schema validation,
loads/dumps, HTTP JSON handling, network, extra dependencies or unrelated
edits. Do not modify earlier lessons. No Lesson 27 or JR-20.
"""

# STUDENT CODE AREA
import json 
print("Safe JSON User Records Analyzer")
def load_user_records(filename):
    with open(filename, 'r') as file:
        data = json.load(file)
    return data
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
try:
    records = load_user_records('lesson_26_api_users.json')
    success = True
except FileNotFoundError:
    print("JSON file not found.")
    success = False
except json.JSONDecodeError:
    print("Invalid JSON format.")
    success = False
if success:
    result = analyze_user_records(records)
    print(f"Total Users: {result['total_users']}")
    print(f"Normal Users: {result['normal_users']}")
    print(f"Admin Users: {result['admin_users']}")
    print(f"Other Roles: {result['other_roles']}")
    with open('lesson_26_user_analysis_report.json', 'w') as file:
        json.dump(result, file, indent=4)
    print("JSON analysis report saved successfully.")