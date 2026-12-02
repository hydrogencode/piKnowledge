source: 1f434370b523
title: Minecraft Java-Server auf einem Raspberry Pi ausführen
keywords: minecraft server, mc server, paper, spigot, sunucu, minecraft sunucusu, server kur, bukkit, plugin
1. Installiere Java 21: sudo apt-get install -y openjdk-21-jre-headless; prüfe mit java -version.
2. Erstelle einen Ordner (zum Beispiel ~/mcserver) und lade die Server-Jar von den offiziellen Paper-Downloads (oder die offizielle Vanilla-Server-Jar) herunter. Prüfe die Datei mit file NAME; es muss ein Java-Archiv sein, kein HTML.
3. Erster Start: java -Xms1G -Xmx2G -jar server.jar --nogui. Er stoppt und schreibt eula.txt. Der Benutzer muss die EULA akzeptieren; setze eula=true nur, wenn der Benutzer zugestimmt hat.
4. Einstellungen in server.properties: view-distance 6 bis 8 und simulation-distance 4 bis 6 auf einem Pi; online-mode=true hält Konten verifiziert.
5. Führe es als systemd-Dienst mit Restart=on-failure und gesetztem WorkingDirectory aus, damit es nach dem Booten startet; lies Fehler mit journalctl -u NAME.
6. Plugins (Paper): lege .jar-Dateien in plugins/ und starte neu; prüfe das Protokoll auf Fehler.
7. Spieler im selben Netzwerk treten mit der lokalen Adresse des Pi und Port 25565 bei; das Erreichen aus dem Internet erfordert Portweiterleitung oder einen Tunnel.
Fallstricke: Arbeitsspeicher läuft voll (-Xmx zu hoch für den RAM des Pi); Weltbeschädigung durch Beenden des Servers (verwende den stop-Befehl); schwaches Netzteil unter Last.
