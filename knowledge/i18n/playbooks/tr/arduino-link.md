source: a1ee17699ce4
title: Pi'den Arduino'yu Programla ve Konuş
keywords: arduino, arduino-cli, upload sketch, kod yükle, arduino ide, nano, uno, mikrodenetleyici
1. arduino-cli'yi (resmi ARM64 derlemesi) yükleyin ve arduino-cli core install arduino:avr komutunu çalıştırın.
2. arduino-cli board list komutu ile kartı bulun.
3. Derleyin ve yükleyin: arduino-cli compile --fqbn arduino:avr:uno SKETCHDIR ve arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno SKETCHDIR.
4. CH340 çiplerine sahip klonlar /dev/ttyUSB0 olarak görünür; eski Nano önyükleyicileri için arduino:avr:nano:cpu=atmega328old gereklidir.
5. Daha sonra pyserial üzerinden onunla iletişim kurun.
Pitfalls: seri monitör açık olduğu için port meşgul; yanlış kart adı.
