title: Detect orientation and movement with an accelerometer
keywords: accelerometer kullanimi, yon tespiti, hareket algilama sensoru
1. Connect the accelerometer over I2C or SPI depending on the specific breakout board.
2. Read the acceleration values along each axis using the manufacturer's library.
3. Use the resting gravity reading on each axis to infer which way the device is oriented.
4. Detect sudden movement by watching for a spike well above the normal resting values.
Pitfalls: an accelerometer alone struggles with distinguishing tilt from genuine linear acceleration; combine it with a gyroscope for more reliable orientation.
