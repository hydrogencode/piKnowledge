title: BME280 or BMP280 weather sensor over I2C
keywords: bme280, bmp280, basınç, pressure, hava istasyonu, weather station, i2c sensör
1. Enable I2C (sudo raspi-config nonint do_i2c 0) and connect SDA to GPIO2, SCL to GPIO3, 3.3 V and GND.
2. Check the address with i2cdetect -y 1 (usually 0x76 or 0x77).
3. Read it with a library such as RPi.bme280 or adafruit-circuitpython-bme280 in a venv.
4. BMP280 has no humidity; only BME280 does.
Pitfalls: wrong address; 5 V modules without level shifting.
