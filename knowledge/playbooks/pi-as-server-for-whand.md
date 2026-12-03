title: Run the WHand relay server on a Pi or old PC
keywords: whand sunucu, relay server, ev sunucusu whand, render yerine
1. Use the whand-server deploy kit: install script, systemd service, local SQLite database.
2. Copy SECRET_KEY and USB_SIGN_SEED from the old server when migrating.
3. Publish it with HTTPS (Caddy with a domain, or a tunnel).
Pitfalls: different USB_SIGN_SEED breaking USB setup.
