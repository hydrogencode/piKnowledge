source: 4e42ef60385a
title: Steuere ein Android-Telefon vom Pi aus mit adb
keywords: adb, android, telefon bağla, android debug, apk yükle, ekran görüntüsü telefon
1. Installiere android-tools-adb; der Benutzer aktiviert das USB-Debugging auf dem Telefon und akzeptiert die Eingabeaufforderung.
2. Überprüfe mit adb devices; installiere Apps mit adb install app.apk.
3. Bildschirmfoto: adb exec-out screencap -p > phone.png.
4. Steuere nur Telefone, die dem Benutzer gehören.
Pitfalls: Nicht autorisiertes Gerät, bis die Eingabeaufforderung auf dem Telefon akzeptiert wird.
