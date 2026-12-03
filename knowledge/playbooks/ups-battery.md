title: Battery backup for the Pi
keywords: ups, pil, battery, güç kesintisi, power outage, powerbank
1. Use a UPS HAT or a power bank with pass-through charging that keeps 5 V during switching.
2. Many UPS HATs report battery level over I2C; shut down cleanly when it is low.
3. Test by unplugging mains while the Pi runs.
Pitfalls: power banks that cut output briefly when the charger is plugged in.
