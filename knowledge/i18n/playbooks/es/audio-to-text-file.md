source: bb357ccf56ea
title: Transcribir audio a un archivo de texto
keywords: sesi yazıya, transcription, deşifre
1. Usa whisper.cpp o faster-whisper con un modelo pequeño en la Pi; los modelos tiny o base son prácticos.
2. Convierte primero a WAV mono de 16 kHz.
3. Guarda como texto y como subtítulos (srt) si es necesario.
Pitfalls: los modelos grandes son demasiado lentos en la Pi.
