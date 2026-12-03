title: Fix locale and character problems
keywords: locale hatası, locale error, karakter bozuk, türkçe karakter, utf-8, encoding, perl warning setting locale
1. Warnings like 'setting locale failed' mean the locale is not generated: sudo raspi-config nonint do_change_locale en_GB.UTF-8 or edit /etc/locale.gen and run sudo locale-gen.
2. Check with locale; all values should end in UTF-8.
3. SSH clients may send their own locale (LC_*); either generate it on the Pi or stop sending it.
4. Files with broken Turkish characters were saved in another encoding: convert with iconv -f WINDOWS-1254 -t UTF-8.
Pitfalls: changing the system locale while a long task runs; mixing encodings in one file.
