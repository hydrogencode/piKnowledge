title: Alarms and timers on the Pi
keywords: alarm, zamanlayıcı, timer, geri sayım, countdown, uyandır
1. One-off delay: systemd-run --user --on-active=10min to run a command later (as the user).
2. Play a sound with aplay or mpv when it fires; add notify-send.
3. Daily alarms: a systemd timer with OnCalendar.
Pitfalls: sound playing as root not heard.
