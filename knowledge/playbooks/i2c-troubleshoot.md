title: I2C devices not found
keywords: i2c, i2cdetect, sensör bulunamadı, device not found, adres, address, i2c hata
1. Enable I2C and reboot; check that /dev/i2c-1 exists.
2. Run i2cdetect -y 1; no address means wiring, power or a dead module.
3. SDA is GPIO2 (pin 3) and SCL is GPIO3 (pin 5); swap them if nothing shows.
4. Two devices with the same address cannot share a bus without changing one address.
5. The user must be in the i2c group to use it without sudo.
Pitfalls: loose jumper wires; long cables.
