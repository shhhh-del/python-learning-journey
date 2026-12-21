"""Codex offline infrastructure; not required student syntax. No network."""
from pathlib import Path
import runpy
import sys
from unittest.mock import patch
import requests

fixtures = {
    'student': b'{"users":[{"id":1,"role":"admin"},{"id":2,"role":"normal"},{"id":3,"role":"guest"},{"id":4,"role":"normal"},{"id":5,"role":"moderator"}]}',
    'original': b'{"users":[{"id":701,"role":"user"},{"id":702,"role":"admin"},{"id":703,"role":"viewer"}]}',
    'empty_users': b'{"users":[]}',
    'invalid': b'{"users":[],}',
    'html': b'<html><body>Offline demo</body></html>',
    'empty_body': b'',
}
scenario = sys.argv[1] if len(sys.argv) > 1 else 'original'
response = requests.Response()
response.status_code = 200
response.encoding = 'utf-8'
response.headers['Content-Type'] = 'text/html' if scenario == 'html' else 'application/json'
response._content = fixtures[scenario]
exercise = Path(__file__).with_name('lesson_27_safe_http_json_analyzer.py')
with patch('requests.sessions.Session.request', side_effect=AssertionError('Network forbidden')):
    runpy.run_path(str(exercise), init_globals={'simulated_response': response}, run_name='__main__')
