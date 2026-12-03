title: Log CPU temperature over time
keywords: sıcaklık kaydı, temperature log, cpu sıcaklık grafiği, ısı takibi
1. Read vcgencmd measure_temp or the thermal zone file every minute.
2. Append to CSV with a timestamp from a systemd timer.
3. Chart with matplotlib and save a PNG.
Pitfalls: logging too often.
