title: Power a USB drive properly on a Raspberry Pi
keywords: usb harddisk harici guc, pi usb yetersiz akim, disk baglanti kesiliyor
1. Check the drive's power draw against what the Pi's USB ports can reliably supply.
2. Use a powered USB hub or a drive with its own power adapter if it draws more current than the Pi provides.
3. Watch for symptoms like the drive randomly disconnecting under load, a common sign of insufficient power.
4. Test with a different cable too, since a thin or long USB cable can also cause voltage drop.
Pitfalls: a Pi's own power supply already running near its limit makes an underpowered USB drive even more likely to disconnect randomly.
