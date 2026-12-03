title: Flash an ESP32 or ESP8266 from the Pi
keywords: esp32, esp8266, esptool, nodemcu, flash firmware, micropython esp32
1. Install esptool in a venv; the board appears as /dev/ttyUSB0.
2. Erase and write: esptool.py --port /dev/ttyUSB0 erase_flash, then write_flash -z 0x1000 firmware.bin (address depends on the chip).
3. Hold the BOOT button if it fails to connect.
4. For Arduino-style code use arduino-cli with the esp32 core.
Pitfalls: wrong flash address for the chip; charge-only USB cables.
