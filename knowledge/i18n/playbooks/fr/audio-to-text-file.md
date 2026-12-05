source: bb357ccf56ea
title: Transcrire l'audio dans un fichier texte
keywords: sesi yazıya, transcription, deşifre
1. Utilisez whisper.cpp ou faster-whisper avec un petit modèle sur le Pi ; les modèles tiny ou base sont pratiques.
2. Convertissez d'abord en WAV mono 16 kHz.
3. Enregistrez sous forme de texte et de sous-titres (srt) si nécessaire.
Pitfalls: les grands modèles sont trop lents sur le Pi.
