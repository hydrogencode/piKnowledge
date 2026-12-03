title: Understand the difference between a flight controller and a companion computer
keywords: drone flight controller fark, companion computer gorev, pi ile drone
1. The flight controller handles real-time stabilization and basic flight commands.
2. A companion computer like a Pi handles higher-level tasks, such as camera processing or navigation logic.
3. Keep flight-critical code on the flight controller, since it's built for reliable real-time response.
4. Use the companion computer to send high-level commands to the flight controller rather than bypassing it.
Pitfalls: trying to run time-critical flight stabilization directly from a general-purpose companion computer risks unreliable, unsafe behavior.
