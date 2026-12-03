title: Private access from outside with WireGuard
keywords: wireguard, vpn, uzaktan erişim, remote access, ev ağına bağlan, home vpn
1. Install wireguard-tools; generate keys on the server and each client.
2. Create the server interface with a private subnet and a listen port, add each client's public key as a peer.
3. Forward the UDP port on the router (not possible behind CGNAT; then use a relay service such as Tailscale).
4. Clients import their config (QR code with qrencode for phones).
5. Keep private keys secret; never print them in logs.
Pitfalls: CGNAT blocking incoming connections; forgetting IP forwarding for access to the whole LAN.
