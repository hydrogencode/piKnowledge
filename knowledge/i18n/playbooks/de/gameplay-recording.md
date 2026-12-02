source: 3e86269e7250
title: Spiele ein Spiel und nimm echtes Gameplay auf
keywords: gameplay, play, playing, record, recording, game video, short, shorts, reels, oyna, oynarken, oynanış, oyun videosu, kaydet, kayıt, spielen, jouer, jugar, играть, 玩, プレイ
1. Schließe zuerst verbliebene Fenster (alte Spielkopien, Videoplayer). Zwei Spiele gleichzeitig überhitzen einen Pi.
2. Starte das Spiel als Desktop-Benutzer, nicht als root. Debian-Spiele befinden sich in /usr/games. Warte ein paar Sekunden und mache einen Screenshot, um zu bestätigen, dass das Fenster wirklich da ist.
3. Begib dich in das eigentliche Spiel (erstelle oder wähle eine Welt). Menüs sind kein Gameplay.
4. Starte die Bildschirmaufnahme im Hintergrund VOR dem Spielen: ffmpeg -y -f x11grab -framerate 15 -video_size WxH -i :0 -t 40 raw.mp4 (als Desktop-Benutzer; verwende die echte Bildschirmgröße).
5. Spiele mit Bildschirmsteuerung, während es aufnimmt: halte Tasten zum Bewegen (w vorwärts, a und d seitwärts, Leertaste springen), bewege die Maus zum Umsehen, klicke zum Graben oder Schlagen. Ein einzelner Tastendruck bewegt kaum etwas; halte sie für 2 bis 4 Sekunden.
6. Variiere die Aktion alle paar Sekunden, damit der Clip interessant ist: laufen, drehen, springen, einen Block zerstören, einen Block platzieren.
7. Warte, bis die Aufnahme endet, dann prüfe raw.mp4: Dauer mit ffprobe und ein paar Standbilder, die das Spiel zeigen müssen, nicht den Desktop.
8. Bearbeite nur von raw.mp4: zuschneiden auf 9:16 (crop=ih*9/16:ih,scale=720:1280), passende Musik hinzufügen, H.264 yuv420p, auf dem Desktop speichern.
9. Überprüfe die finale Datei: Länge, Bewegung, hörbarer Ton, dann öffne sie in einem Player.
Pitfalls: Aufnahme als root schlägt mit Authorization required fehl; eine nach dem Spielen gestartete Aufnahme ist leer; Testmuster oder gezeichnete Frames sind gefälscht und werden abgelehnt; Escape gibt die Maus aus dem Spiel frei.
