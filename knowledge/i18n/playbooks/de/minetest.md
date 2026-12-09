source: 2174d1798241
Titel: Minetest (Luanti) auf einem Raspberry Pi
keywords: minetest, luanti, voxel, block game, blok oyunu, minecraft benzeri, minecraft alternative
1. Installation: sudo apt-get install -y minetest (die Binärdatei ist /usr/games/minetest; der PATH von root enthält möglicherweise nicht /usr/games).
2. Starten Sie als Desktop-Benutzer, damit das Fenster erscheint: minetest &, oder direkt in eine Welt: minetest --go --world ~/.minetest/worlds/NAME --gameid minetest_game.
3. Wenn die Meldung erscheint, dass debug.txt nicht geschrieben werden kann (Permission denied), gehört ~/.minetest aufgrund eines früheren root-Starts root: geben Sie es mit chown an den Benutzer zurück.
4. Ein Segmentierungsfehler direkt beim Start bedeutet normalerweise, dass es als root ohne Anzeige gestartet wurde oder der GPU-Treiber fehlgeschlagen ist; starten Sie es als Benutzer mit DISPLAY=:0.
5. Steuerung: w a s d bewegen (Taste gedrückt halten), Leertaste springen, Maus umsehen, Linksklick graben, Rechtsklick platzieren, i Inventar, Escape Menü und Maus freigeben, F5 Kameraansicht.
6. Einstellungen für Geschwindigkeit auf einem Pi: Verringern Sie im Menü die Sichtweite, schalten Sie weiche Beleuchtung und Shader aus.
7. Zum Beenden verwenden Sie Escape und dann Exit to OS, damit die Welt gespeichert wird.
