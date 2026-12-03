title: Switch the desktop between Wayland and X11
keywords: x11'e geç, wayland kapat, x11 session, masaüstü oturumu
1. sudo raspi-config nonint do_wayland W1 selects X11 (W2 labwc, W3 wayfire on some versions).
2. Reboot after changing.
3. Some screen tools need X11.
Pitfalls: changing it during a running task.
