title: Control DC motors and small robots
keywords: dc motor, robot, araba, robot car, l298n, motor sürücü, motor driver, tekerlek
1. Use gpiozero or the matching Python library (apt python3-NAME first); pins are BCM GPIO numbers.
2. Use an H-bridge driver (L298N, TB6612, DRV8833) with its own battery; connect grounds together.
3. gpiozero Motor(forward=A, backward=B) or Robot(left=(a,b), right=(c,d)) gives forward, backward, left, right and speed.
4. Test each motor separately at low speed first.
5. Stop the motors in a finally block so they do not keep running if the script crashes.
Pitfalls: powering motors from the Pi; missing common ground.
