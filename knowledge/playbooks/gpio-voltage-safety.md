title: Respect the Pi's 3.3 volt GPIO logic level
keywords: gpio 3.3v, pi pin voltaj sinirlama, seviye donusturucu gereksinimi, donanim guvenligi
1. Check every sensor or module's logic level before wiring it directly to the Pi's GPIO pins.
2. Use a level shifter or voltage divider for any 5 volt signal that needs to reach a GPIO input.
3. Never connect a 5 volt output directly to a GPIO pin, since it can damage the pin permanently.
4. Double check wiring against a diagram before powering on a new circuit for the first time.
Pitfalls: some breakout boards include built-in level shifting and others don't; read the specific board's documentation rather than assuming.
