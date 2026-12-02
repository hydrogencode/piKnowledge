title: Run things automatically (at boot, on a schedule)
keywords: every day, her gün, schedule, zamanla, otomatik çalıştır, açılışta, at boot, startup, service, servis, timer, reminder, hatırlat, background, her sabah, her akşam, her saat, every morning, every hour, daily, günlük, haftalık, weekly
1. Long running programs: a systemd service in /etc/systemd/system/NAME.service with WorkingDirectory, ExecStart with full paths, User set to the desktop user if it needs their files, Restart=on-failure.
2. Repeated jobs: a systemd timer (NAME.timer with OnCalendar=daily or OnCalendar=*-*-* 8:00) plus a matching NAME.service.
3. After writing units: sudo systemctl daemon-reload, then sudo systemctl enable --now NAME.service (or NAME.timer).
4. Check: systemctl status NAME, systemctl list-timers, journalctl -u NAME -n 50.
5. GUI programs at login need the desktop session: an autostart .desktop file in the user's ~/.config/autostart.
Pitfalls: relative paths in ExecStart; a service started as root writing files the user cannot open; forgetting daemon-reload.
