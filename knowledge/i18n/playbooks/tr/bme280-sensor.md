source: d95f43db632a
title: BME280 veya BMP280 hava durumu sensörü I2C üzerinden
keywords: bme280, bmp280, basınç, pressure, hava istasyonu, weather station, i2c sensör
1. I2C'yi etkinleştirin (sudo raspi-config nonint do_i2c 0) ve SDA'yı GPIO2'ye, SCL'yi GPIO3'e, 3.3 V ve GND'ye bağlayın.
2. Adresi i2cdetect -y 1 ile kontrol edin (genellikle 0x76 veya 0x77).
3. Bir venv içinde RPi.bme280 veya adafruit-circuitpython-bme280 gibi bir kütüphane ile okuyun.
4. BMP280'de nem yoktur; yalnızca BME280'de vardır.
Pitfalls: yanlış adres; seviye kaydırması olmayan 5 V modüller.
