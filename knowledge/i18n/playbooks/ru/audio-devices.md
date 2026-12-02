source: 05e32aeb9b53
title: Вывод звука, громкость и Bluetooth-аудио
keywords: ses, sound, hoparlör, speaker, kulaklık, headphones, bluetooth, ses yok, no sound, volume, ses seviyesi, mikrofon, microphone, kaydet ses, record audio
1. Выведите список устройств с помощью wpctl status (PipeWire, новая ОС Pi) или aplay -l; установите приемник по умолчанию с помощью wpctl set-default ID.
2. Громкость: wpctl set-volume @DEFAULT_AUDIO_SINK@ 70% (PipeWire) или amixer set Master 70%.
3. Проверка звука: speaker-test -t wav -c 2 -l 1 или воспроизведите файл с помощью ffplay -nodisp -autoexit file.mp3.
4. Bluetooth-колонка: bluetoothctl, затем scan on, pair ADDRESS, connect ADDRESS, trust ADDRESS; сначала переведите колонку в режим сопряжения.
5. Запись с микрофона: arecord -d 5 -f cd test.wav, затем воспроизведите файл для проверки.
6. Запускайте аудиокоманды от имени пользователя рабочего стола; звуковой сервер принадлежит сеансу пользователя, а не root.
Pitfalls: звук идет через HDMI вместо разъема; root не имеет доступа к PipeWire пользователя; Bluetooth-устройство не добавлено в доверенные, поэтому не переподключается.
