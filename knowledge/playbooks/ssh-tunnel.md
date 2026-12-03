title: Reach a service through an SSH tunnel
keywords: ssh tünel, port forward ssh, local forward, uzak servise eriş
1. Local forward: ssh -L 8080:localhost:80 pi then open localhost:8080 on the client.
2. Keeps services private while still reachable.
3. Use autossh for a permanent tunnel.
Pitfalls: forgetting which side the port is on.
