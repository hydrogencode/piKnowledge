source: 636b0a108f6c
title: Générer des tonalités, des bips ou des alarmes
keywords: bip sesi, ton üret, alarm sesi, beep, sinüs, test tone
1. ffmpeg -f lavfi -i sine=frequency=1000:duration=1 beep.wav.
2. Utilisez les tonalités uniquement pour les alarmes et les tests, jamais comme musique pour des vidéos.
3. Jouez avec aplay en tant qu'utilisateur du bureau.
Pièges : utiliser des tonalités comme musique de fond.
