title: Check DNS resolution with resolvectl
keywords: resolvectl kullanimi, systemd resolved sorgulama, dns ayarlarini gorme, dns sorun giderme
1. Run resolvectl status to see which DNS servers are active for each network interface.
2. Use resolvectl query followed by a domain to test resolution directly.
3. Flush the DNS cache with resolvectl flush-caches if stale results seem to be returned.
4. Check per-interface DNS settings separately when a device has more than one active connection.
Pitfalls: a VPN connection can silently override DNS settings for all interfaces, not just its own, confusing troubleshooting.
