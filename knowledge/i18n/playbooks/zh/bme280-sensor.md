source: d95f43db632a
标题：通过 I2C 连接 BME280 或 BMP280 气象传感器
keywords: bme280, bmp280, basınç, pressure, hava istasyonu, weather station, i2c sensör
1. 启用 I2C (sudo raspi-config nonint do_i2c 0) 并将 SDA 连接到 GPIO2，SCL 连接到 GPIO3，以及 3.3 V 和 GND。
2. 使用 i2cdetect -y 1 检查地址（通常为 0x76 或 0x77）。
3. 在 venv 中使用 RPi.bme280 或 adafruit-circuitpython-bme280 等库进行读取。
4. BMP280 没有湿度传感器；只有 BME280 有。
陷阱：地址错误；未进行电平转换的 5 V 模块。
