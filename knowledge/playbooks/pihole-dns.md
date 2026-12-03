title: Network-wide ad blocking with Pi-hole
keywords: pi-hole, pihole, reklam engelle, ad block, dns sunucusu, dns server
1. Install with the official installer from the Pi-hole project (download, read, then run it); it asks for a static address and upstream DNS.
2. Point the router's DHCP DNS setting (or each device) to the Pi's address.
3. The web admin page shows queries; whitelist domains that break.
4. Keep the Pi's address fixed with a DHCP reservation in the router.
Pitfalls: the Pi's address changing; port 53 already used by another DNS service.
