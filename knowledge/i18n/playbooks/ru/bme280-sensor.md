source: d95f43db632a
title: Датчик погоды BME280 или BMP280 через I2C
keywords: bme280, bmp280, basınç, pressure, hava istasyonu, weather station, i2c sensör
1. Включите I2C (sudo raspi-config nonint do_i2c 0) и подключите SDA к GPIO2, SCL к GPIO3, 3.3 V и GND.
2. Проверьте адрес с помощью i2cdetect -y 1 (обычно 0x76 или 0x77).
3. Считайте данные с помощью библиотеки, такой как RPi.bme280 или adafruit-circuitpython-bme280 в venv.
4. BMP280 не измеряет влажность; это делает только BME280.
Pitfalls: неверный адрес; модули 5 V без преобразователя уровней.
