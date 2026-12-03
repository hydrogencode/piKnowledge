title: Run a quieter fan with PWM-based speed control
keywords: pwm fan kontrolu, sessiz sogutma, sicakliga gore fan hizi, pi fan ayari
1. Connect a PWM-capable fan to a GPIO pin wired for pulse width modulation control.
2. Read the CPU temperature periodically and map it to an appropriate fan speed.
3. Keep a minimum speed floor so the fan doesn't stall completely at low temperatures.
4. Test under load to confirm the fan ramps up quickly enough before the CPU throttles.
Pitfalls: a fan curve with too narrow a temperature range causes the fan to constantly ramp up and down, which is more annoying than a steady speed.
