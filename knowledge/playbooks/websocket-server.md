title: Real-time updates with websockets
keywords: websocket, canlı veri, real time, gerçek zamanlı, socket.io, live update
1. Python: the websockets library or Flask-Sock; Node: the ws package or Socket IO.
2. Behind nginx add the Upgrade and Connection headers.
3. Send small JSON messages; reconnect on the client when the connection drops.
4. For simple one-way updates, Server-Sent Events are easier.
Pitfalls: proxies dropping idle connections without pings.
