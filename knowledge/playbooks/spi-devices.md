title: SPI devices (displays, ADCs)
keywords: spi, mcp3008, adc, analog, spi ekran, tft, spi device
1. Enable SPI with sudo raspi-config nonint do_spi 0; /dev/spidev0.0 appears.
2. MCP3008 adds analog inputs: gpiozero MCP3008(channel=0).value gives 0 to 1.
3. Wire MOSI GPIO10, MISO GPIO9, SCLK GPIO11, CE0 GPIO8.
4. Use the library made for your display or chip; check its voltage (3.3 V).
Pitfalls: SPI not enabled; wrong chip select.
