"""Codex test infrastructure: supplies offline Response; no HTTP requests.
Not required student syntax. Run from repository root after code review.
"""
from pathlib import Path
import runpy
import sys
from unittest.mock import patch
import requests

response = requests.Response()
response.status_code = 200
response.headers['Content-Type'] = 'application/json'
response.encoding = 'utf-8'
response._content = b'[{"id":101,"role":"user"},{"id":102,"role":"admin"},{"id":103,"role":"user"}]'
scenario = sys.argv[1] if len(sys.argv) > 1 else 'original'
fixtures = {
    'student': b'[{"id":101,"role":"user"},{"id":102,"role":"admin"},{"id":103,"role":"moderator"},{"id":104,"role":"guest"}]',
    'empty': b'[]',
    'other': b'[{"id":301,"role":"viewer"}]',
    'invalid': b'not valid JSON',
}
if scenario in fixtures:
    response._content = fixtures[scenario]
elif scenario == '404':
    response.status_code = 404
elif scenario != 'original':
    raise ValueError('Unknown offline scenario')
exercise = Path(__file__).with_name('lesson_24_http_json_response_processing.py')
with patch('requests.sessions.Session.request', side_effect=AssertionError('Network forbidden in offline lesson')):
    runpy.run_path(str(exercise), init_globals={'simulated_response': response}, run_name='__main__')
