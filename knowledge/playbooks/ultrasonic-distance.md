title: Measure distance with HC-SR04
keywords: hc-sr04, mesafe, distance, ultrasonik, ultrasonic, uzaklık sensörü
1. Use gpiozero or the matching Python library (apt python3-NAME first); pins are BCM GPIO numbers.
2. The ECHO pin gives 5 V: use a voltage divider (for example 1k and 2k) before the GPIO pin.
3. gpiozero DistanceSensor(echo=24, trigger=23) gives .distance in meters.
4. Average several readings; soft or angled surfaces give wrong values.
5. Range is about 2 cm to 4 m.
Pitfalls: connecting ECHO directly to a 3.3 V pin.
