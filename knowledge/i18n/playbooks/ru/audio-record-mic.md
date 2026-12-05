source: d78f3cacd394
title: Запись с микрофона
keywords: mikrofon kaydı, ses kaydet, arecord
1. arecord -l выводит список устройств; arecord -D plughw:1,0 -f cd -d 10 out.wav записывает 10 секунд.
2. Сначала проверьте уровень с помощью короткого теста.
Pitfalls: неверный номер карты.
