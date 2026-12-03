title: Start a program automatically after login
keywords: otomatik başlat, autostart, açılışta çalıştır, startup app, login app
1. GUI programs: a .desktop file in the user's autostart folder in .config.
2. Background programs: a systemd service instead.
3. Test by logging out and in or rebooting (ask the user first).
Pitfalls: putting GUI apps in root services.
