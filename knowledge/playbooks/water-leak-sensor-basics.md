title: Detect leaks with a simple water sensor
keywords: su sizintisi sensoru, nem tespit devresi, sizinti alarm sistemi
1. Place the leak sensor's exposed contacts flat on the surface most likely to get wet first.
2. Wire its output to a GPIO input configured to detect the short caused by moisture bridging the contacts.
3. Trigger an alert immediately when the sensor reports a leak, since water damage worsens quickly.
4. Dry and test the sensor periodically to confirm it still triggers correctly.
Pitfalls: corrosion on the exposed contacts over time can make the sensor less reliable even without an actual leak occurring.
