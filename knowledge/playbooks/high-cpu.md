title: The Pi is slow and the CPU is busy
keywords: cpu yüksek, high cpu, işlemci yüzde 100, donuyor, slow pi, kasıyor
1. Find the culprit: top or htop sorted by CPU.
2. Stop or restart that program; check whether a task left something running (old ffmpeg, games, browsers).
3. Check temperature and throttling.
4. Look at the service logs for loops.
Pitfalls: killing system processes blindly.
