"""
Module 2 Lesson 24 - HTTP JSON Response Processing
2026-12-14 | JR-19 | Offline simulated HTTP responses only

Write all learning logic personally below.
The companion runner supplies simulated_response, a real requests.Response
object with fictional JSON content. Infrastructure is not required student
syntax. Do not run this file directly; wait for review and runner instructions.

Requirements:
- Define parse_response_json(response) with exactly one parameter.
- Parse using response.json(), receive Python data and return it.
- Function does not classify roles, count, print summaries or send requests.
- Display HTTP JSON Response Processor and Data Source: OFFLINE SIMULATION.
- Display HTTP Status Code: <simulated_response.status_code>.
- Call your function with simulated_response and receive records.
- Only after parsing returns, initialize counters and iterate records.
- Each fixture record has id and role. Display User ID: <id>, Role: <role>.
- Count user/admin/other separately; preserve actual role in display.
- Display Total Users: <len(records)>, Normal Users: <count>,
  Admin Users: <count>, Other Roles: <count>, each on its own line.
- Finally display JSON response processed successfully.
- Use known List/Dictionary/loop/if/return/f-string concepts.
- Parsing failure must not produce record totals or false success.
  No new exception handling syntax is required today.

Offline tests after review: original records (3/2/1/0), empty array,
other role, simulated 404 with valid JSON, invalid JSON stops before summary,
and student-designed valid fixture with predictions before execution.
All observations are simulated, not live API evidence. JSON parsing does
not establish status success, authorization or security.
No requests, credentials, arbitrary targets, JSON writing, new APIs,
schema validation, Lesson 25 or JR-20. Existing projects remain unchanged.
"""

# STUDENT CODE AREA
def parse_response_json(response):
    data = response.json()
    return data
print("HTTP JSON Response Processor\nData Source: OFFLINE SIMULATION")
print(f"HTTP Status Code: {simulated_response.status_code}")
records = parse_response_json(simulated_response)
normal_user_count = 0
admin_user_count = 0
other_role_count = 0
for record in records:
    user_id = record['id']
    role = record['role']
    print(f"User ID: {user_id}\nRole: {role}")
    if role == 'user':
        normal_user_count += 1
    elif role == 'admin':
        admin_user_count += 1
    else:
        other_role_count += 1
print(f"Total Users: {len(records)}")
print(f"Normal Users: {normal_user_count}")
print(f"Admin Users: {admin_user_count}")
print(f"Other Roles: {other_role_count}")
print("JSON response processed successfully.")