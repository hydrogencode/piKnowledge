title: GPIO on Pi 5 and new OS
keywords: pi 5 gpio, lgpio, rpi.gpio çalışmıyor
1. Pi 5 needs gpiozero with lgpio backend or libgpiod; old RPi.GPIO does not work there.
2. rpi-lgpio offers an RPi.GPIO-compatible shim.
Pitfalls: old tutorials for RPi.GPIO.
