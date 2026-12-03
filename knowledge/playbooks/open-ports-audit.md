title: Check what is listening
keywords: açık portlar, open ports, hangi servis dinliyor, port listesi, güvenlik kontrolü
1. sudo ss -ltnup lists listening ports with programs.
2. Stop or bind to localhost what does not need network access.
3. Scan only your own devices.
Pitfalls: services listening on all interfaces by default.
