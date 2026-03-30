from app import app

with app.test_client() as c:
    r = c.get('/api/courses')
    print('courses status', r.status_code)
    print(r.get_json())

    r2 = c.get('/api/electives')
    print('electives status', r2.status_code)
    print(r2.get_json())
