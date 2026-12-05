source: a1ee17699ce4
title: Programar y hablar con un Arduino desde la Pi
keywords: arduino, arduino-cli, upload sketch, kod yükle, arduino ide, nano, uno, mikrodenetleyici
1. Instala arduino-cli (compilación oficial ARM64) y ejecuta arduino-cli core install arduino:avr.
2. Encuentra la placa con arduino-cli board list.
3. Compila y sube: arduino-cli compile --fqbn arduino:avr:uno SKETCHDIR y arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno SKETCHDIR.
4. Los clones con chips CH340 aparecen como /dev/ttyUSB0; los cargadores de arranque antiguos de Nano necesitan arduino:avr:nano:cpu=atmega328old.
5. Habla con él a través de pyserial después.
Pitfalls: puerto ocupado porque un monitor serie está abierto; nombre de placa incorrecto.
