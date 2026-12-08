"""Read users with an Admin key; --offline checks an installed SDK without HTTP."""
import os
import sys
from qwenwork_enterprise import QwenWorkAdmin

offline = '--offline' in sys.argv
base = 'https://enterprise.example' if offline else os.environ['QWENWORK_BASE_URL']
key = 'offline-only' if offline else os.environ['QWENWORK_OPENAPI_API_KEY']
with QwenWorkAdmin(base, api_key=key) as admin:
    if offline:
        assert callable(admin.users.list)
        print('Installed Python SDK is ready')
    else:
        page = admin.users.list({'page': 1, 'page_size': 20})
        print(page.data, page.request_id)
