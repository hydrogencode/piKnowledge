title: Control a cooling fan
keywords: fan, fan kontrol, soğutma, cooling, sıcaklık fan, pwm fan, fan aç, gpio fan
1. The official Pi 4 case fan can be switched by temperature with dtoverlay=gpio-fan,gpiopin=14,temp=60000 in config.txt (60000 = 60 C).
2. A 2-wire 5 V fan on the 5 V pin always runs; to switch it, use a transistor (or a fan SHIM) driven by a GPIO pin, never the pin directly.
3. For a PWM fan, use gpiozero PWMOutputDevice on a hardware PWM pin and set speed from vcgencmd measure_temp.
4. Check temperatures before and after to confirm the fan works.
Pitfalls: driving a fan straight from a GPIO pin; a fan that runs only at boot because the overlay temperature is too high.
