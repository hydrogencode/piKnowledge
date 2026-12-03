title: Connect the Pi to a VPN
keywords: vpn bağlan, openvpn, wireguard client, vpn istemci
1. Import the provider's WireGuard or OpenVPN config with NetworkManager (nmcli connection import).
2. Check the public address after connecting.
3. Keep config files private.
Pitfalls: losing local access when all traffic goes through the VPN.
