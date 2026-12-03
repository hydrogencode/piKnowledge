title: Enable hardware interfaces with raspi-config
keywords: raspi config arayuz, spi i2c kamera etkinlestirme, donanim arayuzu acma
1. Run sudo raspi-config and open the Interface Options menu.
2. Enable SPI, I2C, the camera or other interfaces as needed for connected hardware.
3. Reboot after making changes for the new settings to take effect.
4. Use raspi-config nonint from a script to automate the same changes without the menu.
Pitfalls: some interfaces conflict with each other on the same pins; check which features share pins before enabling both.
