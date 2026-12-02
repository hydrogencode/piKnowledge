source: 05e32aeb9b53
title: Soundausgabe, Lautstärke und Bluetooth-Audio
keywords: ses, sound, hoparlör, speaker, kulaklık, headphones, bluetooth, ses yok, no sound, volume, ses seviyesi, mikrofon, microphone, kaydet ses, record audio
1. Ausgänge mit wpctl status (PipeWire, neues Pi OS) oder aplay -l auflisten; Standard-Sink mit wpctl set-default ID festlegen.
2. Lautstärke: wpctl set-volume @DEFAULT_AUDIO_SINK@ 70% (PipeWire) oder amixer set Master 70%.
3. Sound testen: speaker-test -t wav -c 2 -l 1 oder eine Datei mit ffplay -nodisp -autoexit file.mp3 abspielen.
4. Bluetooth-Lautsprecher: bluetoothctl, dann scan on, pair ADDRESS, connect ADDRESS, trust ADDRESS; den Lautsprecher vorher in den Kopplungsmodus versetzen.
5. Von einem Mikrofon aufnehmen: arecord -d 5 -f cd test.wav, dann zur Überprüfung wiedergeben.
6. Audio-Befehle als Desktop-Benutzer ausführen; der Sound-Server gehört zur Benutzersitzung, nicht zu root.
Pitfalls: Sound wird über HDMI statt über die Buchse ausgegeben; root kann nicht auf das PipeWire des Benutzers zugreifen; Bluetooth-Gerät nicht als vertrauenswürdig eingestuft, daher keine automatische Wiederverbindung.
