source: ac33bdb5efbd
title: Convertir archivos de audio
keywords: ses dönüştür, audio convert, wav to mp3, flac, ogg, m4a
1. ffmpeg -i in.wav -c:a libmp3lame -q:a 2 out.mp3; FLAC no tiene pérdida; Opus es pequeño y bueno para voz.
2. Conversión por lotes con un bucle sobre los archivos.
3. Verificar con ffprobe.
Pitfalls: convertir con pérdida a con pérdida repetidamente.
