source: 05e32aeb9b53
title: Sortie audio, volume et audio Bluetooth
keywords: ses, sound, hoparlör, speaker, kulaklık, headphones, bluetooth, ses yok, no sound, volume, ses seviyesi, mikrofon, microphone, kaydet ses, record audio
1. Listez les sorties avec wpctl status (PipeWire, nouveau Pi OS) ou aplay -l ; définissez le récepteur par défaut avec wpctl set-default ID.
2. Volume : wpctl set-volume @DEFAULT_AUDIO_SINK@ 70% (PipeWire) ou amixer set Master 70%.
3. Testez le son : speaker-test -t wav -c 2 -l 1, ou lisez un fichier avec ffplay -nodisp -autoexit file.mp3.
4. Enceinte Bluetooth : bluetoothctl, puis scan on, pair ADDRESS, connect ADDRESS, trust ADDRESS ; mettez d'abord l'enceinte en mode appairage.
5. Enregistrez depuis un microphone : arecord -d 5 -f cd test.wav, puis écoutez-le pour vérifier.
6. Exécutez les commandes audio en tant qu'utilisateur du bureau ; le serveur de son appartient à la session utilisateur, pas à root.
Pièges : le son sort par HDMI au lieu de la prise jack ; root ne peut pas accéder au PipeWire de l'utilisateur ; périphérique Bluetooth non approuvé, donc il ne se reconnecte pas.
