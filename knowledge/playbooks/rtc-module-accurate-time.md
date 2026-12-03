title: Keep accurate time offline with a real-time clock module
keywords: rtc modulu kullanimi, ag olmadan saat, pil destekli saat pi
1. Connect an RTC module to the Pi, typically over I2C.
2. Install the driver and configure the system to read time from the RTC at boot.
3. Set the RTC's time once from a trusted source, after which its backup battery keeps it running.
4. Use this specifically for devices that need correct time even before network access is available.
Pitfalls: an RTC module with a dead backup battery loses time just like relying on nothing at all, so check the battery periodically.
