"""
Friday Review #13 - Offline API Response Analysis & Reporting Tool
2026-12-18 | JR-19 | Independent Integration Assessment

Implement your own design personally below. Only previously learned concepts.
Input: root friday_review_13_response.json, fictional status_code and users.
Successful fixtures contain expected fields and a user List of Dictionaries.
Each user has id and role. No comprehensive validation required.

Required behavior:
- Read and parse input JSON; record simulated HTTP status_code.
- Count total users using len of actual user List; user -> normal,
  admin -> admin, any other role -> other.
- Display title Offline API Response Analysis & Reporting Tool,
  Data Source: OFFLINE SIMULATION, HTTP Status Code: <status>,
  Total Users: <count>, Normal Users: <count>, Admin Users: <count>,
  Other Roles: <count>, each on its own line.
- Dedicated output: friday_review_13_analysis_report.json.
- Save one calculated Dictionary with status_code, total_users,
  normal_users, admin_users, other_roles; integer values, indent=4.
- Handle FileNotFoundError with JSON file not found.
- Handle json.JSONDecodeError with Invalid JSON format.
- Input failure: no analysis, statistics, output creation/overwrite,
  invented replacement records or success message; preserve old report.
- Only after successful writing display JSON analysis report saved successfully.
- No network or security tests. Fictional status/roles do not prove actual
  API behavior, permissions or security.

Tests after source review:
1. Mixed original roles -> status200, total4/normal2/admin1/other1.
2. Empty users List -> all zero counts.
3. Other-role users -> count in other only.
4. Missing input -> controlled failure.
5. Invalid JSON -> controlled failure, no traceback.
6. Valid report unchanged after failed input.
7. Student-designed additional test: predict before running.
Verify terminal AND actual saved JSON; keep core logic unchanged across tests.
Restore original safe fixture and matching report afterward.

Use existing .venv Python from repository root. Review before running.
No new syntax, Dictionary get/items, broad catch, schema validation,
unrelated changes, Lesson 27 or JR-20. Do not replace previous fixtures.
"""

# STUDENT IMPLEMENTATION AREA
import json
def load_api_response(filename):
    with open(filename, 'r') as file:
        data = json.load(file)
    return data
def analyze_api_response(responses):
    normal_user_count = 0
    admin_user_count = 0
    other_role_count = 0
    for response in responses:
        role = response['role']
        if role == 'user':
            normal_user_count += 1
        elif role == 'admin':
            admin_user_count +=1
        else:
            other_role_count += 1
    result = {
        'total_users': len(responses),
        'normal_users': normal_user_count,
        'admin_users': admin_user_count,
        'other_roles': other_role_count
    }
    return result
print("Offline API Response Analysis & Reporting Tool")
try:
    records = load_api_response('friday_review_13_response.json')
    success = True
except FileNotFoundError:
    print("JSON file not found.")
    success = False
except json.JSONDecodeError:
    print("Invalid JSON format.")
    success = False
if success:
        analysis_result = analyze_api_response(records['users'])
        analysis_result['status_code'] = records['status_code']
        print(f"Data Source: OFFLINE SIMULATION")
        print(f"HTTP Status Code: {analysis_result['status_code']}")
        print(f"Total Users: {analysis_result['total_users']}")
        print(f"Normal Users: {analysis_result['normal_users']}")
        print(f"Admin Users: {analysis_result['admin_users']}")
        print(f"Other Roles: {analysis_result['other_roles']}")
        with open('friday_review_13_analysis_report.json', 'w') as outfile:
            json.dump(analysis_result, outfile, indent=4)
        print("JSON analysis report saved successfully.")