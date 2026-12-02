"""
Module 2 Lesson 21 - Basic HTTP Response Header Reader
2026-12-02 | JR-19

Write all core logic personally in the area below.

Function:
- Define get_response_headers with exactly one parameter, url.
- Send one GET using timeout=10, receive the Response Object, and
  return its headers mapping to the caller.
- This function does not print reports, check membership, manage
  counters, write files, or classify vulnerabilities.

Main program:
- Title: Basic HTTP Response Header Reader
- Store https://example.com in a URL variable, call the function,
  and receive its returned Header mapping.
- Display Target URL: <url>.
- Create a List with exactly Content-Type, Content-Length, Server.
- Initialize present_count and missing_count before processing.
- Directly iterate the selected names and check membership first.
- Present: display Header: <name>, Status: PRESENT, Value: <actual value>;
  increase present_count. Never hard-code real Header values.
- Absent: display Header: <name>, Status: NOT DETECTED;
  increase missing_count. Do not index an absent Header.
- After the loop, display Checked Headers: <List length>,
  Present Headers: <count>, Headers Not Detected: <count>.
- Use len() for the checked count. Present + missing must equal checked.

Use the existing .venv interpreter; wait for review before running.
One ordinary GET per normal execution, approved URL only. Do not disable
TLS verification. No credentials, scanning, JSON, body processing,
Dictionary get/items, new exception handling, or additional imports.
Header presence/absence alone establishes no security conclusion.

Tests after review:
1. Existing environment/import verification.
2. Actual response Headers; record only actual values and counts.
3. Offline ordinary Dictionary with all three selected names present.
4. Offline Dictionary containing only Content-Type: application/json.
5. Offline empty Dictionary; no KeyError.
6. Student-designed Dictionary with selected, missing and unrelated
   names; predict before running. Keep fixture capitalization identical.
Reuse processing logic, send no requests in offline tests, and restore
the actual response execution path afterward. Fixtures are fictional
processing tests, not evidence about server behavior.
Do not start Lesson 22 or JR-20.
"""

# STUDENT CODE 
import requests
def get_response_headers(url):
    response = requests.get(url, timeout=10)
    return response.headers
print("Basic HTTP Response Header Reader")
url = "https://example.com"
print(f"Target URL: {url}")
selected_headers = ["Content-Type", "Content-Length", "Server"]
present_count = 0
missing_count = 0
headers = get_response_headers(url)
for name in selected_headers:
    if name in headers:
        print(f"Header: {name}\nStatus: PRESENT\nValue: {headers[name]}")
        present_count += 1
    else:
        print(f"Header: {name}\nStatus: NOT DETECTED")
        missing_count += 1
print(f"Checked Headers: {len(selected_headers)}\nPresent Headers: {present_count}\nHeaders Not Detected: {missing_count}")
