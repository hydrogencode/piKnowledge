source: bb357ccf56ea
title: Преобразование аудио в текстовый файл
keywords: sesi yazıya, transcription, deşifre
1. Используйте whisper.cpp или faster-whisper с небольшой моделью на Pi; модели tiny или base практичны.
2. Сначала конвертируйте в 16 kHz mono WAV.
3. Сохраните как текст и как субтитры (srt) при необходимости.
Pitfalls: большие модели работают слишком медленно на Pi.
