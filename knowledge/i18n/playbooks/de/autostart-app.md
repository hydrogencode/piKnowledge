source: 0171a2a4d4be
title: Programm nach dem Login automatisch starten
keywords: otomatik başlat, autostart, açılışta çalıştır, startup app, login app
1. GUI-Programme: eine .desktop-Datei im Autostart-Ordner des Benutzers unter .config.
2. Hintergrundprogramme: stattdessen einen systemd-Dienst verwenden.
3. Testen durch Ab- und Anmelden oder Neustarten (zuerst den Benutzer fragen).
Fallstricke: GUI-Apps in Root-Dienste einfügen.
