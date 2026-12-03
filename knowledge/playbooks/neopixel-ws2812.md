title: Addressable LED strips (WS2812, NeoPixel)
keywords: neopixel, ws2812, led şerit, led strip, rgb şerit, addressable led
1. Data on GPIO18 (PWM) with the rpi_ws281x library (needs root) or GPIO10 (SPI) with an SPI-based library.
2. Power the strip from a separate 5 V supply sized for it (up to 60 mA per LED at full white) with a common GND.
3. A level shifter (3.3 V to 5 V) makes the data line reliable.
4. Start with low brightness to save power and eyes.
Pitfalls: powering a long strip from the Pi; audio conflicts with PWM on GPIO18.
