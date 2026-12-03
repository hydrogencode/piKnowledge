title: Keyboard layout and on-screen keyboard
keywords: klavye düzeni, keyboard layout, türkçe klavye, q klavye, ekran klavyesi, on screen keyboard
1. Set the layout: sudo raspi-config nonint do_configure_keyboard tr (or the Keyboard settings).
2. On-screen keyboard: install squeekboard (Wayland) or matchbox-keyboard and start it as the user.
3. Check by typing special letters.
Pitfalls: layout changed only for the console.
