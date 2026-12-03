title: Speed and CPU frequency
keywords: yavaş, slow, performans, performance, cpu frekansı, frequency, governor, hızlandır, speed up
1. Read the current speed: vcgencmd measure_clock arm, and throttling with vcgencmd get_throttled.
2. The ondemand governor (default) is fine; set performance only for short heavy jobs.
3. Heat slows the CPU at 80 C; add a fan or heatsink before thinking about overclocking.
4. Find what uses CPU with htop and stop what is not needed.
5. Lighter programs help most: smaller browser tabs, lower video resolution, fewer background services.
Pitfalls: overclocking on weak power; blaming the CPU when the disk (SD card) is the bottleneck.
