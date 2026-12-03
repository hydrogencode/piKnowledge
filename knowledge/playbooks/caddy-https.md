title: Automatic HTTPS with Caddy
keywords: caddy, https, ssl sertifikası, certificate, let's encrypt, güvenli site, tls
1. Install Caddy from Debian packages; its config is the Caddyfile.
2. A block with the site's domain name and reverse_proxy to the local port gets a certificate automatically.
3. The domain must point to the router's public address and ports 80 and 443 must be forwarded to the Pi.
4. Check logs with journalctl -u caddy if the certificate fails.
Pitfalls: CGNAT internet connections cannot receive incoming connections; DNS not updated yet.
