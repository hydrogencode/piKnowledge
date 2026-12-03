title: Detect motion with a PIR sensor
keywords: pir, hareket sensörü, motion sensor, hareket algıla, alarm, presence, hc-sr501
1. Use gpiozero or the matching Python library (apt python3-NAME first); pins are BCM GPIO numbers.
2. Connect VCC to 5 V, GND, OUT to a GPIO pin (OUT is 3.3 V on HC-SR501).
3. gpiozero MotionSensor(PIN) with when_motion and when_no_motion.
4. Wait about 60 seconds after power-up for the sensor to settle.
5. Adjust sensitivity and hold time with the two potentiometers on the module.
Pitfalls: false triggers from heat sources; expecting it to work through glass.
