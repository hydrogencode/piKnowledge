title: Reduce SD card writes
keywords: log2ram, sd kart ömrü, yazmayı azalt, ram log, sd card wear
1. log2ram keeps /var/log in RAM and writes it to disk periodically.
2. Avoid swap on SD cards; prefer zram.
3. Mount temporary folders as tmpfs if programs write a lot.
Pitfalls: losing recent logs on power loss.
