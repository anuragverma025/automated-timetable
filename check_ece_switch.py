import os
from switch_branch import switch_branch

switch_branch('ece')

from app import app
with app.test_client() as c:
    r = c.get('/api/courses')
    print('courses status', r.status_code)
    d = r.get_json()
    keys = list(d.get('courses', {}).keys())
    print('groups', keys[:3], '...')
    r2 = c.get('/api/electives')
    print('electives status', r2.status_code)
    print('elective items', len(r2.get_json().get('electives', [])))
