title: Small OLED display (SSD1306)
keywords: oled, ssd1306, ekran, mini ekran, display, 128x64, i2c ekran
1. Enable I2C, wire SDA, SCL, 3.3 V and GND, and find the address (usually 0x3C) with i2cdetect -y 1.
2. Use luma.oled or adafruit-circuitpython-ssd1306 with Pillow to draw text and shapes.
3. Draw into a Pillow image of the display size, then send it to the display.
4. Make it a service to show info (IP address, temperature) at boot.
Pitfalls: wrong size (128x32 vs 128x64); fonts too large.
