title: Local HTTPS with a self-signed certificate
keywords: self signed, https yerel, local https, sertifika oluştur, openssl
1. Create a key and certificate with openssl req -x509 -newkey rsa:2048 -nodes -days 365 -keyout key.pem -out cert.pem.
2. Browsers warn about self-signed certificates; the user must accept the warning or install the certificate.
3. Keep the key file private (mode 600).
4. For public sites use a real certificate (Caddy or certbot) instead.
Pitfalls: telling users to ignore warnings for public sites.
