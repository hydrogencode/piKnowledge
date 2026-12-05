source: ac33bdb5efbd
title: Convertir des fichiers audio
keywords: ses dönüştür, audio convert, wav to mp3, flac, ogg, m4a
1. ffmpeg -i in.wav -c:a libmp3lame -q:a 2 out.mp3; FLAC est sans perte ; Opus est petit et bon pour la voix.
2. Conversion par lots avec une boucle sur les fichiers.
3. Vérifiez avec ffprobe.
Pièges : convertir du format avec perte vers du format avec perte de manière répétée.
