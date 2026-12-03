title: Launch Chromium full-screen for a kiosk display
keywords: chromium kiosk, tam ekran tarayici, bilgi ekrani, kiosk modu acma
1. Launch Chromium with the --kiosk flag and the target URL as an argument.
2. Disable the screen saver and power management so the display stays on.
3. Add Chromium to autostart so the kiosk page reappears automatically after a reboot.
4. Use --disable-infobars to hide notification bars that would otherwise interrupt kiosk view.
Pitfalls: kiosk mode hides the usual way to close the browser; keep a keyboard shortcut or remote access available for maintenance.
