title: USB device not recognized
keywords: usb tanınmıyor, usb not detected, cihaz görünmüyor, lsusb, usb sorunu
1. Check lsusb and dmesg right after plugging in.
2. Try another port and cable; charge-only cables have no data lines.
3. Power-hungry devices need a powered hub.
4. Drivers: search the vendor ID in dmesg output to find the needed package.
Pitfalls: charge-only cables; weak power.
