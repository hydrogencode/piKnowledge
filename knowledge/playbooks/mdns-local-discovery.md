title: Find devices by name on a local network with mDNS
keywords: mdns kullanimi, local hostname cozme, avahi bonjour, isimle cihaz bulma
1. Most modern operating systems support mDNS out of the box for resolving .local hostnames.
2. A device advertises its name on the local network without needing a central DNS server.
3. Use a hostname ending consistent with mDNS discovery to reach a device instead of memorizing its address.
4. mDNS only works within the same local network segment, not across routed networks or the internet.
Pitfalls: some routers or managed switches block the multicast traffic mDNS relies on, breaking name discovery.
