title: RFID cards with RC522
keywords: rfid, rc522, kart okuyucu, nfc, card reader, mifare
1. Enable SPI and wire SDA to CE0, SCK, MOSI, MISO, RST to GPIO25, 3.3 V (not 5 V) and GND.
2. Use the mfrc522 Python library to read the card ID.
3. Do not rely on card IDs alone for real security; they can be copied.
Pitfalls: 5 V power damages the module.
