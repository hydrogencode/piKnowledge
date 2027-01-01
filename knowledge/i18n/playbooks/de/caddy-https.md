source: 59c80d4d7e31
title: Automatisches HTTPS mit Caddy
keywords: caddy, https, ssl sertifikası, certificate, let's encrypt, güvenli site, tls
1. Installieren Sie Caddy aus den Debian-Paketen; die Konfiguration erfolgt über die Caddyfile.
2. Ein Block mit dem Domainnamen der Website und reverse_proxy auf den lokalen Port erhält automatisch ein Zertifikat.
3. Die Domain muss auf die öffentliche Adresse des Routers zeigen und die Ports 80 und 443 müssen auf den Pi weitergeleitet werden.
4. Überprüfen Sie die Protokolle mit journalctl -u caddy, falls das Zertifikat nicht ausgestellt werden kann.
Pitfalls: CGNAT-Internetverbindungen können keine eingehenden Verbindungen empfangen; DNS noch nicht aktualisiert.
