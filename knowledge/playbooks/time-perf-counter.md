title: Measure short durations precisely with perf_counter
keywords: time perf_counter kullanimi, kisa sure olcme python, performans olcum python
1. Import time and call time.perf_counter before the code block you want to measure.
2. Call it again after the block and subtract the two values to get the elapsed duration.
3. Prefer perf_counter over time.time for benchmarking, since it isn't affected by system clock adjustments.
4. Run the measurement several times and average the results for a more stable reading.
Pitfalls: time.time can jump backward if the system clock is corrected, which perf_counter is specifically designed to avoid.
