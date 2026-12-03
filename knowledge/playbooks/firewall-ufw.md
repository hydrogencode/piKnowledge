title: Simple firewall with ufw
keywords: firewall, güvenlik duvarı, ufw, port aç, open port, port kapat, block port, iptables, nftables
1. Install with sudo apt install ufw; set defaults: sudo ufw default deny incoming and sudo ufw default allow outgoing.
2. Allow SSH BEFORE enabling, or the connection may drop: sudo ufw allow ssh (or the custom port).
3. Allow other services by port: sudo ufw allow 8080/tcp; limit a port to the local network with a from SUBNET rule.
4. Enable with sudo ufw enable and check with sudo ufw status numbered.
5. Remove a rule with sudo ufw delete NUMBER.
Pitfalls: enabling before allowing SSH on a remote Pi; Docker publishes ports that bypass ufw rules.
