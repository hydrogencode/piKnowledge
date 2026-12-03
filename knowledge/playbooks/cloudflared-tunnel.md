title: Publish a local service through a tunnel
keywords: cloudflare tunnel, cloudflared, tünel, tunnel, port açmadan yayınla
1. Install cloudflared from Cloudflare's packages.
2. A quick tunnel (cloudflared tunnel with --url pointing at the local port) gives a temporary address for testing.
3. A named tunnel with the user's domain gives a stable address and works behind CGNAT.
4. Protect admin pages with authentication.
Pitfalls: temporary addresses changing on restart.
