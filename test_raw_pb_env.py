import requests
import os
resp = requests.post('http://loom-zulu-pocketbase:8090/api/collections/_superusers/auth-with-password', json={'identity': 'admin@loom.local', 'password': os.environ.get('PB_ADMIN_PASSWORD', 'loom_secure_password')})
print(resp.status_code, resp.text)
