source: 05e32aeb9b53
title: Salida de sonido, volumen y audio Bluetooth
keywords: ses, sound, hoparlör, speaker, kulaklık, headphones, bluetooth, ses yok, no sound, volume, ses seviyesi, mikrofon, microphone, kaydet ses, record audio
1. Liste las salidas con wpctl status (PipeWire, nuevo Pi OS) o aplay -l; establezca el receptor predeterminado con wpctl set-default ID.
2. Volumen: wpctl set-volume @DEFAULT_AUDIO_SINK@ 70% (PipeWire) o amixer set Master 70%.
3. Probar sonido: speaker-test -t wav -c 2 -l 1, o reproduzca un archivo con ffplay -nodisp -autoexit file.mp3.
4. Altavoz Bluetooth: bluetoothctl, luego scan on, pair ADDRESS, connect ADDRESS, trust ADDRESS; ponga el altavoz en modo de emparejamiento primero.
5. Grabar desde un micrófono: arecord -d 5 -f cd test.wav, luego reprodúzcalo para verificar.
6. Ejecute los comandos de audio como el usuario de escritorio; el servidor de sonido pertenece a la sesión del usuario, no a root.
Dificultades: el sonido va a HDMI en lugar del jack; root no puede acceder al PipeWire del usuario; dispositivo Bluetooth no confiable, por lo que no se reconecta.
