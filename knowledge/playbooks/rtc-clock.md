title: Keep time without internet (RTC)
keywords: rtc, saat modülü, real time clock, ds3231, saat pili, offline time
1. The Pi 4 has no clock battery; add a DS3231 module on I2C and dtoverlay=i2c-rtc,ds3231.
2. Remove the fake-hwclock package so it does not override the RTC.
3. Set the RTC from the system clock once with sudo hwclock -w; read with sudo hwclock -r.
4. A Pi 5 has an RTC with a battery connector.
Pitfalls: fake-hwclock still running.
