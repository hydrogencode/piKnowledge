title: Enable I2C, SPI or serial
keywords: i2c aç, spi aç, seri port aç
1. raspi-config nonint do_i2c 0 (or do_spi 0); reboot; check the devices appear.
Pitfalls: forgetting the reboot.
