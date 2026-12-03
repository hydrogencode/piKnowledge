title: Character LCD (16x2 with I2C backpack)
keywords: lcd, 16x2, lcd ekran, i2c lcd, pcf8574, karakter ekran
1. Most I2C LCD backpacks use PCF8574 at 0x27 or 0x3F; check with i2cdetect -y 1.
2. Use the RPLCD library (CharLCD with i2c_expander PCF8574).
3. Turn the contrast potentiometer on the back if nothing is visible.
4. Clear and write short lines; 16 characters per line.
Pitfalls: blank screen due to contrast; 5 V I2C pull-ups on the backpack (usually fine but check).
