title: Remind the user at a time
keywords: hatırlat, reminder, saat gelince, belirli saatte, zamanlı mesaj
1. One-off: systemd-run --user --on-calendar='2025-01-01 09:00' with notify-send or a phone notification.
2. Repeating: a systemd timer.
3. Confirm the time zone.
Pitfalls: running as root without a session.
