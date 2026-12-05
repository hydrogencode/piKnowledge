source: a1ee17699ce4
title: Programmer et communiquer avec un Arduino depuis le Pi
keywords: arduino, arduino-cli, upload sketch, kod yükle, arduino ide, nano, uno, mikrodenetleyici
1. Installez arduino-cli (build officiel ARM64) et exécutez arduino-cli core install arduino:avr.
2. Trouvez la carte avec arduino-cli board list.
3. Compilez et téléversez : arduino-cli compile --fqbn arduino:avr:uno SKETCHDIR et arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno SKETCHDIR.
4. Les clones avec des puces CH340 apparaissent comme /dev/ttyUSB0 ; les anciens bootloaders Nano nécessitent arduino:avr:nano:cpu=atmega328old.
5. Communiquez avec lui via pyserial par la suite.
Pièges : port occupé car un moniteur série est ouvert ; mauvais nom de carte.
