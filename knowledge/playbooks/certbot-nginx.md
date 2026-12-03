title: Let's Encrypt certificate for nginx
keywords: certbot, letsencrypt, nginx https, ssl, sertifika yenile
1. Install certbot and python3-certbot-nginx; run sudo certbot --nginx -d DOMAIN.
2. Port 80 must be reachable from the internet for the check.
3. Renewal runs automatically; test with sudo certbot renew --dry-run.
4. Certificates expire after 90 days if renewal fails.
Pitfalls: CGNAT; rate limits from repeated failed attempts.
