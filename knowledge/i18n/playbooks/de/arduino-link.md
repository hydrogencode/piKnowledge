source: a1ee17699ce4
title: Programmieren und Kommunizieren mit einem Arduino vom Pi aus
keywords: arduino, arduino-cli, upload sketch, kod yükle, arduino ide, nano, uno, mikrodenetleyici
1. Installiere arduino-cli (offizieller ARM64-Build) und führe arduino-cli core install arduino:avr aus.
2. Finde das Board mit arduino-cli board list.
3. Kompilieren und hochladen: arduino-cli compile --fqbn arduino:avr:uno SKETCHDIR und arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno SKETCHDIR.
4. Klone mit CH340-Chips erscheinen als /dev/ttyUSB0; alte Nano-Bootloader benötigen arduino:avr:nano:cpu=atmega328old.
5. Kommuniziere danach über pyserial damit.
Fallen: Port belegt, weil ein serieller Monitor geöffnet ist; falscher Board-Name.
