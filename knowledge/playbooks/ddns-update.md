title: Keep a domain pointed at a changing home address
keywords: ddns, dinamik dns, dynamic dns, duckdns, no-ip, ev ip değişiyor
1. Register a free dynamic DNS name with a provider the user chooses.
2. Run the provider's update command every few minutes with a systemd timer (token in a private file).
3. Check that the router's WAN address is public; CGNAT addresses cannot be reached from outside.
4. Then forward the needed ports on the router.
Pitfalls: CGNAT; updates failing silently.
