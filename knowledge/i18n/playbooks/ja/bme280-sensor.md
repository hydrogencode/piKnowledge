source: d95f43db632a
title: BME280またはBMP280気象センサー（I2C接続）
keywords: bme280, bmp280, basınç, pressure, hava istasyonu, weather station, i2c sensör
1. I2Cを有効にし (sudo raspi-config nonint do_i2c 0)、SDAをGPIO2、SCLをGPIO3、3.3 VとGNDに接続します。
2. i2cdetect -y 1 でアドレスを確認します（通常は 0x76 または 0x77）。
3. venv内で RPi.bme280 や adafruit-circuitpython-bme280 などのライブラリを使用して読み取ります。
4. BMP280には湿度の機能はなく、BME280のみが対応しています。
Pitfalls: アドレスの間違い、レベルシフトなしの5 Vモジュールの使用。
