title: A small JSON API
keywords: api, rest api, json api, endpoint, flask api, fastapi, web servis
1. Use Flask or FastAPI; return JSON with proper status codes.
2. Validate inputs and limit sizes; never run shell commands with user input.
3. Add a simple token check for anything that changes data.
4. Test with curl and with the framework's test client.
5. Run behind a service manager, not in a terminal.
Pitfalls: debug mode exposed to the network; no authentication.
