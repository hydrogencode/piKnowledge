title: GPIO, LEDs, buttons and sensors on a Raspberry Pi
keywords: gpio, led, buton, button, sensör, sensor, röle, relay, servo, motor, pin, breadboard, dht, sıcaklık sensörü, i2c, spi, pwm, elektronik, devre
1. Use the gpiozero library (python3-gpiozero) for LEDs, buttons, motors and servos; it handles pins safely. Pin numbers are BCM GPIO numbers, not physical pin numbers.
2. LED: from gpiozero import LED; led = LED(17); led.on(). Button: Button(2).when_pressed = function.
3. I2C and SPI devices need the interface turned on (raspi-config nonint do_i2c 0, do_spi 0); list I2C devices with i2cdetect -y 1.
4. Never connect a motor or relay coil straight to a GPIO pin; use a driver board, and never feed 5 V into a GPIO pin (they are 3.3 V).
5. Ask the user which pin they wired when it is not stated; do not guess and switch random pins.
6. Test with a short script first, then make it a service if it must run all the time.
Pitfalls: permission errors (the user must be in the gpio group); pins already used by another program; wrong numbering scheme.
