title: Rotary encoder knob
keywords: rotary encoder, döner düğme, knob, encoder, ky-040
1. Use gpiozero or the matching Python library (apt python3-NAME first); pins are BCM GPIO numbers.
2. Use gpiozero RotaryEncoder(a, b) and its steps value; the push button is a separate Button.
3. Add bounce handling if values jump.
4. Use it to set volume or menu items.
Pitfalls: fast turns skipping steps.
