source: ac33bdb5efbd
title: Audiodateien konvertieren
keywords: ses dönüştür, audio convert, wav to mp3, flac, ogg, m4a
1. ffmpeg -i in.wav -c:a libmp3lame -q:a 2 out.mp3; FLAC ist verlustfrei; Opus ist klein und gut für Sprache.
2. Stapelverarbeitung mit einer Schleife über Dateien.
3. Mit ffprobe überprüfen.
Fallen: wiederholtes Konvertieren von verlustbehaftet zu verlustbehaftet.
