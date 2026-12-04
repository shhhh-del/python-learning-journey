"""
Friday Review #12 - HTTP Response Metadata Report Generator
2026-12-04 | JR-19 | 30-minute provided budget

Write core logic personally below. Review only; no new major concepts.

Function: get_http_response(url), exactly one parameter.
Send one GET with timeout=10, receive and return the Response Object.
Do not read configuration, validate targets, process Headers, count,
print reports or write files inside this function.

Main program requirements:
- Import datetime and requests only.
- Display HTTP Response Metadata Report Generator.
- Reuse root target_url.txt, read with r mode and file.read(), strip
  surrounding whitespace only. Scope try/except FileNotFoundError to
  configuration reading. Known Boolean state/if may control later work.
- Missing file: Target configuration file not found.
- Accept only exact https://example.com after stripping.
- Empty/different value: Invalid or unauthorized demonstration URL.
- Missing/invalid input: no GET, response processing, report overwrite,
  or saved confirmation. Do not create replacement configuration.
- After successful read/validation only, call the function once, receive
  the Response Object, obtain status_code and headers from that same object.
- Selected Header List: Content-Type, Content-Length, Server.
- Initialize present_count and missing_count before direct iteration.
- Check membership before indexed reading. Present: record Header: <name>,
  Status: PRESENT, Value: <actual value>, increment present_count.
  Absent: record Header: <name>, Status: NOT DETECTED, increment missing_count.
- Checked count uses len(selected List); present + missing equals checked.
- Obtain dynamic date using datetime.date.today().
- Write root http_response_metadata_report.txt in w mode, logical lines:
  HTTP Response Metadata Report
  Report Date: <actual date>
  Target URL: <approved URL>
  HTTP Status Code: <actual status>
  Header: <name>
  Status: <PRESENT or NOT DETECTED>
  Value: <actual value; only if present>
  (Repeat Header section for all three selected names.)
  Checked Headers: <List length>
  Present Headers: <count>
  Headers Not Detected: <count>
  Header presence or absence alone does not establish website security.
- Use correct newlines. After successful writing only, display:
  HTTP response metadata report saved.
- Non-200 status still means a response was received; do not fabricate
  success data on network failure. No new exception syntax or retry loop.

Review before execution; use existing .venv interpreter from repo root.
No TLS disabling, arbitrary targets, secrets, scanning, body processing,
JSON/CSV, tuples/sets, Dictionary get/items or additional imports.
Keep previous lessons and reports unchanged.

Seven manual tests after review:
1. Existing environment/import verification.
2. Actual one-request response, status, Headers, dynamic date, report.
3. Missing configuration: predict first, preserve old report; restore.
4. Empty/invalid configuration: reject, preserve report; restore.
5. Offline all selected Headers present, 3/3/0.
6. Offline empty Headers, 3/0/3, no KeyError.
7. Student fixture with selected, missing and unrelated names; predict
   names, values and all counts before execution.
Offline tests send NO requests and must not overwrite the real report
with unlabeled fictional data. Restore normal execution afterward.
Do not start Lesson 22 or JR-20.
"""

# STUDENT CODE AREA
import requests
import datetime
print("HTTP Response Metadata Report Generator")

def get_http_response(url):
    response = requests.get(url, timeout=10)
    return response
file_load = False
try:
    with open("target_url.txt", "r") as file:
        url = file.read().strip()
        file_load = True
except FileNotFoundError:
    print("Target configuration file not found.")
if file_load:
    if url == "https://example.com":
        response = get_http_response(url)
        status_code = response.status_code
        headers = response.headers
        selected_headers = ["Content-Type", "Content-Length", "Server"]
        present_count = 0
        missing_count = 0
        for name in selected_headers:
            if name in headers:
                print(f"Header: {name}\nStatus: PRESENT\nValue: {headers[name]}")
                present_count += 1
            else:
                print(f"Header: {name}\nStatus: NOT DETECTED")
                missing_count += 1
        print(f"Checked Headers: {len(selected_headers)}")
        report_date = datetime.date.today()
        with open("http_response_metadata_report.txt", "w") as report_file:
            report_file.write("HTTP Response Metadata Report\n")
            report_file.write(f"Report Date: {report_date}\n")
            report_file.write(f"Target URL: {url}\n")
            report_file.write(f"HTTP Status Code: {status_code}\n")
            for name in selected_headers:
                if name in headers:
                    report_file.write(f"Header: {name}\nStatus: PRESENT\nValue: {headers[name]}\n")
                else:
                    report_file.write(f"Header: {name}\nStatus: NOT DETECTED\n")
            report_file.write(f"Checked Headers: {len(selected_headers)}\n")
            report_file.write(f"Present Headers: {present_count}\n")
            report_file.write(f"Headers Not Detected: {missing_count}\n")
            report_file.write("Header presence or absence alone does not establish website security.\n")
        print("HTTP response metadata report saved.")
    else:
        print("Invalid or unauthorized demonstration URL.") 