source: bb357ccf56ea
title: Audio in eine Textdatei transkribieren
keywords: sesi yazıya, transcription, deşifre
1. Verwenden Sie whisper.cpp oder faster-whisper mit einem kleinen Modell auf dem Pi; tiny oder base Modelle sind praktisch.
2. Zuerst in 16 kHz Mono WAV konvertieren.
3. Als Text und bei Bedarf als Untertitel (srt) speichern.
Pitfalls: große Modelle sind auf dem Pi zu langsam.
