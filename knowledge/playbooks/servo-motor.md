title: Move a servo motor
keywords: servo, sg90, servo motor, açı, angle, döndür, rotate, pwm servo
1. Use gpiozero or the matching Python library (apt python3-NAME first); pins are BCM GPIO numbers.
2. Power small servos (SG90) from 5 V with a common GND; heavier servos need a separate 5 V supply.
3. Use AngularServo(PIN, min_angle=-90, max_angle=90) and set .angle; adjust min_pulse_width and max_pulse_width if the range is short.
4. Software PWM jitters: use the pigpio pin factory (sudo systemctl enable --now pigpiod and PiGPIOFactory) or a PCA9685 board.
5. Detach (servo.detach() or value None) when idle to stop buzzing.
Pitfalls: powering several servos from the Pi's 5 V pin causes resets; jitter with software PWM.
