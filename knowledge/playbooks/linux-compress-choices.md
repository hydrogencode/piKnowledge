title: Pick a compression tool
keywords: sıkıştırma, xz zstd gzip, arşiv seç
1. zstd is fast with good ratio; xz is smaller but slow; gzip is everywhere.
2. Use multi-threaded options (-T0) on the Pi.
Pitfalls: xz -9 taking hours.
