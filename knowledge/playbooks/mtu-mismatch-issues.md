title: Diagnose connection stalls from an MTU mismatch
keywords: mtu ayari sorunu, paket boyutu uyumsuzlugu, baglanti donuyor mtu, ag performans sorunu
1. Check the MTU setting on each device and network link involved in the connection.
2. Look for symptoms like a connection that stalls on larger transfers but works fine for small requests.
3. Lower the MTU on the problematic interface to test whether that resolves the stalling.
4. Fix the root cause, often a VPN or tunnel interface, rather than permanently lowering MTU everywhere.
Pitfalls: a temporary MTU fix applied to the wrong interface can mask the real misconfigured device on the path.
