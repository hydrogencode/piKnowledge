title: Light and blink LEDs
keywords: led, led yak, blink, yanıp sönen, ışık, light, rgb led, pwm led, parlaklık
1. Use gpiozero or the matching Python library (apt python3-NAME first); pins are BCM GPIO numbers.
2. Always put a resistor (220 to 330 ohm) in series with the LED; long leg to the GPIO pin, short leg to GND.
3. On: LED(17).on(); blink: led.blink(on_time=0.5, off_time=0.5).
4. Brightness needs PWMLED(17) and value between 0 and 1; RGB LEDs use RGBLED(red, green, blue).
5. Keep the script running (signal.pause) or the LED turns off when Python exits.
Pitfalls: no resistor burns the LED or the pin; LED reversed.
