title: Drive a stepper motor
keywords: step motor, stepper, 28byj-48, uln2003, a4988, nema 17, adım motoru
1. Use gpiozero or the matching Python library (apt python3-NAME first); pins are BCM GPIO numbers.
2. Use a driver board: ULN2003 for 28BYJ-48, A4988 or DRV8825 for NEMA 17; never drive coils from GPIO pins.
3. With ULN2003, switch the four inputs in the half-step sequence with OutputDevice objects and a small delay (1 to 3 ms).
4. With A4988, toggle STEP and set DIR; set the current limit on the board before running.
5. Use a separate motor power supply with a common GND.
Pitfalls: too short delays make the motor hum without turning; overheating drivers without current limit.
