source: f536cee239e2
title: Joindre des fichiers audio
keywords: ses birleştir, mp3 birleştir, audio concat
1. Listez les fichiers dans un fichier texte et utilisez -f concat -safe 0 -i list.txt -c copy lorsque les formats correspondent.
2. Ré-encodez lorsque les taux d'échantillonnage diffèrent.
Pièges : formats différents avec copy.
