title: Time zone, clock and language settings
keywords: saat dilimi, timezone, saat yanlış, wrong time, locale, dil ayarı, language, tarih, date, ntp, time sync
1. Show time settings: timedatectl. Set the zone: sudo timedatectl set-timezone Europe/Istanbul.
2. Time sync must be active (NTP service: yes); without internet at boot the Pi has no battery clock and starts with an old time.
3. Set the system language with sudo raspi-config nonint do_change_locale tr_TR.UTF-8 (or the user's locale).
4. Keyboard layout: sudo raspi-config nonint do_configure_keyboard tr.
5. A wrong clock breaks HTTPS (certificate errors) and apt; fix the time first.
Pitfalls: locale warnings from missing generated locales; changing the time zone of a server whose logs others read.
