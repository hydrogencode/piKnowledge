title: Motion sensor MPU6050
keywords: mpu6050, ivmeölçer, gyroscope, accelerometer, eğim sensörü
1. I2C at 0x68; read with a library or raw registers after waking it up.
2. Calibrate offsets while still.
3. Filter noise with averaging or a complementary filter.
Pitfalls: sensor asleep by default.
