title: Reach a device behind a firewall with a reverse SSH tunnel
keywords: reverse ssh tunnel kurulumu, firewall arkasindaki cihaza erisim, disa dogru baglanti
1. Set up a server with a public address that the restricted device can reach outbound.
2. Have the restricted device initiate an SSH connection to that server, requesting a reverse tunnel.
3. Connect to the restricted device through the tunnel from the public server's side.
4. Keep the tunnel connection alive with a persistent service so it reconnects automatically if dropped.
Pitfalls: a reverse tunnel that silently disconnects without an automatic reconnect mechanism leaves the device unreachable until someone notices.
