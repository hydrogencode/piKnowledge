source: d95f43db632a
título: Sensor meteorológico BME280 o BMP280 a través de I2C
keywords: bme280, bmp280, basınç, pressure, hava istasyonu, weather station, i2c sensör
1. Habilite I2C (sudo raspi-config nonint do_i2c 0) y conecte SDA a GPIO2, SCL a GPIO3, 3.3 V y GND.
2. Compruebe la dirección con i2cdetect -y 1 (generalmente 0x76 o 0x77).
3. Léalo con una biblioteca como RPi.bme280 o adafruit-circuitpython-bme280 en un venv.
4. BMP280 no tiene humedad; solo BME280 la tiene.
Dificultades: dirección incorrecta; módulos de 5 V sin cambio de nivel.
