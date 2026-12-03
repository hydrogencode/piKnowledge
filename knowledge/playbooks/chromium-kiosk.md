title: Show a web page full screen (kiosk)
keywords: kiosk, tam ekran, fullscreen browser, dashboard ekran, chromium kiosk, bilgi ekranı
1. Start Chromium as the desktop user with --kiosk URL (and --noerrdialogs --disable-infobars).
2. Autostart it with a .desktop file in the user's autostart folder.
3. Turn off screen blanking in raspi-config or the display settings.
4. Exit kiosk with Alt+F4 or by stopping the process.
Pitfalls: screen blanking after 10 minutes; starting as root.
