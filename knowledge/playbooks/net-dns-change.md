title: Change DNS servers
keywords: dns değiştir, dns ayarla
1. nmcli connection modify NAME ipv4.dns 'A B' ipv4.ignore-auto-dns yes; reconnect.
Pitfalls: breaking local name resolution.
