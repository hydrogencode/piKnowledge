source: 636b0a108f6c
title: Generar tonos, pitidos o alarmas
keywords: bip sesi, ton üret, alarm sesi, beep, sinüs, test tone
1. ffmpeg -f lavfi -i sine=frequency=1000:duration=1 beep.wav.
2. Use los tonos solo para alarmas y pruebas, nunca como música para videos.
3. Reproduzca con aplay como el usuario de escritorio.
Pitfalls: usar tonos como música de fondo.
