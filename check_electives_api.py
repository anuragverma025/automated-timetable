import requests
r = requests.get('http://127.0.0.1:5000/api/electives?branch=All', timeout=5)
print('status', r.status_code)
d = r.json()
e = d.get('electives', [])
print('total', len(e))
faculty = sorted(set([x.get('faculty') for x in e if x.get('faculty')]))
print('unique teachers', len(faculty))
print(faculty[:30])
