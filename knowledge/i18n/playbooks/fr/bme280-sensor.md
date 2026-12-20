source: d95f43db632a
titre : Capteur météo BME280 ou BMP280 via I2C
keywords: bme280, bmp280, basınç, pressure, hava istasyonu, weather station, i2c sensör
1. Activez l'I2C (sudo raspi-config nonint do_i2c 0) et connectez SDA à GPIO2, SCL à GPIO3, 3.3 V et GND.
2. Vérifiez l'adresse avec i2cdetect -y 1 (généralement 0x76 ou 0x77).
3. Lisez-le avec une bibliothèque telle que RPi.bme280 ou adafruit-circuitpython-bme280 dans un venv.
4. Le BMP280 n'a pas d'humidité ; seul le BME280 en a.
Pièges : mauvaise adresse ; modules 5 V sans conversion de niveau.
