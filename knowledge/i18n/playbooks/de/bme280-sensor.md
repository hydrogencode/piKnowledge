source: d95f43db632a
title: BME280 oder BMP280 Wettersensor über I2C
keywords: bme280, bmp280, basınç, pressure, hava istasyonu, weather station, i2c sensör
1. Aktiviere I2C (sudo raspi-config nonint do_i2c 0) und verbinde SDA mit GPIO2, SCL mit GPIO3, 3.3 V und GND.
2. Überprüfe die Adresse mit i2cdetect -y 1 (normalerweise 0x76 oder 0x77).
3. Lies ihn mit einer Bibliothek wie RPi.bme280 oder adafruit-circuitpython-bme280 in einem venv aus.
4. BMP280 hat keine Feuchtigkeit; nur BME280 hat sie.
Pitfalls: falsche Adresse; 5 V Module ohne Pegelwandlung.
