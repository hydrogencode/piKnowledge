title: Program and talk to an Arduino from the Pi
keywords: arduino, arduino-cli, upload sketch, kod yükle, arduino ide, nano, uno, mikrodenetleyici
1. Install arduino-cli (official ARM64 build) and run arduino-cli core install arduino:avr.
2. Find the board with arduino-cli board list.
3. Compile and upload: arduino-cli compile --fqbn arduino:avr:uno SKETCHDIR and arduino-cli upload -p /dev/ttyACM0 --fqbn arduino:avr:uno SKETCHDIR.
4. Clones with CH340 chips appear as /dev/ttyUSB0; old Nano bootloaders need arduino:avr:nano:cpu=atmega328old.
5. Talk to it over pyserial afterwards.
Pitfalls: port busy because a serial monitor is open; wrong board name.
