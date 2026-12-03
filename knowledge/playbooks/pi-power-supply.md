title: Choose and check the power supply
keywords: adaptör, power supply, güç kaynağı, kırmızı led, under voltage, düşük voltaj, şarj aleti
1. A Pi 4 needs 5.1 V 3 A over USB-C; a Pi 5 needs 5 V 5 A for full USB power.
2. Check for problems with vcgencmd get_throttled (0x0 is good) and dmesg for under-voltage messages.
3. Thin long cables drop voltage; use a short thick cable.
4. USB disks and cameras add load; a powered USB hub helps.
Pitfalls: phone chargers that drop below 5 V under load.
