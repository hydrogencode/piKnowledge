title: Start a service on demand with socket activation
keywords: systemd socket activation, talep uzerine baslatma, kaynak tasarrufu servis
1. Create a .socket unit that listens on the port or path a service would normally bind to.
2. Create a matching .service unit that systemd starts the first time a connection arrives.
3. Enable the socket unit rather than the service unit directly.
4. Use this pattern for services that are rarely used but should still respond instantly when needed.
Pitfalls: a service expecting to already own its socket at startup may need code changes to work correctly with socket activation.
