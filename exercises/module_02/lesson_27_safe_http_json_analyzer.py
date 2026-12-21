"""
Module 2 Lesson 27 - HTTP JSON Parsing Exception Handling
2026-12-21 | JR-19 | Entirely offline simulated responses

Write all core logic personally below using your own function names.
Runner supplies simulated_response, a real requests.Response object.
Run only via companion lesson_27_offline_runner.py after source review.

Requirements:
- Import requests and json as needed; no network requests.
- Title: Safe HTTP JSON User Records Analyzer
- Display Data Source: OFFLINE SIMULATION and HTTP Status Code: <status>.
- Parsing function receives response and returns response.json() result.
- Analysis function receives user List, counts user/admin/other and returns
  ONE Dictionary with total_users, normal_users, admin_users, other_roles.
  Use len actual user List; never hard-code counts or modify input.
- Your chosen saving function receives report Dictionary and filename,
  writes with w mode and json.dump(data,file,indent=4).
- Main handles requests.exceptions.JSONDecodeError around parsing call,
  displaying Invalid response JSON format.
- Use known Boolean state; only successful parsing allows analysis/save.
- Valid fixtures have outer Dictionary containing users List with id/role.
- Only after analysis returns, build final report with simulated status_code
  plus all four statistics. Write lesson_27_http_json_report.json.
- Display HTTP Status Code and four count labels; each on its own line.
- Only after successful saving display JSON response report saved successfully.
- On parsing failure: no analysis/statistics, output creation/overwrite,
  fabricated records or success message. Existing valid report preserved.

Tests: valid mixed roles, empty user List, invalid JSON syntax, HTML body,
empty body, report preservation on parse failure, plus student-designed
scenario with prediction before run. Original simulated status200 contains
IDs701 user/702 admin/703 viewer, expected3/1/1/1 (not actual evidence yet).
No full schema validation/new concepts, broad catches, requests, retries,
credentials, unrelated edits, Lesson28 or JR-20.
All fixture construction/runner syntax is infrastructure, not student work.
"""

# STUDENT IMPLEMENTATION AREA
import requests
import json
print("Safe HTTP JSON User Records Analyzer")
print("Data Source: OFFLINE SIMULATION")
def http_json_parser(response):
    return response.json()
def analyze_user_records(records):
    normal_user_count = 0
    admin_user_count = 0
    other_roles_count = 0
    total_users_count = len(records)
    
    for user in records:
        role = user['role']
        if role == 'user':
            normal_user_count += 1
        elif role == 'admin':
            admin_user_count += 1
        else:
            other_roles_count += 1
            
    return {
        'total_users': total_users_count,
        'normal_users': normal_user_count,
        'admin_users': admin_user_count,
        'other_roles': other_roles_count
    }
def save_report(report,filename):
    with open(filename, 'w') as file:
        json.dump(report, file, indent=4)
success = False
try:
    response = simulated_response
    data = http_json_parser(response)
    success = True
except requests.exceptions.JSONDecodeError:
    print("Invalid response JSON format.")
    success = False
if success:
    user_records = data['users']
    analysis_result = analyze_user_records(user_records)
    analysis_result["status_code"] = response.status_code
    
    save_report(analysis_result, 'lesson_27_http_json_report.json')
    print(f"HTTP Status Code: {response.status_code}")
    print(f"Total Users: {analysis_result['total_users']}")
    print(f"Normal Users: {analysis_result['normal_users']}")
    print(f"Admin Users: {analysis_result['admin_users']}")
    print(f"Other Roles: {analysis_result['other_roles']}")
    print("JSON response report saved successfully.")