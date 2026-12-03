title: Change Raspberry Pi settings from the command line
keywords: raspi-config, ayarlar, settings, enable ssh, enable camera, i2c aç, vnc aç, boot to desktop, nonint
1. Every raspi-config option has a nonint form for scripts: sudo raspi-config nonint do_ssh 0 (0 means enable).
2. Useful ones: do_i2c, do_spi, do_serial_hw, do_vnc, do_boot_behaviour B4 (desktop autologin), do_wifi_country TR.
3. Read the current value with get_ forms, for example sudo raspi-config nonint get_ssh (0 = enabled).
4. Some changes need a reboot; tell the user instead of rebooting in the middle of other work.
Pitfalls: mixing up 0 and 1 (0 is ON); changing boot behaviour on a headless Pi.
