title: Build two-way real-time messaging with WebSockets
keywords: websocket kullanimi, iki yonlu mesajlasma, gercek zamanli iletisim
1. Open a WebSocket connection from the client, which upgrades from an initial HTTP request.
2. Send and receive messages over the same open connection without repeating a handshake each time.
3. Handle disconnects gracefully, since network issues can drop a WebSocket connection unexpectedly.
4. Use WebSockets for things like live chat or live updates, not for simple request-response APIs.
Pitfalls: a WebSocket connection left open indefinitely without any heartbeat can silently die behind some proxies without either side noticing immediately.
