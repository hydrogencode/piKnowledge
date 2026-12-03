title: Fix name resolution problems
keywords: dns, isim çözümleme, could not resolve, dns hatası, resolv.conf, nslookup
1. Test numeric connectivity first (ping a public address), then a name.
2. See the DNS servers in use: resolvectl status or the nameserver lines in resolv.conf.
3. Query directly: dig NAME or nslookup NAME.
4. Set DNS for a NetworkManager connection with nmcli connection modify NAME ipv4.dns 'SERVER1 SERVER2' and reconnect.
Pitfalls: Pi-hole on the same Pi being down; editing resolv.conf that NetworkManager rewrites.
