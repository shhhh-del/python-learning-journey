"""
Module 2 Lesson 28 - Data Type Validation with isinstance()
2026-12-22 | JR-19 | Offline JSON Structure Validator

Write all core logic personally below using your refined design.
Input: root lesson_28_records.json (fictional data only).
Output: root lesson_28_validation_report.json.

Requirements:
- Import json. Display Offline JSON Structure Validator.
- Loading function receives filename, reads with r/json.load and returns data.
- Main handles FileNotFoundError and json.JSONDecodeError at loading call:
  JSON file not found. / Invalid JSON format.
- Use known Boolean control state to skip validation after loading failure.
- Validation function receives data, verifies outer list and EVERY element
  is dict using isinstance. Use direct iteration, no enumerate required.
- Outer mismatch: print Validation failed: top-level data must be a List.
- Non-dict element: print Validation failed: every record must be a Dictionary.
- Return False on validation failure; True only after all checks complete.
- Empty list is valid. No field, role, ID or schema validation required.
- Counting function receives validated List, returns one Dictionary with
  total_records calculated using len of the actual List.
- Saving function receives report and filename, uses w/json.dump/indent=4.
- Count and save ONLY after loading and all type validation succeed.
- Display Total Records: <count> on valid input, then save and display
  JSON validation report saved successfully. only after completed writing.
- On loading/validation failure: no count report, no success message,
  no output creation/overwrite; preserve existing valid report.

Tests after review: three Dictionaries ->3, [] ->0, top-level Dictionary
rejected, top-level String rejected, mixed dict/non-dict List rejected,
existing report preserved on validation failure; student-designed test
with prediction before execution. Verify terminal AND saved JSON.
Restore original safe fixture and regenerate corresponding report at end.

Only new concept isinstance. No enumerate, tuples/multiple return values,
classes, schema libraries, type annotations, advanced validation, broad
exceptions, network or unrelated modifications. Known return/Boolean/loop
and file/json operations allowed. Review before running via .venv from root.
Do not start Lesson29 or JR-20.
"""

# STUDENT IMPLEMENTATION AREA
import json

print("Offline JSON Structure Validator")
def load_json_data(filename):
    with open(filename, 'r') as file:
        data = json.load(file)
    return data
try:
    json_data = load_json_data('lesson_28_records.json')
    valid_load = True
except FileNotFoundError:
    print("JSON file not found.")
    valid_load = False
except json.JSONDecodeError:
    print("Invalid JSON format.")
    valid_load = False
if valid_load:
    def validate_json_structure(data):
        if not isinstance(data, list):
            print("Validation failed: top-level data must be a List.")
            return False
        for record in data:
            if not isinstance(record, dict):
                print("Validation failed: every record must be a Dictionary.")
                return False
        return True
    is_valid_structure = validate_json_structure(json_data)
    if is_valid_structure:
        def count_records(records):
            return {'total_records': len(records)}
        record_count = count_records(json_data)
        print(f"Total Records: {record_count['total_records']}")
        def save_validation_report(report, filename):
            with open(filename, 'w') as file:
                json.dump(report, file, indent=4)
        save_validation_report(record_count, 'lesson_28_validation_report.json')
        print("JSON validation report saved successfully.")