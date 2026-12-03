title: Find the right GPIO pin
keywords: pinout, pin haritası, gpio numarası, hangi pin, which pin, bcm, physical pin
1. Run pinout in a terminal (gpiozero) to see the board's pin map.
2. BCM numbers (GPIO17) differ from physical pin numbers (pin 11).
3. 3.3 V pins 1 and 17, 5 V pins 2 and 4, many GND pins.
4. Avoid pins used by enabled interfaces (I2C, SPI, UART) for other things.
Pitfalls: mixing numbering schemes.
