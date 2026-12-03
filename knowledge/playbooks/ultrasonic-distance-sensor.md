title: Measure distance with an ultrasonic sensor
keywords: ultrasonic sensor kullanimi, mesafe olcme pi, ses dalgasi ile mesafe
1. Wire the sensor's trigger and echo pins to GPIO, using a voltage divider if needed for the echo pin.
2. Send a short trigger pulse and measure how long the echo pin stays high in response.
3. Calculate distance using the known speed of sound and the measured round-trip time.
4. Average several readings together, since a single measurement can be noisy.
Pitfalls: skipping a voltage divider on the echo pin can feed a higher voltage back into the Pi's GPIO than it safely accepts.
