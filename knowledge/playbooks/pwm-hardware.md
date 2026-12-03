title: Hardware PWM on the Pi
keywords: pwm, hardware pwm, motor hız, led parlaklık donanım
1. Enable with dtoverlay=pwm or pwm-2chan; channels appear under the pwmchip sysfs folder.
2. Or use pigpio for hardware-timed PWM.
3. GPIO12/13/18/19 have hardware PWM.
Pitfalls: audio using the same PWM.
