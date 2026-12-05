source: 636b0a108f6c
title: Töne, Pieptöne oder Alarme erzeugen
keywords: bip sesi, ton üret, alarm sesi, beep, sinüs, test tone
1. ffmpeg -f lavfi -i sine=frequency=1000:duration=1 beep.wav.
2. Verwenden Sie Töne nur für Alarme und Tests, niemals als Musik für Videos.
3. Spielen Sie mit aplay als Desktop-Benutzer ab.
Pitfalls: Verwendung von Tönen als Hintergrundmusik.
