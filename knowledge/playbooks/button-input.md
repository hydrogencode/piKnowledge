title: Read a push button
keywords: buton, button, düğme, basınca, push button, switch, anahtar, when_pressed, gpio input
1. Use gpiozero or the matching Python library (apt python3-NAME first); pins are BCM GPIO numbers.
2. Wire the button between a GPIO pin and GND; gpiozero Button(PIN) turns on the internal pull-up resistor.
3. React to presses with button.when_pressed = function and keep the script alive with signal.pause().
4. Add bounce_time=0.05 when one press is counted several times.
5. For long presses use hold_time and when_held.
Pitfalls: wiring the button to 5 V; forgetting signal.pause so the script exits at once.
