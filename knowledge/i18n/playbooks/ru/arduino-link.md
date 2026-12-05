source: a1ee17699ce4
title: Программирование и взаимодействие с Arduino через Pi
keywords: arduino, arduino-cli, upload sketch, kod yükle, arduino ide, nano, uno, mikrodenetleyici
1. Установите arduino-cli (официальная сборка ARM64) и выполните arduino-cli core install arduino:avr.
2. Найдите плату с помощью arduino-cli board list.
3. Скомпилируйте и загрузите: arduino-cli compile --fqbn arduino:avr:uno SKETCHDIR и arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno SKETCHDIR.
4. Клоны с чипами CH340 отображаются как /dev/ttyUSB0; для старых загрузчиков Nano требуется arduino:avr:nano:cpu=atmega328old.
5. После этого взаимодействуйте с ней через pyserial.
Pitfalls: порт занят, так как открыт последовательный монитор; неверное имя платы.
