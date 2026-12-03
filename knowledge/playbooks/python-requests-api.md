title: Call a web API from Python
keywords: api çağır, rest api, json, requests, http isteği, api key kullan
1. Use requests.get or post with timeout=10 and check response.status_code.
2. Read JSON with response.json() inside try/except.
3. Keep API keys in environment variables or a private file, not in code.
4. Handle rate limits (HTTP 429) by waiting and retrying a few times.
Pitfalls: no timeout; printing keys in logs.
