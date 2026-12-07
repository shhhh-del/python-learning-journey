"""
Module 2 Lesson 22 - Safe HTTP Response Checker
2026-12-07 | JR-19 | Network Exception Handling

Write all core logic personally below.

Requirements:
- Import requests. Display: Safe HTTP Response Checker
- Store fixed https://example.com in a variable; display Target URL: <url>.
- Define get_http_response with exactly one parameter url. Send one GET
  with timeout=10, receive and return the whole Response Object.
  Function does not process Headers, print reports, or write files.
- At the caller, scope try to the function call and success-state update.
- Handle requests.exceptions.Timeout with: Request timed out.
- Handle requests.exceptions.ConnectionError with: Connection failed.
- Use Boolean success state; set true only after the request returns.
- Only after receiving a Response Object display:
  HTTP Status Code: <actual code>
- Check Content-Type membership before indexed reading. If present:
  Content-Type: <actual value>
  Otherwise: Content-Type: NOT DETECTED
- After successful Response processing display:
  HTTP response received successfully.
- Failure paths do not process Response/Headers, invent status codes,
  or display success. A received 404/500 is still an HTTP response.

Use existing .venv interpreter. Wait for review before execution.
No broad catches, RequestException catch, finally, raise in student code,
retries, raise_for_status, body/JSON processing, credentials, arbitrary
targets, TLS disabling, scanning or report files.

Tests after review:
1. Existing environment/import verification.
2. One actual approved GET and actual observed output.
3. Controlled offline Timeout simulation.
4. Controlled offline ConnectionError simulation.
5. Simulated Response status 404, normal processing.
6. Student-designed offline scenario; predict before execution.
Codex may supply isolated test infrastructure, not required student syntax.
Keep simulated evidence separate from real observations.
Do not start Lesson 23, JSON processing, or JR-20.
"""

# STUDENT CODE AREA
import requests
print("Safe HTTP Response Checker")
url = "https://example.com"
print(f"Target URL: {url}")

def get_http_response(url):
    response = requests.get(url, timeout=10)
    return response
success = False
try:
    response = get_http_response(url)
    success = True
except requests.exceptions.Timeout:
    print("Request timed out.")
    success = False
except requests.exceptions.ConnectionError:
    print("Connection failed.")
    success = False
if success:
    print(f"HTTP Status Code: {response.status_code}")
    if "Content-Type" in response.headers:
        print(f"Content-Type: {response.headers['Content-Type']}")
    else:
        print("Content-Type: NOT DETECTED")

if success:
    print("HTTP response received successfully.")