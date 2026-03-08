import requests
resp = requests.post('http://loom-zulu-pocketbase:8090/api/admins/auth-with-password', json={'identity': 'admin@loom.local', 'password': 'loom_secure_password'})
print(resp.status_code, resp.text)
